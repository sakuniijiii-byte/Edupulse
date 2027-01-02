#!/usr/bin/env node
// Headless EduVibe "Infinite Practice" fetcher for GitHub Actions.
//
// Runs on a GH runner (full internet egress) in two modes:
//
//   recon    Fetch the site shell + all JS bundles, locate the request-gate
//            code (x-request-signature / x-request-timestamp / x-puzzle-nonce),
//            save excerpts + full bundles to eduvibe-recon/ for analysis, and
//            probe the practice API (plain, PW headers, dummy gate headers) to
//            see exactly which gate applies where. Nothing here needs secrets.
//
//   collect  Generate the gate headers (scripts/eduvibe-infinite-capture/
//            header-solver.mjs, implemented from the recon bundle), sign in via
//            the bypass auth endpoint, then walk subjects → chapters →
//            start-test sets → submit → test-solution and write a capture file
//            in the same format the console recorder produces
//            (scripts/eduvibe-infinite-capture/eduvibe-actions-capture.json),
//            ready for scripts/import-eduvibe-infinite-practice.mjs.
//
// Networking goes through curl (HTTP/2 + cookie jar): recon v2 showed Node's
// TLS/HTTP-1.1 fingerprint gets a Cloudflare managed challenge (403 "Just a
// moment…") while curl's HTTP/2 request passes the site. Node raw sockets are
// kept as a fallback only.
// Be polite: small delays between API calls, capped set sizes, no retry storms.

import { mkdirSync, writeFileSync, existsSync, readFileSync, unlinkSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFile } from 'node:child_process';
import dns from 'node:dns';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';

dns.setDefaultResultOrder('ipv4first');

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const OUT_DIR = path.join(ROOT, 'eduvibe-recon');
const CAPTURE_DIR = path.join(ROOT, 'scripts/eduvibe-infinite-capture');
const SITE = 'https://pw.eduvibe.cc.cd';
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const PW_HEADERS = { 'client-id': '5eb393ee95fab7468a79d189', 'client-type': 'WEB', 'client-version': '300' };
const EXAM_CATEGORY = 'vckzned6mqjlkub8wsfh605rp';
const API_BASES = ['https://api.penpencil.cc.cd', 'https://api.penpencil.co'];
const AUTH_BASES = ['https://auth.pw.eduvibe.cc.cd', 'https://auth.penpencil.cc.cd', 'https://auth.penpencil.co'];
const DELAY_MS = 500;
const sleep = ms => new Promise(r => setTimeout(r, ms));

const argv = process.argv.slice(2);
const arg = (name, def = null) => {
  const a = argv.find(x => x === `--${name}` || x.startsWith(`--${name}=`));
  if (!a) return def;
  const eq = a.indexOf('=');
  const v = eq < 0 ? true : a.slice(eq + 1);
  return v === '' ? def : v; // empty strings (push-triggered CI) fall back to defaults
};

const MODE = arg('mode', 'recon');
const BATCH = arg('batch', '678b4cf5a3a368218a2b16e7');
const SUBJECT = arg('subject', 'Botany');
const CHAPTER_INDEX = Number(arg('chapter-index', '3')) || null;
const CHAPTER_NAME = arg('chapter', '') || '';
const SETS = Math.max(1, Math.min(120, Number(arg('sets', '60')) || 60)); // per-chapter set cap
const MAX_MINUTES = Number(arg('max-minutes', '270')) || 270; // global capture budget
const SUBMIT_CONC = Math.max(1, Math.min(12, Number(arg('conc', '6')) || 6)); // concurrent submit-question calls

const log = (...a) => console.log(...a);
const mask = s => String(s).replace(/(ey[A-Za-z0-9_-]{8})[A-Za-z0-9._-]+([A-Za-z0-9._-]{6})/g, '$1…$2');
const sleepLog = async ms => { log(`  …waiting ${ms}ms`); await sleep(ms); };

// Recorded calls in the console-recorder format (importer-compatible).
const calls = [];
function record(entry) { calls.push(entry); }

// ------------------------------------------------------------ curl client ---

const JAR = path.join(os.tmpdir(), `eduvibe-capture-${process.pid}.cookies`);
const TMP = path.join(os.tmpdir(), `eduvibe-capture-${process.pid}`);
mkdirSync(TMP, { recursive: true });
let curlSeq = 0;

