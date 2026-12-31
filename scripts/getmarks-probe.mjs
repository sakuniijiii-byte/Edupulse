#!/usr/bin/env node
// Probe the books + questions API of https://web.getmarks.app (MARKS app).
//
//   * Node 18+ (built-in fetch), zero dependencies.
//   * Run this on YOUR machine with YOUR bearer token — the sandbox has no
//     egress to web.getmarks.app (see docs/getmarks-books-questions-endpoints.md).
//   * The token is read from --token, --token-file or GETMARKS_TOKEN and is
//     NEVER printed, saved, or written to --save output.
//
// Usage:
//   node scripts/getmarks-probe.mjs --list
//   node scripts/getmarks-probe.mjs --no-auth --suite all
//   GETMARKS_TOKEN='<jwt>' node scripts/getmarks-probe.mjs --suite all \
//     --exam 615f0e999476412f48314daf \
//     --subject 615f0c729476412f48314dab \
//     --chapter 6160239d176977e9a4bf6528 \
//     --save ./getmarks-probe-out
//
// Exit codes: 0 = no transport errors · 2 = 401/403 seen with a token (auth
// problem) · 3 = transport/network errors.

import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { readFileSync } from 'node:fs';
import path from 'node:path';

// The JSON API lives on production.getmarks.app; web.getmarks.app is the SPA
// host and answers /api/* with a 404 HTML fallback page (live probe 2026-12-31).
const DEFAULT_BASE = 'https://production.getmarks.app';
const MAX_BODY = 4 * 1024 * 1024; // bytes kept per response for --save
const pad = (s, n) => String(s).padEnd(n);
const truncate = (s, n) => (s.length > n ? s.slice(0, n - 1) + '…' : s);

function parseArgs(argv) {
  const out = {
    base: DEFAULT_BASE, suite: 'all', limit: 300, timeoutMs: 30000,
    list: false, json: false, noAuth: false, save: null, summary: null,
    token: null, tokenFile: null,
    exam: null, subject: null, chapter: null, book: null, module: null, test: null, question: null,
    fromRecon: null,
  };
  const flagsWithValue = new Set(['base', 'suite', 'limit', 'timeout-ms', 'save', 'summary', 'token', 'token-file', 'exam', 'subject', 'chapter', 'book', 'module', 'test', 'question', 'from-recon']);
  for (let i = 0; i < argv.length; i++) {
    let arg = argv[i];
    if (!arg.startsWith('--')) continue;
    let value = null;
    if (arg.includes('=')) { const k = arg.indexOf('='); value = arg.slice(k + 1); arg = arg.slice(0, k); }
    const key = arg.slice(2);
    if (flagsWithValue.has(key)) {
      if (value == null) value = argv[++i] ?? null;
      switch (key) {
        case 'base': out.base = value.replace(/\/+$/, ''); break;
        case 'suite': out.suite = value; break;
        case 'limit': out.limit = Number(value); break;
        case 'timeout-ms': out.timeoutMs = Number(value); break;
        case 'save': out.save = value; break;
        case 'summary': out.summary = value; break;
        case 'token': out.token = value; break;
        case 'token-file': out.tokenFile = value; break;
        case 'exam': out.exam = value; break;
        case 'subject': out.subject = value; break;
        case 'chapter': out.chapter = value; break;
        case 'book': out.book = value; break;
        case 'module': out.module = value; break;
        case 'test': out.test = value; break;
        case 'question': out.question = value; break;
        case 'from-recon': out.fromRecon = value; break;
      }
    } else if (key === 'list') out.list = true;
    else if (key === 'json') out.json = true;
    else if (key === 'no-auth') out.noAuth = true;
    else if (key === 'help' || key === 'h') out.help = true;
  }
  return out;
}

