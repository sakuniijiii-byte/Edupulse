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
// Be polite: small delays between API calls, capped set sizes, no retries
// storms. This mirrors what the site's own client does, just headless.

import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const OUT_DIR = path.join(ROOT, 'eduvibe-recon');
const CAPTURE_DIR = path.join(ROOT, 'scripts/eduvibe-infinite-capture');
const SITE = 'https://pw.eduvibe.cc.cd';
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const PW_HEADERS = { 'client-id': '5eb393ee95fab7468a79d189', 'client-type': 'WEB', 'client-version': '300' };
const EXAM_CATEGORY = 'vckzned6mqjlkub8wsfh605rp';
const API_BASES = ['https://api.penpencil.cc.cd', 'https://api.penpencil.co'];
const AUTH_BASES = ['https://auth.penpencil.cc.cd', 'https://auth.penpencil.co'];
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

async function http(url, { method = 'GET', headers = {}, body = null, gate = null, timeoutMs = 25000 } = {}) {
  const init = { method, headers: { 'user-agent': UA, accept: '*/*', 'accept-language': 'en-US,en;q=0.9', ...(headers || {}) }, signal: AbortSignal.timeout(timeoutMs) };
  if (body != null) init.body = typeof body === 'string' ? body : JSON.stringify(body);
  if (gate) Object.assign(init.headers, await gate(init.method, url, init.body));
  const started = Date.now();
  let res, text = null, err = null;
  try {
    res = await fetch(url, init);
    const ct = res.headers.get('content-type') || '';
    if (ct.includes('json') || ct.includes('text') || ct.includes('javascript') || ct.includes('html')) text = await res.text();
  } catch (e) { err = e; }
  const entry = {
    via: 'actions', url, method, status: res ? res.status : 0, contentType: res ? res.headers.get('content-type') : '',
    ms: Date.now() - started,
    cfRay: res ? (res.headers.get('cf-ray') || '') : '',
    cfMitigated: res ? (res.headers.get('cf-mitigated') || '') : '',
    reqBody: typeof init.body === 'string' ? init.body : null,
    error: err ? String(err.message || err) : null,
    body: text != null && text.length < 8_000_000 ? text : (text ? text.slice(0, 8_000_000) : null),
  };
  if (gate) entry.gated = true;
  return { entry, res, text };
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
    log(`   status=${e.status} cfRay=${e.cfRay} cfMitigated=${e.cfMitigated} bytes=${(e.body || '').length}`);
    if (e.status === 200 && e.body) {
      const html = e.body;
      const urls = new Set();
      for (const m of html.matchAll(/<script[^>]+src=["']([^"']+)["']/gi)) urls.add(m[1]);
      for (const m of html.matchAll(/<link[^>]+href=["']([^"']+\.js[^"']*)["']/gi)) urls.add(m[1]);
      for (const u of urls) {
        try { assets.add(new URL(u, pageUrl).href); } catch (_) {}
      }
      manifest.pages.push({ url: pageUrl, status: e.status, bytes: html.length, assets: [...urls] });
      if (!urls.size) log('   (no <script src> found in HTML)');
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
      let count = -1, idx = -1;
      count = text.split(term).length - 1;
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

  // 3. Probe the practice API from several origins, with/without auth.
  const probeTargets = [
    { label: 'subjects-noauth', method: 'GET', url: `${API_BASES[0]}/v3/batches/${BATCH}/infinitePractice/subjects`, headers: { ...PW_HEADERS } },
  ];
  const probes = [];
  for (const t of probeTargets) {
    log(`\n== PROBE ${t.label}: ${t.url}`);
    const e = await timedHttp({ url: t.url, method: t.method, headers: t.headers, body: t.body });
    log(`   status=${e.status} cfMitigated=${e.cfMitigated} body=${mask((e.body || '').slice(0, 220))}`);
    probes.push({ ...t, status: e.status, cfMitigated: e.cfMitigated, bodyHead: (e.body || '').slice(0, 600), error: e.error });
  }
  manifest.probes = probes;
  writeFileSync(path.join(OUT_DIR, 'manifest.json'), JSON.stringify(manifest, null, 2));
  writeFileSync(path.join(OUT_DIR, 'probe-capture.json'), JSON.stringify({ kind: 'eduvibe-infinite-capture', startedAt: manifest.generatedAt, pageUrl: pages[1], calls }, null, 2));

  // 4. Machine-readable summary for the next step.
  const gateHits = Object.fromEntries(manifest.bundles.map(b => [b.url.split('/').pop(), Object.keys(b.hits)]));
  log('\n==== RECON SUMMARY ====');
  log(JSON.stringify({ pages: manifest.pages, bundleCount: manifest.bundles.length, gateHits, probes }, null, 1));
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