// curl-based request: HTTP/2, cookie jar, header dump. Follows up to 3
// redirects manually so recorded entries reflect each hop's final response.
async function curlOnce(url, { method = 'GET', headers = {}, body = null, timeoutMs = 30000, extraArgs = [] } = {}) {
  const seq = ++curlSeq;
  const hdrFile = path.join(TMP, `h${seq}.txt`);
  const bodyFile = path.join(TMP, `b${seq}.bin`);
  const args = [
    '-sS', '--compressed', '--http2',
    '-D', hdrFile, '-o', bodyFile,
    '-b', JAR, '-c', JAR,
    '--max-time', String(Math.ceil(timeoutMs / 1000)),
    '--connect-timeout', '12',
    '-A', UA,
    '-H', 'accept: */*',
    '-H', 'accept-language: en-US,en;q=0.9',
    ...extraArgs,
  ];
  for (const [k, v] of Object.entries(headers)) args.push('-H', `${k}: ${v}`);
  if (body != null) {
    if (typeof body === 'string') { args.push('--data-raw', body); if (!Object.keys(headers).some(k => k.toLowerCase() === 'content-type')) args.push('-H', 'content-type: application/json'); }
    else { args.push('--data-raw', JSON.stringify(body)); args.push('-H', 'content-type: application/json'); }
  }
  args.push('-X', method, url);
  const started = Date.now();
  const res = await new Promise(resolve => {
    execFile('curl', args, { timeout: timeoutMs + 5000, maxBuffer: 64 * 1024 * 1024 }, (err, _stdout, stderr) => {
      if (err) return resolve({ error: `${err.code || ''} ${String(stderr).slice(0, 200)}`.trim(), status: 0, headers: {}, body: '' });
      let head = '', buf = Buffer.alloc(0);
      try { buf = readFileSync(bodyFile); } catch (e) { return resolve({ error: `body read: ${e.message}`, status: 0, headers: {}, body: '' }); }
      try { head = readFileSync(hdrFile, 'utf8'); } catch (e) { /* leave empty */ }
      const blocks = head.split(/\r?\n\r?\n/).filter(b => b.trim());
      const last = blocks[blocks.length - 1] || '';
      const lines = last.split(/\r?\n/);
      let status = 0;
      const statusLine = lines.find(l => /^HTTP\/[\d.]+\s+\d+/.test(l));
      if (statusLine) status = Number(statusLine.split(/\s+/)[1]);
      const dict = {};
      for (const l of lines) {
        const i = l.indexOf(':');
        if (i > 0) dict[l.slice(0, i).toLowerCase()] = l.slice(i + 1).trim();
      }
      resolve({ error: null, status, headers: dict, body: buf.toString('utf8') });
    });
  });
  for (const f of [hdrFile, bodyFile]) { try { unlinkSync(f); } catch (_) {} }
  return { ...res, ms: Date.now() - started };
}

async function http(url, { method = 'GET', headers = {}, body = null, gate = null, timeoutMs = 30000, extraArgs = [] } = {}) {
  const finalHeaders = { ...(headers || {}) };
  if (body != null && typeof body !== 'string') body = JSON.stringify(body);
  if (gate) Object.assign(finalHeaders, await gate(method, url, body));
  const started = Date.now();
  let r = await curlOnce(url, { method, headers: finalHeaders, body, timeoutMs, extraArgs });
  // one manual redirect hop (CF "challenges" sometimes redirect; also APIs)
  if (!r.error && r.status >= 300 && r.status < 400 && r.headers.location) {
    const next = new URL(r.headers.location, url).href;
    r = await curlOnce(next, { method: 'GET', headers: finalHeaders, timeoutMs, extraArgs });
    r.redirectedTo = next;
  }
  const entry = {
    via: 'actions', url, method, status: r.status || 0, contentType: r.headers['content-type'] || '',
    ms: Date.now() - started,
    cfRay: r.headers['cf-ray'] || '',
    cfMitigated: r.headers['cf-mitigated'] || '',
    server: r.headers.server || '',
    redirectedTo: r.redirectedTo || '',
    reqHeaders: Object.fromEntries(Object.entries(finalHeaders).filter(([k]) => ['authorization', 'client-id', 'client-type', 'client-version', 'content-type'].includes(k.toLowerCase()) || k.toLowerCase().startsWith('x-')).map(([k, v]) => [k, k.toLowerCase() === 'authorization' ? mask(v) : String(v).slice(0, 400)])),
    reqBody: typeof body === 'string' ? body : null,
    error: r.error || null,
    body: r.body && r.body.length < 8_000_000 ? r.body : (r.body ? r.body.slice(0, 8_000_000) : null),
  };
  if (gate) entry.gated = true;
  return { entry, res: r, text: r.body };
}