const HELP = `getmarks-probe — probe web.getmarks.app books + questions endpoints

Options:
  --suite books|questions|all   which endpoints to probe (default: all)
  --exam <id>                   cpyqb exam id        e.g. 615f0e999476412f48314daf (JEE Main)
                                also seen: 61a8a124e8ce0dc8a5c62d2c (BITSAT), 616059730283de43c87e3e22 (NEET cpyqb)
  --subject <id>                subject id           e.g. 615f0c729476412f48314dab (Physics), 615f0d109476412f48314dad (Chemistry), 615d70e621450b3f267390c8 (Maths)
  --chapter <id>                chapter id           e.g. 6160239d176977e9a4bf6528, 61602410850888466138f07e
  --book <id>                   neet-bookBundle book id (from /api/v4/neet/books)
  --module <id>                 neet module id (ncert / marks-selected / pyq-marked-ncert)
  --question <id>               question id
  --from-recon <live-chunks.json> probe every GET endpoint the bundle recon found
                                (unique paths from calls[]; ideal for finding public routes)
  --test <id>                   custom-test id
  --limit <n>                   page limit for cpyqb questions (default 300)
  --token <jwt>                 bearer token (prefer GETMARKS_TOKEN or --token-file)
  --token-file <path>           read bearer token from file (first line)
  --no-auth                     probe without a token (expect 401/403; verifies the login wall)
  --save <dir>                  write each response body + report.json into <dir>
  --summary <file.md>           write a Markdown table of the results (handy for CI step summaries)
  --json                        machine-readable report on stdout
  --list                        print the endpoint table, no network
  --base <url>                  override base (default ${DEFAULT_BASE}; use https://web.getmarks.app to confirm the SPA's 404 HTML fallback)
  --timeout-ms <n>              per-request timeout (default 30000)
  --help

Environment: GETMARKS_TOKEN=<jwt>   (same as --token)
The token is never printed, saved, or included in --save output.
`;

function monthOffset(daysAgo) {
  const d = new Date(Date.now() - daysAgo * 86400000);
  return `${d.getFullYear()}-${d.getMonth() + 1}`; // matches the app's YYYY-M (unpadded)
}

