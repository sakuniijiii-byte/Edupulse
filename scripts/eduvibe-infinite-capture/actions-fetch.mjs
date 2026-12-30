#!/usr/bin/env node
// Headless EduVibe "Infinite Practice" fetcher for GitHub Actions.
//
// Runs on a GH runner (full internet egress) in two modes:
//
//   recon    Fetch the site shell + all JS bundles, locate the request-gate
//            code (x-request-signature / x-request-timestamp / x-puzzle-nonce),
//            save excerpts + full bundles to eduvibe-recon/ for analysis, and
//            probe the practice API (with and without auth headers) to see
//            exactly which gate applies where. Nothing here needs secrets.
//
//   collect  Generate the gate headers (scripts/eduvibe-infinite-capture/
//            header-solver.mjs, implemented from the recon bundle), sign in via
//            the bypass auth endpoint, then walk subjects → chapters →
//            start-test sets → submit → test-solution and write a capture file
//            in the same format the console recorder produces
//            (scripts/eduvibe-infinite-capture/eduvibe-actions-capture.json),
//            ready for scripts/import-eduvibe-infinite-practice.mjs.
//
// Networking uses raw node:https with a DNS-over-HTTPS fallback (system DNS has
// been flaky for the .cc.cd nameservers from CI), SNI pinned via servername,
// plus a curl cross-check so failures are diagnosable from the log.
// Be polite: small delays between API calls, capped set sizes, no retry storms.

import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import dns from 'node:dns';
import nodeHttps from 'node:https';
import nodeHttp from 'node:http';
import { execFile } from 'node:child_process';
import path from 'node:path';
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
const AUTH_BASES = ['https://auth.penpencil.cc.cd', 'https://auth.penpencil.co'];
const DOH = ['https://cloudflare-dns.com/dns-query?name=%H&type=A', 'https://dns.google/resolve?name=%H&type=A'];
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
const SETS = Math.max(1, Math.min(10, Number(arg('sets', '3')) || 3));

const log = (...a) => console.log(...a);
const mask = s => String(s).replace(/(ey[A-Za-z0-9_-]{8})[A-Za-z0-9._-]+([A-Za-z0-9_-]{6})/g, '$1…$2');
const sleepLog = async ms => { log(`  …waiting ${ms}ms`); await sleep(ms); };

// Recorded calls in the console-recorder format (importer-compatible).
const calls = [];
function record(entry) { calls.push(entry); }

// ------------------------------------------------------------------ DNS ----

const dnsCache = new Map();
async function resolveHost(host) {
  if (dnsCache.has(host)) return dnsCache.get(host);
  let ips = null, via = null;
  for (const [family, label] of [[4, 'system-A'], [6, 'system-AAAA']]) {
    try {
      const r = await dns.promises[`resolve${family === 4 ? '4' : '6'}`](host);
      if (r && r.length) { ips = r; via = label; break; }
    } catch (_) {}
  }
  if (!ips) {
    for (const tpl of DOH) {
      try {
        const u = tpl.replace('%H', encodeURIComponent(host));
        const r = await fetch(u, { headers: { accept: 'application/dns-json' }, signal: AbortSignal.timeout(8000) });
        const j = await r.json();
        const answers = (j.Answer || []).filter(a => a.type === 1).map(a => a.data);
        if (answers.length) { ips = answers; via = 'doh'; break; }
      } catch (_) {}
    }
  }
  const out = ips && ips.length ? { ips, via } : null;
  if (out) dnsCache.set(host, out);
  return out;
}

// ----------------------------------------------------------- raw requests ---