async function timedHttp(opts) {
  const { entry } = await http(opts.url, opts);
  record(entry);
  return entry;
}

// ---------------------------------------------------------------- recon ----

const GATE_TERMS = ['x-request-signature', 'x-request-timestamp', 'x-puzzle-nonce', 'puzzle', 'nonce', 'signature', 'penpencil', 'infinitePractice', 'examCategory', 'start-test', 'cf_chl', 'challenge', 'hmac', 'SHA-256', 'subtle'];

function excerptAround(text, idx, span = 6000) {
  const start = Math.max(0, idx - span), end = Math.min(text.length, idx + span);
  return (start > 0 ? '…' : '') + text.slice(start, end) + (end < text.length ? '…' : '');
}

async function recon() {
  mkdirSync(path.join(OUT_DIR, 'bundles'), { recursive: true });
  mkdirSync(path.join(OUT_DIR, 'excerpts'), { recursive: true });
  const manifest = { generatedAt: new Date().toISOString(), site: SITE, pages: [], bundles: [], probes: [] };

  // 1. Site shell pages (deep link included).
  const pages = [
    `${SITE}/`,
    `${SITE}/infinite-practice?batchId=${BATCH}&epuidrive=1&epsubj=${encodeURIComponent(SUBJECT)}&epch=${CHAPTER_INDEX || 3}`,
  ];
  const assets = new Set();
  for (const pageUrl of pages) {
    log(`\n== GET ${pageUrl}`);
    const e = await timedHttp({ url: pageUrl });
    log(`   status=${e.status} cfRay=${e.cfRay} cfMitigated=${e.cfMitigated} bytes=${(e.body || '').length} err=${e.error || '-'}`);
    if (e.status === 200 && e.body) {
      const html = e.body;
      const urls = new Set();
      for (const m of html.matchAll(/<script[^>]+src=["']([^"']+)["']/gi)) urls.add(m[1]);
      for (const m of html.matchAll(/<link[^>]+href=["']([^"']+\.js[^"']*)["']/gi)) urls.add(m[1]);
      for (const u of urls) {
        try { assets.add(new URL(u, pageUrl).href); } catch (_) {}
      }
      manifest.pages.push({ url: pageUrl, status: e.status, bytes: html.length, assets: [...urls] });
      const head = path.join(OUT_DIR, 'excerpts', `page-${manifest.pages.length}.html`);
      writeFileSync(head, html.slice(0, 200_000));
      if (!urls.size) log(`   (no <script src> found — page saved for inspection: ${path.relative(ROOT, head)})`);
    } else {
      manifest.pages.push({ url: pageUrl, status: e.status, bytes: (e.body || '').length, note: e.error || (e.cfMitigated ? `cloudflare ${e.cfMitigated}` : '') });
    }
  }

  // 2. Download JS bundles and grep for the gate terms.
  let n = 0;
  for (const url of [...assets].slice(0, 30)) {
    n++;
    log(`\n== GET bundle ${n}: ${url}`);
    const e = await timedHttp({ url });
    const text = e.body || '';
    log(`   status=${e.status} bytes=${text.length}`);
    if (!text) continue;
    const hits = {};
    for (const term of GATE_TERMS) {
      const count = text.split(term).length - 1;
      if (count > 0) {
        hits[term] = { count, firstIndex: text.indexOf(term) };
        if (['x-request-signature', 'x-request-timestamp', 'x-puzzle-nonce', 'puzzle', 'penpencil', 'infinitePractice', 'start-test'].includes(term)) {
          const ex = excerptAround(text, text.indexOf(term));
          const file = path.join(OUT_DIR, 'excerpts', `b${n}-${term.replace(/[^a-z0-9]+/gi, '_')}.txt`);
          writeFileSync(file, ex);
          log(`   HIT ${term} ×${count} → ${path.relative(ROOT, file)}`);
        }
      }
    }
    const sha = createHash('sha1').update(url).digest('hex').slice(0, 10);
    const file = path.join(OUT_DIR, 'bundles', `${sha}.js`);
    writeFileSync(file, text);
    manifest.bundles.push({ url, file: path.relative(ROOT, file), bytes: text.length, hits });
    log(`   saved → ${path.relative(ROOT, file)}`);
  }

  // 3. Probe the practice API: plain → PW headers → PW + dummy gate headers.
  const now = String(Date.now());
  const probeVariants = [
    { label: 'plain', headers: {} },
    { label: 'pw-headers', headers: { ...PW_HEADERS } },
    { label: 'pw+dummy-gate', headers: { ...PW_HEADERS, 'x-request-timestamp': now, 'x-puzzle-nonce': '26', 'x-request-signature': '00' } },
  ];
  for (const base of API_BASES.slice(0, 1)) {
    const url = `${base}/v3/batches/${BATCH}/infinitePractice/subjects`;
    for (const v of probeVariants) {
      log(`\n== PROBE subjects [${v.label}]: ${url}`);
      const e = await timedHttp({ url, headers: v.headers });
      log(`   status=${e.status} cfMitigated=${e.cfMitigated} bytes=${(e.body || '').length} body=${mask((e.body || '').slice(0, 160))}`);
      manifest.probes.push({ label: v.label, url, status: e.status, cfMitigated: e.cfMitigated, bytes: (e.body || '').length, bodyHead: (e.body || '').slice(0, 600), error: e.error });
    }
    // bypass auth probe
    const bUrl = `${AUTH_BASES[0]}/bypass`;
    log(`\n== PROBE bypass: POST ${bUrl}`);
    const b = await timedHttp({ url: bUrl, method: 'POST', headers: { 'content-type': 'application/json', ...PW_HEADERS }, body: JSON.stringify({}) });
    log(`   status=${b.status} body=${mask((b.body || '').slice(0, 200))}`);
    manifest.probes.push({ label: 'bypass', url: bUrl, method: 'POST', status: b.status, bytes: (b.body || '').length, bodyHead: (b.body || '').slice(0, 600), error: b.error });
  }
  writeFileSync(path.join(OUT_DIR, 'manifest.json'), JSON.stringify(manifest, null, 2));
  writeFileSync(path.join(OUT_DIR, 'probe-capture.json'), JSON.stringify({ kind: 'eduvibe-infinite-capture', startedAt: manifest.generatedAt, pageUrl: pages[1], calls }, null, 2));

  log('\n==== RECON SUMMARY ====');
  log(JSON.stringify({
    pages: manifest.pages.map(p => ({ url: p.url.slice(0, 60), status: p.status, assets: p.assets ? p.assets.length : 0, note: p.note || '' })),
    bundleCount: manifest.bundles.length,
    gateHits: Object.fromEntries(manifest.bundles.map(b => [b.url.split('/').pop().slice(0, 40), Object.keys(b.hits)])),
    probes: manifest.probes.map(p => ({ label: p.label, status: p.status, cf: p.cfMitigated, bytes: p.bytes, head: p.bodyHead.slice(0, 100) })),
  }, null, 1));
}

// -------------------------------------------------------------- collect ----

async function collect() {
  const CAPTURE_STARTED_AT = Date.now();
  const solverPath = path.join(CAPTURE_DIR, 'header-solver.mjs');
  const captureFile = path.join(CAPTURE_DIR, 'eduvibe-actions-capture.json');
  const CH_STATS = [];
  const writeCapture = () => {
    writeFileSync(captureFile, JSON.stringify({
      kind: 'eduvibe-infinite-capture',
      startedAt: new Date(CAPTURE_STARTED_AT).toISOString(),
      pageUrl: `${SITE}/infinite-practice?batchId=${BATCH}&epuidrive=1&epsubj=${encodeURIComponent(SUBJECT)}&epch=${CHAPTER_INDEX || 3}`,
      via: 'github-actions',
      note: 'Headless capture of the infinite-practice MFE endpoints. start-test bodies contain only first-seen (unique) questions; submit-question bodies are slimmed to options(isCorrect)+solution.',
      chapters: CH_STATS,
      calls,
    }, null, 1));
    log(`Capture written → ${path.relative(ROOT, captureFile)} (${calls.length} calls)`);
    const dbg = path.join(OUT_DIR, 'collect-debug.json');
    mkdirSync(OUT_DIR, { recursive: true });
    writeFileSync(dbg, JSON.stringify({ at: new Date().toISOString(), chapters: CH_STATS, calls: calls.slice(-40).map(c => ({ url: c.url, method: c.method, status: c.status, cf: c.cfMitigated, err: c.error, bodyHead: (c.body || '').slice(0, 300) })) }, null, 1));
    return captureFile;
  };
  const die = (code, msg) => { log(`FAILED(${code}): ${msg}`); writeCapture(); process.exit(code); };
  if (!existsSync(solverPath)) { log('header-solver.mjs is missing.'); process.exit(3); }
  const solver = await import(solverPath);
  const gate = (method, url, body) => solver.gateHeaders({ method, url, body });
  log('Gate solver:', solver.describe ? solver.describe() : '(loaded)');

  // Token: EDUVIBE_TOKEN env → .eduvibe-token file (base64 or plain JWT) → /bypass probes.
  let token = String(process.env.EDUVIBE_TOKEN || '').trim() || null;
  const tokenFile = path.join(CAPTURE_DIR, '.eduvibe-token');
  if (!token && existsSync(tokenFile)) {
    const raw = readFileSync(tokenFile, 'utf8').trim();
    token = /^ey[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$/.test(raw) ? raw : Buffer.from(raw, 'base64').toString('utf8').trim();
    if (!/^ey[A-Za-z0-9_-]+\./.test(token)) { log('Token file did not decode to a JWT — ignoring it.'); token = null; }
  }
  if (token) log(`Using session token from ${process.env.EDUVIBE_TOKEN ? 'environment' : 'token file'} (masked):`, mask(token).slice(0, 24) + '…');
  if (!token) {
    for (const base of AUTH_BASES) {
      log(`\n== POST ${base}/bypass`);
      const e = await timedHttp({ url: `${base}/bypass`, method: 'POST', headers: { 'content-type': 'application/json', ...PW_HEADERS, 'origin': SITE, 'referer': `${SITE}/` }, body: JSON.stringify({}), gate });
      let j = null; try { j = JSON.parse(e.body || 'null'); } catch (_) {}
      const tok = j && (j.token || j?.data?.token || j?.access_token || j?.data?.access_token);
      if (e.status === 200 && tok) { token = String(tok); log('   bypass token acquired.'); break; }
      await sleepLog(300);
    }
  }

  // Deadline: min(--max-minutes, token expiry - 12 min).
  let expMs = null;
  try { const p = JSON.parse(Buffer.from(String(token || '').split('.')[1].replace(/-/g, '+').replace(/_/g, '/'), 'base64').toString('utf8')); if (p.exp) expMs = p.exp * 1000; } catch (_) {}
  const deadline = Math.min(Date.now() + MAX_MINUTES * 60000, expMs ? expMs - 12 * 60000 : Infinity);
  log(`Capture deadline: ${Number.isFinite(deadline) ? new Date(deadline).toISOString() : 'none'} (max ${MAX_MINUTES} min, token exp ${expMs ? new Date(expMs).toISOString() : 'n/a'})`);
  if (!(deadline > Date.now())) die(6, 'capture window already closed (token expired?) — refresh .eduvibe-token / EDUVIBE_TOKEN');

  // Subjects + chapters via the infinite-practice MFE endpoints.
  const MFE_API = 'https://api.penpencil.cc.cd';
  const authHeaders = { ...PW_HEADERS, ...(token ? { authorization: `Bearer ${token}` } : {}) };
  let subjectsData = null;
  for (const [label, headers] of [['with-token', authHeaders], ['anonymous', { ...PW_HEADERS }]]) {
    const url = `${MFE_API}/infinite-practice/subjects?batchId=${BATCH}`;
    log(`\n== GET subjects [${label}]`);
    const e = await timedHttp({ url, headers, gate });
    log(`   status=${e.status} body=${mask((e.body || '').slice(0, 180))}`);
    let j = null; try { j = JSON.parse(e.body || 'null'); } catch (_) {}
    if (e.status === 200 && j?.data?.subjects?.length) { subjectsData = j.data; break; }
    await sleepLog(300);
  }
  if (!subjectsData) die(4, 'infinite-practice subjects unavailable.');
  const subject = subjectsData.subjects.find(x => (x.englishName || '').toLowerCase() === SUBJECT.toLowerCase())
    || subjectsData.subjects.find(x => /botan|biolog/i.test(x.englishName || '')) || subjectsData.subjects[0];
  log(`Subject: ${subject.englishName} (${subject.subjectId}); examCategory=${subjectsData.examCategory || '(none)'}`);
  await sleepLog(300);

  log(`\n== GET chapters for ${subject.englishName}`);
  const chE = await timedHttp({ url: `${MFE_API}/infinite-practice/chapters?batchId=${BATCH}&subjectId=${encodeURIComponent(subject.subjectId)}`, headers: authHeaders, gate });
  let chapters = null; try { chapters = JSON.parse(chE.body || 'null')?.data; } catch (_) {}
  if (!Array.isArray(chapters) || !chapters.length) die(4, 'chapters unavailable.');
  log(`Chapters (${chapters.length}): ${chapters.map(c => `${c.englishName}(${c.questionCount})`).join(', ')}`);

  // Requested chapter first, then the rest in listing order.
  const requested = (CHAPTER_NAME && chapters.find(c => (c.englishName || '').toLowerCase() === CHAPTER_NAME.toLowerCase()))
    || (CHAPTER_INDEX && chapters[CHAPTER_INDEX - 1]) || null;
  const ordered = requested ? [requested, ...chapters.filter(c => c !== requested)] : chapters;

  // ---- capture loop ------------------------------------------------------
  const seen = new Set(); // questionIds seen this run
  const slimQuestion = q => ({
    questionId: q.questionId, content: q.content ?? '', plainQuestionText: q.plainQuestionText ?? null,
    type: q.type, difficulty: q.difficulty, typeTitle: q.typeTitle || '',
    options: (q.options || q.choices || []).map(o => ({
      text: o?.text ?? '', imageId: o?.imageId && { baseUrl: o.imageId.baseUrl, key: o.imageId.key },
      imageIds: Array.isArray(o?.imageIds) ? o.imageIds.map(i => (i && { baseUrl: i.baseUrl, key: i.key })) : undefined,
    })),
    chapterId: q.chapterId || '', chapterName: q.chapterName || '', subjectId: q.subjectId || '', subjectName: q.subjectName || '',
  });
  const noAuthSlim = { ...authHeaders, 'content-type': 'application/json' };

  async function runSet(chapter, difficulty) {
    const count = Number(chapter.questionCount) || 90;
    const want = Math.min(90, Math.max(5, count));
    const body = {
      batchId: BATCH,
      exams: Array.isArray(subjectsData.exams) ? subjectsData.exams : [],
      examCategory: subjectsData.examCategory || '',
      testMode: 'EXAM',
      questionsCount: want,
      chapters: [{ chapterId: chapter.chapterId, classId: chapter.classId || '' }],
      subject: subject.subjectId,
      difficultyLevel: [difficulty],
      isReattempt: false,
      language: 'English',
    };
    const st = await timedHttp({ url: `${MFE_API}/infinite-practice/start-test`, method: 'POST', headers: noAuthSlim, body: JSON.stringify(body), gate });
    let j = null; try { j = JSON.parse(st.body || 'null'); } catch (_) {}
    const qs = (j?.data?.questions) || [];
    const testId = j?.data?._id || null;
    const fresh = qs.filter(q => q.questionId && !seen.has(q.questionId));
    for (const q of fresh) seen.add(q.questionId);
    // keep only first-seen questions in the recorded capture (importer dedupes anyway)
    st.body = JSON.stringify({ success: j?.success !== false, data: { _id: testId, questions: fresh.map(slimQuestion) } });
    if (!testId || !qs.length) { log(`   set: ${qs.length} questions (status ${st.status})`); return 0; }
    log(`   set d${difficulty}: ${qs.length} questions, ${fresh.length} new, ${seen.size} run total`);
    // submit-question in small concurrent batches (reveals answers)
    const submitUrl = `${MFE_API}/infinite-practice/submit-question?testId=${encodeURIComponent(String(testId))}`;
    for (let i = 0; i < qs.length; i += SUBMIT_CONC) {
      const batch = qs.slice(i, i + SUBMIT_CONC);
      await Promise.all(batch.map(async (q, k) => {
        const sq = {
          questionId: q.questionId, status: 'SKIPPED', chapterId: q.chapterId || chapter.chapterId || '',
          timeTaken: 2, questionNumber: i + k + 1, markedSolutions: [],
          difficulty: Number(q.difficulty) || 1, type: Number(q.type) || 1,
        };
        const e = await timedHttp({ url: submitUrl, method: 'POST', headers: noAuthSlim, body: JSON.stringify(sq), gate });
        if (e.status === 429 || e.status >= 500) await sleep(2500);
        let r = null; try { r = JSON.parse(e.body || 'null'); } catch (_) {}
        const d = r?.data || {};
        e.body = JSON.stringify({
          success: true,
          data: {
            questionId: q.questionId,
            options: (d.options || []).map(o => ({ text: o?.text ?? '', isCorrect: !!o?.isCorrect })),
            solution: Array.isArray(d.solution) ? d.solution.map(sx => ({ text: sx?.text ?? '', otherSolution: sx?.otherSolution ?? '', videoUrl: sx?.videoUrl ?? (sx?.videoSolution?.url || null) })) : [],
          },
        });
      }));
      if (i + SUBMIT_CONC < qs.length) await sleep(150);
    }
    const questionsResponse = qs.map((q, i) => ({
      questionId: q.questionId, status: 'SKIPPED', timeTaken: 2, chapterId: q.chapterId || '',
      questionNumber: i + 1, markedSolutions: [], difficulty: Number(q.difficulty) || 1, type: Number(q.type) || 1,
    }));
    await timedHttp({ url: `${MFE_API}/infinite-practice/submit-test`, method: 'POST', headers: noAuthSlim, body: JSON.stringify({ testId, batchId: BATCH, questionsResponse }), gate });
    await sleep(300);
    return fresh.length;
  }

  for (const chapter of ordered) {
    if (Date.now() > deadline - 180000) { log('\nDeadline reached — stopping cleanly.'); break; }
    const count = Number(chapter.questionCount) || 0;
    const pool = {
      1: Number(chapter.questionCountEasy) || Math.ceil(count / 3),
      2: Number(chapter.questionCountMedium) || Math.ceil(count / 3),
      3: Number(chapter.questionCountHard) || Math.ceil(count / 3),
    };
    log(`\n==== CHAPTER ${chapter.englishName} (${count} questions: E${pool[1]}/M${pool[2]}/H${pool[3]}) ====`);
    // per-difficulty pass sizes: draws needed for ~95% of each pool, interleaved.
    const quota = { 1: Math.min(45, Math.ceil((3.2 * pool[1]) / 90)), 2: Math.min(45, Math.ceil((3.2 * pool[2]) / 90)), 3: Math.min(45, Math.ceil((3.2 * pool[3]) / 90)) };
    const plan = [];
    while (quota[1] + quota[2] + quota[3] > 0) {
      for (const d of [1, 2, 3]) if (quota[d] > 0) { plan.push(d); quota[d]--; }
    }
    let setsUsed = 0, stagnant = 0;
    for (const d of plan) {
      if (setsUsed >= SETS) break;
      if (Date.now() > deadline - 120000) break;
      const before = seen.size;
      const fresh = await runSet(chapter, d);
      setsUsed++;
      if (fresh < 8) stagnant++; else stagnant = 0;
      log(`   chapter progress: +${fresh} new (set ${setsUsed}/${plan.length}, stagnant=${stagnant})`);
      if (stagnant >= 3) { log('   low yield — moving on.'); break; }
    }
    // count chapter-unique from recorded start-test bodies
    let chUnique = 0;
    for (const c of calls) {
      if (c.method !== 'POST' || !/\/infinite-practice\/start-test/.test(c.url)) continue;
      try { for (const q of JSON.parse(c.body)?.data?.questions || []) if (q.chapterId === chapter.chapterId || q.chapterName === chapter.englishName) chUnique++; } catch (_) {}
    }
    CH_STATS.push({ name: chapter.englishName, chapterId: chapter.chapterId, unique: chUnique, pool: count, sets: setsUsed });
    log(`   CHAPTER DONE: ${chUnique} unique (pool ${count}) in ${setsUsed} sets`);
    writeCapture();
    await sleepLog(400);
  }

  log(`\n==== COLLECT SUMMARY ==== unique questions: ${seen.size} across ${CH_STATS.length} chapters`);
  writeCapture();
  if (!seen.size) process.exit(5);
}

if (MODE === 'recon') recon().catch(e => { console.error('RECON FAILED:', e); process.exit(1); });
else if (MODE === 'collect') collect().catch(e => { console.error('COLLECT FAILED:', e); process.exit(1); });
else { console.error(`Unknown mode: ${MODE}`); process.exit(2); }