function buildEndpoints(ctx) {
  const q = (params) => {
    const sp = new URLSearchParams();
    for (const [k, v] of Object.entries(params)) if (v != null) sp.set(k, v);
    const s = sp.toString();
    return s ? '?' + s : '';
  };
  const start = monthOffset(180);
  const end = monthOffset(0);
  const eps = [];
  const add = (id, suite, path, note) => eps.push({ id, suite, method: 'GET', path, note });

  // ---------- BOOKS ----------
  add('v4-neet-books', 'books', '/api/v4/neet/books', 'Must-Do Digital Books list (module + books[] with banner light/dark, position, isComingSoon)');
  if (ctx.book) {
    add('v4-neet-book-subjects', 'books', `/api/v4/neet/books/${encodeURIComponent(ctx.book)}/subjects`, 'Book bundle subjects (module, book, subjects[])');
    add('v4-neet-analysis-books', 'books', `/api/v4/neet/analysis${q({ module: 'booksBundle', moduleId: ctx.book, difficultyLevel: 'all', startMonth: start, endMonth: end, forceRefresh: 'true', timeframe: 'monthly' })}`, 'Book-bundle progress analysis (shared Progress Overview component)');
  }
  add('v1-tbs-dashboard-details', 'books', '/api/v1/tbs/dashboard/details', 'Textbook Solutions sections → books[] (bookId._id, shortName, coverImage, sectionId, sectionTitle)');
  add('v1-tbs-last-seen-books', 'books', '/api/v1/tbs/dashboard/last-seen-books', 'Textbook Solutions recently opened books');
  if (ctx.module) {
    add('v4-neet-ncert-module-details', 'books', `/api/v4/neet/ncert/${encodeURIComponent(ctx.module)}/details`, 'NCERT Question Bank module details (ncertQsBank/[chapterId]/[moduleId])');
    add('v2-marks-selected-module-subjects', 'books', `/api/v2/marks-selected/module/${encodeURIComponent(ctx.module)}/subjects`, 'Marks-Selected module subjects');
  }
  if (ctx.exam && ctx.module) {
    add('v4-marks-selected-exam-subjects', 'books', `/api/v4/marks-selected/exam/${encodeURIComponent(ctx.exam)}/module/${encodeURIComponent(ctx.module)}/subjects?platform=web`, 'Marks-Selected exam/module subjects (v4)');
    if (ctx.subject) {
      add('v4-marks-selected-exam-chapters', 'books', `/api/v4/marks-selected/exam/${encodeURIComponent(ctx.exam)}/module/${encodeURIComponent(ctx.module)}/subjects/${encodeURIComponent(ctx.subject)}/chapters`, 'Marks-Selected subject chapters (v4)');
    }
  }

  // ---------- QUESTIONS ----------
  if (ctx.chapter) {
    add('v3-cpyqb-chapter-questions', 'questions', `/api/v3/cpyqb/chapters/${encodeURIComponent(ctx.chapter)}/questions${q({ limit: ctx.limit, offset: 0 })}`, 'Chapterwise PYQs — filters {limit,offset,sortBy,isHideOutOfSyllabus,isShowAllQs}, data[] with title.text, questionType, previousYear, yearsAppeared, videoSolution');
  }
  if (ctx.exam) {
    add('v1-cpyqb-exam-subjects', 'questions', `/api/v1/cpyqb/exams/${encodeURIComponent(ctx.exam)}/subjects`, 'Legacy exam subjects (was public 200 in 2023; expect 401 now)');
    add('v2-cpyqb-exam-subjects', 'questions', `/api/v2/cpyqb/exams/${encodeURIComponent(ctx.exam)}/subjects`, 'Exam subjects (v2)');
    add('v4-cpyqb-exam-progress', 'questions', `/api/v4/cpyqb/exam/${encodeURIComponent(ctx.exam)}/progress?pyqFilter=all`, 'Exam progress (pyqFilter=all)');
    add('v3-pyq-mock-exam', 'questions', `/api/v3/pyq-mock/${encodeURIComponent(ctx.exam)}?platform=web&sortBy=newtoold&attemptStatus=all&year=All`, 'PYQ mock tests for exam (medical-pyq / pyq-mt)');
  }
  if (ctx.exam && ctx.subject && ctx.chapter) {
    add('v4-cpyqb-chapter', 'questions', `/api/v4/cpyqb/exam/${encodeURIComponent(ctx.exam)}/subject/${encodeURIComponent(ctx.subject)}/chapter/${encodeURIComponent(ctx.chapter)}?platform=web`, 'Chapter detail: pyqTrends, topicwiseBreakdown, counts (easy/moderate/tough)');
    add('v4-cpyqb-chapter-progress', 'questions', `/api/v4/cpyqb/exam/${encodeURIComponent(ctx.exam)}/subject/${encodeURIComponent(ctx.subject)}/chapter/${encodeURIComponent(ctx.chapter)}/progress?pyqFilter=all&platform=web`, 'Chapter progress {overall:{totalAttempts,totalCorrect,accuracy}, totalQs}');
  }
  if (ctx.question) {
    add('v4-question-details', 'questions', `/api/v4/questions/${encodeURIComponent(ctx.question)}/details?platform=web`, 'Question detail (v4)');
    add('v1-question', 'questions', `/api/v1/questions/${encodeURIComponent(ctx.question)}`, 'Question detail (legacy v1)');
  }
  if (ctx.test) {
    add('v2-custom-test', 'questions', `/api/v2/custom-test/tests/${encodeURIComponent(ctx.test)}`, 'Custom test (v2)');
    add('v4-custom-test', 'questions', `/api/v4/custom-test/${encodeURIComponent(ctx.test)}`, 'Custom test (v4)');
  }
  if (ctx.subject) {
    add('v3-dpp-subject-chapters', 'questions', `/api/v3/dpp/subjects/${encodeURIComponent(ctx.subject)}/chapters?classes=all&sortBy=position`, 'DPP subject chapters');
  }

  // ---------- always-on low-cost inventory probes (401 without token) ----------
  add('v1-cpyqb-chapter-wise', 'questions', '/api/v1/cpyqb/chapter-wise', 'Chapter-wise index (archived 401)');
  add('v3-pyq-mock-root', 'questions', '/api/v3/pyq-mock', 'PYQ mock list (archived 401)');
  add('v4-custom-test-all', 'questions', '/api/v4/custom-test/all?platform=web&testStatus=all&exam=all&limit=25&offset=0', 'Custom tests list');
  add('v3-dpp-landing', 'questions', '/api/v3/dpp/landing/web?platform=web', 'DPP landing');
  add('v2-fc-landing', 'questions', '/api/v2/fc/landing', 'Flash cards landing');
  add('v2-vs-landing', 'questions', '/api/v2/vs/landing', 'Video-solutions landing');
  add('v4-dashboard-settings', 'questions', '/api/v4/dashboard/settings', 'Dashboard settings (paymentFlow, visibleModules)');
  add('v4-dashboard-points', 'questions', '/api/v4/dashboard/points', 'Dashboard points');
  add('v1-learning-activity-weekly', 'questions', `/api/v1/learning-activity/weekly?timestamp=${Date.now()}`, 'Weekly learning activity');
  add('v1-user-target', 'questions', '/api/v1/targets/user-target', 'User target');
  add('v2-points-leaderboard', 'questions', '/api/v2/points-leaderboard/type/daily', 'Daily points leaderboard');
  add('v4-assignment-instructions', 'questions', '/api/v4/assignment/student/instructions', 'Assignment student instructions');
  add('v2-notebook-all', 'questions', '/api/v2/notebook/all?offset=0&limit=35', 'Notebooks list');

  const picked = eps.filter((p) => ctx.suite === 'all' || p.suite === ctx.suite);
  if (!ctx.fromRecon) return picked;

  // endpoints harvested from a live-chunks.json (getmarks-recon.mjs)
  const recon = JSON.parse(readFileSync(ctx.fromRecon, 'utf8'));
  const seen = new Set();
  const out = [];
  for (const c of recon.calls || []) {
    if (String(c.method).toUpperCase() !== 'GET') continue;
    const base = (c.base || '').replace(/\/+$/, '');
    const pathOnly = c.path.startsWith('/') ? c.path : '/' + c.path;
    if (!base.includes('getmarks.app')) continue;
    if (/\/(auth|payment|checkout|order|otp|referral|tracker)\b/i.test(pathOnly)) continue;
    if (/\?.*(token|otp|code)=/i.test(pathOnly)) continue;
    const key = base + pathOnly;
    if (seen.has(key)) continue;
    seen.add(key);
    out.push({
      id: 'recon-' + String(out.length + 1).padStart(3, '0'),
      suite: 'recon',
      method: 'GET',
      path: key,
      note: 'from live bundle: ' + (c.chunk || '?'),
    });
  }
  if (!out.length) { console.error('no GET endpoints found in ' + ctx.fromRecon); process.exit(1); }
  return out;
}