// Minimal https/http client (no undici) with DoH-backed DNS, redirect support
// and full diagnostics. Returns {status, headers, body, error, ip, via}.
function rawRequest(urlStr, { method = 'GET', headers = {}, body = null, timeoutMs = 25000, maxRedirects = 3 } = {}) {
  return new Promise(async resolve => {
    let u;
    try { u = new URL(urlStr); } catch (e) { return resolve({ status: 0, headers: {}, body: null, error: `bad URL: ${e.message}` }); }
    const resolved = await resolveHost(u.hostname);
    if (!resolved) return resolve({ status: 0, headers: {}, body: null, error: `DNS: could not resolve ${u.hostname}` });
    const ip = resolved.ips[0];
    const lib = u.protocol === 'http:' ? nodeHttp : nodeHttps;
    const req = lib.request({
      host: ip,
      port: u.port || (u.protocol === 'http:' ? 80 : 443),
      path: u.pathname + u.search,
      method,
      servername: u.hostname, // SNI
      headers: { host: u.hostname, 'user-agent': UA, accept: '*/*', 'accept-language': 'en-US,en;q=0.9', ...headers },
      timeout: timeoutMs,
    }, res => {
      const chunks = [];
      res.on('data', c => { if (chunks.reduce((n, x) => n + x.length, 0) < 24_000_000) chunks.push(c); });
      res.on('end', () => {
        const text = Buffer.concat(chunks).toString('utf8');
        const location = res.headers.location;
        if (maxRedirects > 0 && location && res.statusCode >= 300 && res.statusCode < 400) {
          const next = new URL(location, u).href;
          rawRequest(next, { method: 'GET', headers, body: null, timeoutMs, maxRedirects: maxRedirects - 1 })
            .then(r2 => resolve({ ...r2, redirectedTo: next }));
          return;
        }
        resolve({ status: res.statusCode, headers: res.headers, body: text, ip, via: resolved.via, error: null });
      });
    });
    req.on('timeout', () => { req.destroy(Error('timeout')); });
    req.on('error', e => resolve({ status: 0, headers: {}, body: null, ip, via: resolved.via, error: String(e.message || e) }));
    if (body != null) req.write(typeof body === 'string' ? body : JSON.stringify(body));
    req.end();
  });
}

function curlProbe(url) {
  return new Promise(resolve => {
    execFile('curl', ['-sS', '-o', '/dev/null', '-D', '-', '-A', UA, '--max-time', '20', url], { timeout: 25000 }, (err, stdout, stderr) => {
      resolve({ ok: !err, code: err ? String(err.code) : null, head: String(stdout).split('\r\n').slice(0, 8).join(' | '), stderr: String(stderr).slice(0, 300) });
    });
  });
}