function describe(value) {
  // compact structural summary of a parsed JSON payload
  const typeOf = (v) => (v === null ? 'null' : Array.isArray(v) ? 'array' : typeof v);
  const keys = (o) => (o && typeof o === 'object' && !Array.isArray(o) ? Object.keys(o).slice(0, 12) : null);
  const one = (v) => {
    if (Array.isArray(v)) {
      const k = v[0] && typeof v[0] === 'object' ? keys(v[0]) : null;
      return `array(${v.length})${k ? '[' + k.join(',') + ']' : ''}`;
    }
    if (v && typeof v === 'object') { const k = keys(v); return k ? `object{${k.join(',')}}` : 'object{}'; }
    return typeOf(v);
  };
  if (value == null) return typeOf(value);
  if (Array.isArray(value)) return one(value);
  const out = {};
  for (const k of Object.keys(value).slice(0, 12)) out[k] = one(value[k]);
  return out;
}

async function probe(ep, ctx, token) {
  const url = /^https?:\/\//.test(ep.path) ? ep.path : ctx.base + ep.path;
  const headers = { Accept: 'application/json, text/plain, */*' };
  if (token) headers.Authorization = 'Bearer ' + token;
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), ctx.timeoutMs);
  const started = Date.now();
  let status = 0, contentType = '', body = '', json = null, error = null, location = null, htmlTitle = null, snippet = null, jsonError = null;
  try {
    const res = await fetch(url, { method: ep.method, headers, signal: ctrl.signal, redirect: 'manual' });
    status = res.status;
    contentType = (res.headers.get('content-type') || '').split(';')[0];
    location = res.headers.get('location');
    body = await res.text();
    if (body.length > MAX_BODY) body = body.slice(0, MAX_BODY) + `\n/* truncated: ${MAX_BODY} byte cap */`;
    try { json = JSON.parse(body); } catch { /* not JSON (e.g. login HTML) */ }
    if (json && typeof json === 'object' && json.error && typeof json.error === 'object') {
      jsonError = { code: json.error.code ?? null, type: json.error.type ?? null, message: typeof json.error.message === 'string' ? json.error.message.slice(0, 200) : null };
    }
    if (json == null && body) {
      const m = body.match(/<title[^>]*>([^<]{0,200})<\/title>/i);
      if (m) htmlTitle = m[1].trim();
      snippet = body.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ').replace(/\s+/g, ' ').trim().slice(0, 300);
    }
  } catch (e) {
    error = e && e.name === 'AbortError' ? 'timeout' : ((e && e.message) || String(e));
  } finally { clearTimeout(timer); }
  return {
    id: ep.id, suite: ep.suite, method: ep.method, path: ep.path, note: ep.note,
    status, contentType, location, ms: Date.now() - started, bytes: body.length,
    htmlTitle, snippet, jsonError,
    shape: json != null ? describe(json) : null, error,
    body, // kept in memory only for --save
  };
}

async function main() {
  const ctx = parseArgs(process.argv.slice(2));
  if (ctx.help) { process.stdout.write(HELP); return 0; }
  if (!['books', 'questions', 'all', 'recon'].includes(ctx.suite)) { console.error(`--suite must be books|questions|all|recon (got ${ctx.suite})`); return 1; }

  // token: never log it
  let token = ctx.token;
  if (!token && ctx.tokenFile) token = (await readFile(ctx.tokenFile, 'utf8')).split(/\r?\n/)[0].trim();
  if (!token && process.env.GETMARKS_TOKEN) token = process.env.GETMARKS_TOKEN.trim();
  if (ctx.noAuth) token = null;
  if (!token && !ctx.noAuth && !ctx.list) {
    console.error('No token: pass --token/--token-file, set GETMARKS_TOKEN, or use --no-auth to confirm 401s.');
    console.error('Run `node scripts/getmarks-probe.mjs --help` for details.');
    return 1;
  }

  const eps = buildEndpoints(ctx);
  if (ctx.list) {
    const rows = eps.map((e) => ({ suite: e.suite, id: e.id, method: e.method, path: e.path, note: e.note }));
    if (ctx.json) console.log(JSON.stringify(rows, null, 2));
    else {
      console.log(`${eps.length} endpoints (${ctx.suite} suite) on ${ctx.base}\n`);
      for (const e of eps) console.log(`${pad(e.suite, 9)} ${pad(e.method, 4)} ${e.path}\n${''.padEnd(14)}${e.note}`);
    }
    return 0;
  }

  const results = [];
  for (const ep of eps) results.push(await probe(ep, ctx, token));

  const authDenied = results.filter((r) => r.status === 401 || r.status === 403);
  const transport = results.filter((r) => r.error);
  const ok = results.filter((r) => r.status >= 200 && r.status < 300);
  const other = results.filter((r) => !r.error && r.status !== 0 && !(r.status >= 200 && r.status < 300) && r.status !== 401 && r.status !== 403);

  if (ctx.json) {
    console.log(JSON.stringify(results.map(({ body, ...rest }) => rest), null, 2));
  } else {
    console.log(`getmarks probe · base=${ctx.base} · token=${token ? `present (len ${token.length})` : 'none'} · suite=${ctx.suite}`);
    console.log(`${pad('#', 3)} ${pad('suite', 9)} ${pad('status', 6)} ${pad('type', 10)} ${pad('ms', 5)} ${pad('bytes', 8)} id / path\n`);
    results.forEach((r, i) => {
      const st = r.error ? r.error.toUpperCase() : String(r.status);
      const ct = (r.contentType || '—').replace(/^(application|text)\//, '').slice(0, 10);
      console.log(`${pad(String(i + 1), 3)} ${pad(r.suite, 9)} ${pad(st, 6)} ${pad(ct, 10)} ${pad(r.ms, 5)} ${pad(String(r.bytes), 8)} ${r.id}  ${truncate(r.path, 110)}`);
      if (r.shape) console.log(`${''.padEnd(17)}shape: ${JSON.stringify(r.shape)}`);
      if (r.status >= 200 && r.status < 300 && r.bytes === 0) console.log(`${''.padEnd(17)}note: empty body`);
      if (!r.error && r.status >= 300 && r.status < 400) console.log(`${''.padEnd(17)}note: ${r.status} → ${r.location || '(no location)'}`);
      if (r.jsonError && (r.jsonError.message || r.jsonError.code)) console.log(`${''.padEnd(17)}error: ${JSON.stringify(r.jsonError)}`);
      if (r.htmlTitle || r.snippet) console.log(`${''.padEnd(17)}html: ${JSON.stringify(r.htmlTitle)} ${r.snippet ? '· ' + truncate(r.snippet, 120) : ''}`);
    });
    console.log(`\nsummary: ${results.length} probed · ${ok.length} 2xx · ${authDenied.length} 401/403 · ${other.length} other non-2xx · ${transport.length} transport errors`);
    if (token && authDenied.length) console.log('hint: 401/403 with a token usually means expired/invalid token, or a module that is not enabled on the account.');
    if (!token) console.log('hint: --no-auth mode expects 401/403; any 2xx here is a public endpoint (worth recording).');
  }

  if (ctx.save) {
    await mkdir(ctx.save, { recursive: true });
    for (const [i, r] of results.entries()) {
      const name = `${String(i + 1).padStart(2, '0')}-${r.id}${r.body && r.body.trim().startsWith('{') ? '.json' : '.txt'}`;
      await writeFile(path.join(ctx.save, name), r.body ?? '');
    }
    const report = results.map(({ body, ...rest }) => rest);
    await writeFile(path.join(ctx.save, 'report.json'), JSON.stringify({ probedAt: new Date().toISOString(), base: ctx.base, tokenUsed: Boolean(token), results: report }, null, 2));
    if (!ctx.json) console.log(`saved ${results.length} responses + report.json to ${ctx.save}`);
  }

  if (ctx.summary) {
    const esc = (s) => String(s).replace(/\|/g, '\\|').replace(/`/g, "'");
    const rows = results.map((r, i) => {
      const st = r.error ? `ERR ${r.error}` : String(r.status);
      const ct = (r.contentType || '—').replace(/^(application|text)\//, '');
      const note = r.location ? ` → ${r.location}` : '';
      const title = r.htmlTitle ? ` · \`${esc(r.htmlTitle)}\`` : '';
      const err = r.jsonError && r.jsonError.message ? ` · \`${esc(r.jsonError.message)}\`` : '';
      return `| ${i + 1} | ${r.suite} | ${st}${note} | ${esc(ct)} | ${r.ms} | ${r.bytes} | \`${esc(r.id)}\` | \`${esc(r.path)}\`${title}${err} |`;
    });
    let md = [
      `## getmarks probe — ${ctx.base}`,
      '',
      `- suite: \`${ctx.suite}\` · token: ${token ? 'present (not printed)' : 'none'} · probed at ${new Date().toISOString()}`,
      `- summary: ${results.length} probed · ${ok.length} 2xx · ${authDenied.length} 401/403 · ${other.length} other non-2xx · ${transport.length} transport errors`,
      '',
      '| # | suite | status | type | ms | bytes | id | path | title / api error |',
      '|---|---|---|---|---|---|---|---|---|',
      ...rows,
      '',
    ].join('\n');
    const snips = results.filter((r) => r.snippet).map((r) => `- \`${r.id}\` → ${r.snippet.slice(0, 200)}`);
    if (snips.length) md += '\n### Non-JSON bodies (tags stripped, 200 chars)\n\n' + snips.join('\n') + '\n';
    await writeFile(ctx.summary, md);
    if (!ctx.json) console.log(`wrote ${ctx.summary}`);
  }

  if (transport.length) return 3;
  if (token && authDenied.length) return 2;
  return 0;
}

main().then((code) => { process.exitCode = code; }).catch((e) => { console.error(e); process.exitCode = 1; });