async function http(url, { method = 'GET', headers = {}, body = null, gate = null, timeoutMs = 25000 } = {}) {
  const finalHeaders = { 'user-agent': UA, accept: '*/*', 'accept-language': 'en-US,en;q=0.9', ...(headers || {}) };
  if (body != null && typeof body !== 'string') body = JSON.stringify(body);
  if (gate) Object.assign(finalHeaders, await gate(method, url, body));
  const started = Date.now();
  const r = await rawRequest(url, { method, headers: finalHeaders, body, timeoutMs });
  const ct = (r.headers && (r.headers['content-type'] || r.headers['Content-Type'])) || '';
  const entry = {
    via: 'actions', url, method, status: r.status || 0, contentType: ct,
    ms: Date.now() - started,
    cfRay: (r.headers && (r.headers['cf-ray'] || '')) || '',
    cfMitigated: (r.headers && (r.headers['cf-mitigated'] || '')) || '',
    server: (r.headers && (r.headers.server || '')) || '',
    ip: r.ip || '', dns: r.via || '',
    reqHeaders: Object.fromEntries(Object.entries(finalHeaders).filter(([k]) => ['authorization', 'client-id', 'client-type', 'client-version', 'content-type'].includes(k) || k.startsWith('x-')).map(([k, v]) => [k, k === 'authorization' ? mask(v) : String(v).slice(0, 400)])),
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
  const manifest = { generatedAt: new Date().toISOString(), site: SITE, dns: {}, pages: [], bundles: [], probes: [], curl: {} };

  // 0. DNS + curl connectivity diagnostics (why did node fetch fail last time?).
  for (const host of ['pw.eduvibe.cc.cd', 'api.penpencil.cc.cd', 'auth.penpencil.cc.cd']) {
    const r = await resolveHost(host);
    manifest.dns[host] = r || 'unresolved';
    log(`DNS ${host} → ${r ? `${r.ips[0]} (${r.via}, ${r.ips.length} records)` : 'UNRESOLVED'}`);
  }
  const curl = await curlProbe(`${SITE}/`);
  manifest.curl.site = curl;
  log(`curl ${SITE}/ → ${curl.ok ? 'ok' : `FAILED ${curl.code}`} ${curl.stderr} | ${curl.head.slice(0, 200)}`);
  const curlApi = await curlProbe(`${API_BASES[0]}/v3/batches/${BATCH}/infinitePractice/subjects`);
  manifest.curl.api = curlApi;
  log(`curl api subjects → ${curlApi.ok ? 'ok' : `FAILED ${curlApi.code}`} ${curlApi.stderr} | ${curlApi.head.slice(0, 200)}`);

  // 1. Site shell pages (deep link included).
  const pages = [
    `${SITE}/`,
    `${SITE}/infinite-practice?batchId=${BATCH}&epuidrive=1&epsubj=${encodeURIComponent(SUBJECT)}&epch=${CHAPTER_INDEX || 3}`,
  ];
  const assets = new Set();
  for (const pageUrl of pages) {
    log(`\n== GET ${pageUrl}`);
    const e = await timedHttp({ url: pageUrl });
    log(`   status=${e.status} ip=${e.ip} dns=${e.dns} cfRay=${e.cfRay} cfMitigated=${e.cfMitigated} bytes=${(e.body || '').length} err=${e.error || '-'}`);
    if (e.status === 200 && e.body) {
      const html = e.body;
      const urls = new Set();
      for (const m of html.matchAll(/<script[^>]+src=["']([^"']+)["']/gi)) urls.add(m[1]);
      for (const m of html.matchAll(/<link[^>]+href=["']([^"']+\.js[^"']*)["']/gi)) urls.add(m[1]);
      for (const u of urls) {
        try { assets.add(new URL(u, pageUrl).href); } catch (_) {}
      }
      manifest.pages.push({ url: pageUrl, status: e.status, bytes: html.length, assets: [...urls] });
      if (!urls.size) log('   (no <script src> found in HTML — saving page head for inspection)');
      const head = path.join(OUT_DIR, 'excerpts', `page-${manifest.pages.length}.html`);
      writeFileSync(head, html.slice(0, 200_000));
    } else {
      manifest.pages.push({ url: pageUrl, status: e.status, bytes: (e.body || '').length, note: e.error || (e.cfMitigated ? `cloudflare ${e.cfMitigated}` : '') });
    }
  }

  // 2. Download JS bundles and grep for the gate terms.
  let n = 0;
  for (const url of [...assets].slice(0, 25)) {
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

  // 3. Probe the practice API (no auth), all origins.
  const probes = [];
  for (const base of API_BASES.slice(0, 1)) {
    const url = `${base}/v3/batches/${BATCH}/infinitePractice/subjects`;
    log(`\n== PROBE subjects (no auth): ${url}`);
    const e = await timedHttp({ url, headers: { ...PW_HEADERS } });
    log(`   status=${e.status} ip=${e.ip} dns=${e.dns} err=${e.error || '-'} body=${mask((e.body || '').slice(0, 220))}`);
    probes.push({ url, status: e.status, cfMitigated: e.cfMitigated, bodyHead: (e.body || '').slice(0, 600), error: e.error });
  }
  manifest.probes = probes;
  writeFileSync(path.join(OUT_DIR, 'manifest.json'), JSON.stringify(manifest, null, 2));
  writeFileSync(path.join(OUT_DIR, 'probe-capture.json'), JSON.stringify({ kind: 'eduvibe-infinite-capture', startedAt: manifest.generatedAt, pageUrl: pages[1], calls }, null, 2));

  log('\n==== RECON SUMMARY ====');
  log(JSON.stringify({ dns: manifest.dns, curl: manifest.curl, pages: manifest.pages.map(p => ({ url: p.url, status: p.status, note: p.note || '' })), bundleCount: manifest.bundles.length, gateHits: Object.fromEntries(manifest.bundles.map(b => [b.url.split('/').pop().slice(0, 40), Object.keys(b.hits)])), probes: probes.map(p => ({ status: p.status, error: p.error, head: p.bodyHead.slice(0, 120) })) }, null, 1));
}

// -------------------------------------------------------------- collect ----

async function collect() {
  const solverPath = path.join(CAPTURE_DIR, 'header-solver.mjs');
  if (!existsSync(solverPath)) {
    log('header-solver.mjs is missing — run mode=recon first, implement the gate from the saved bundles, then re-run collect.');
    process.exit(3);
  }
  const solver = await import(solverPath);
  const gate = (method, url, body) => solver.gateHeaders({ method, url, body });
  log('Gate solver:', solver.describe ? solver.describe() : '(loaded)');

  // 1. Bypass auth → token.
  let token = null;
  for (const base of AUTH_BASES) {
    log(`\n== POST ${base}/bypass`);
    const e = await timedHttp({ url: `${base}/bypass`, method: 'POST', headers: { 'content-type': 'application/json', ...PW_HEADERS }, body: JSON.stringify({}), gate });
    log(`   status=${e.status} body=${mask((e.body || '').slice(0, 160))}`);
    let j = null; try { j = JSON.parse(e.body || 'null'); } catch (_) {}
    const t = j && (j.token || j?.data?.token || j?.access_token || j?.data?.access_token || j?.authToken || j?.data?.authToken);
    if (e.status === 200 && t) { token = String(t); log('   bypass token acquired (masked):', mask(token).slice(0, 40) + '…'); break; }
  }
  if (!token) log('   (no bypass token — continuing without auth; gate may still allow practice)');

  // 2. Subjects.
  const authHeaders = { ...PW_HEADERS, ...(token ? { authorization: `Bearer ${token}` } : {}) };
  let subjects = null, subjectsOrigin = null;
  for (const base of API_BASES) {
    log(`\n== GET ${base}/v3/batches/${BATCH}/infinitePractice/subjects`);
    const e = await timedHttp({ url: `${base}/v3/batches/${BATCH}/infinitePractice/subjects`, headers: authHeaders, gate });
    log(`   status=${e.status} body=${mask((e.body || '').slice(0, 200))}`);
    let j = null; try { j = JSON.parse(e.body || 'null'); } catch (_) {}
    if (e.status === 200 && j?.data?.subjects?.length) { subjects = j.data.subjects; subjectsOrigin = base; break; }
  }
  if (!subjects) { log('FAILED: subjects unavailable on all API origins.'); process.exit(4); }
  const subject = subjects.find(s => (s.englishName || '').toLowerCase() === SUBJECT.toLowerCase())
    || subjects.find(s => /botany|zoology|biolog/i.test(s.englishName || '')) || subjects[0];
  log(`Subject: ${subject.englishName} (${subject.subjectId})`);
  await sleepLog(DELAY_MS);

  // 3. Chapters.
  log(`\n== GET chapters?subjectId=${subject.subjectId}`);
  const chE = await timedHttp({ url: `${subjectsOrigin}/v3/batches/${BATCH}/infinitePractice/chapters?subjectId=${encodeURIComponent(subject.subjectId)}`, headers: authHeaders, gate });
  let chapters = null; try { chapters = JSON.parse(chE.body || 'null')?.data; } catch (_) {}
  if (!Array.isArray(chapters) || !chapters.length) { log('FAILED: chapters unavailable.'); process.exit(4); }
  log(`Chapters: ${chapters.length}; ${chapters.slice(0, 6).map(c => `${c.englishName} (${c.questionCount})`).join(' | ')} …`);
  const chapter = (CHAPTER_NAME && chapters.find(c => (c.englishName || '').toLowerCase() === CHAPTER_NAME.toLowerCase()))
    || (CHAPTER_INDEX && chapters[CHAPTER_INDEX - 1])
    || chapters[0];
  log(`Selected chapter: ${chapter.englishName} (${chapter.chapterId}, questionCount=${chapter.questionCount})`);
  await sleepLog(DELAY_MS);

  // 4. Practice sets → submit → solutions.
  const questions = new Map();
  let solutions = 0;
  for (let set = 1; set <= SETS; set++) {
    const want = Math.max(5, Math.min(Number(chapter.questionCount) || 90, 90));
    const req = {
      exams: [], examCategory: EXAM_CATEGORY, testMode: 'PRACTICE',
      questionsCount: want, chapters: [{ chapterId: chapter.chapterId, classId: chapter.classId }],
      subject: subject.subjectId, difficultyLevel: [1, 2, 3], isReattempt: false, language: 'English',
    };
    log(`\n== SET ${set}/${SETS}: POST start-test (want ${want})`);
    const st = await timedHttp({ url: `${subjectsOrigin}/v3/test-service/${BATCH}/infinitePractice/v2/start-test`, method: 'POST', headers: { ...authHeaders, 'content-type': 'application/json' }, body: JSON.stringify(req), gate });
    let data = null; try { data = JSON.parse(st.body || 'null')?.data; } catch (_) {}
    if (!data?.questions?.length) { log(`   start-test returned no questions (status ${st.status}); body=${mask((st.body || '').slice(0, 200))}`); await sleepLog(1200); continue; }
    log(`   got ${data.questions.length} questions (testId=${data._id})`);
    for (const q of data.questions) if (q.questionId && !questions.has(q.questionId)) questions.set(q.questionId, q);
    await sleepLog(DELAY_MS);

    const questionsResponse = data.questions.map((x, i) => ({
      questionId: x.questionId, status: 'SKIPPED', chapterId: x.chapterId || chapter.chapterId,
      timeTaken: 3, questionNumber: i + 1, markedSolutions: [], difficulty: x.difficulty, type: x.type,
    }));
    log('   POST submit-test (all SKIPPED) to reveal answers');
    const sub = await timedHttp({ url: `${subjectsOrigin}/v3/test-service/${data._id}/infinitePractice/submit-test`, method: 'POST', headers: { ...authHeaders, 'content-type': 'application/json' }, body: JSON.stringify({ questionsResponse }), gate });
    let rows = null; try { rows = JSON.parse(sub.body || 'null')?.data?.questionsResponses; } catch (_) {}
    if (!Array.isArray(rows) || !rows.length) {
      log('   submit-test gave no solutions; trying GET test-solution');
      await sleepLog(DELAY_MS);
      const sol = await timedHttp({ url: `${subjectsOrigin}/v3/test-service/${data._id}/infinitePractice/test-solution`, headers: authHeaders, gate });
      try { rows = JSON.parse(sol.body || 'null')?.data?.questionsResponses; } catch (_) {}
    }
    if (Array.isArray(rows)) { solutions += rows.length; log(`   solutions rows: ${rows.length}`); }
    else log('   (no solution rows for this set)');
    await sleepLog(DELAY_MS);
  }

  log(`\n==== COLLECT SUMMARY ==== unique questions: ${questions.size}, solution rows seen: ${solutions}`);
  const captureFile = path.join(CAPTURE_DIR, 'eduvibe-actions-capture.json');
  writeFileSync(captureFile, JSON.stringify({
    kind: 'eduvibe-infinite-capture',
    startedAt: new Date().toISOString(),
    pageUrl: `${SITE}/infinite-practice?batchId=${BATCH}&epuidrive=1&epsubj=${encodeURIComponent(SUBJECT)}&epch=${CHAPTER_INDEX || 3}`,
    via: 'github-actions',
    note: 'Captured headlessly on GitHub Actions with generated gate headers. Answers/solutions from submit-test/test-solution payloads.',
    calls,
  }, null, 1));
  log(`Capture written → ${path.relative(ROOT, captureFile)} (${calls.length} calls)`);
  if (!questions.size) process.exit(5);
}

if (MODE === 'recon') recon().catch(e => { console.error('RECON FAILED:', e); process.exit(1); });
else if (MODE === 'collect') collect().catch(e => { console.error('COLLECT FAILED:', e); process.exit(1); });
else { console.error(`Unknown mode: ${MODE}`); process.exit(2); }
