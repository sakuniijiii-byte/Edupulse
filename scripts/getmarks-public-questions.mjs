#!/usr/bin/env node
// Crawl the PUBLIC, server-rendered MARKS question pages on www.getmarks.app
// (no login, no token) and turn them into question records.
//
// Why: every /api/* endpoint on production.getmarks.app needs a bearer token,
// but the site publishes one SEO page per question at
//   https://www.getmarks.app/exams/questions/<slug>-<24hexId>
// which renders the stem, the four options, the correct option and the worked
// solution. Those pages are anonymous, indexable and link to sibling
// questions ("related"), so a breadth-first crawl from a handful of seeds
// yields a real question bank without touching the authenticated API.
//
//   node scripts/getmarks-public-questions.mjs --dump-props \
//     --seed https://www.getmarks.app/exams/questions/polar-molecules-are-the-molecules-66bcc019ae81d148616b269a
//   node scripts/getmarks-public-questions.mjs --seeds seeds.txt --max 400 --out docs/getmarks-public
//
// Output: <out>/public-questions.json + .jsonl + .md (summary) and, with
// --dump-props, <out>/sample-page.json (the raw __NEXT_DATA__ of the first
// page, used to pin the schema down).
//
// Politeness: 1 request at a time, 250 ms gap, 4 MB body cap, retries with
// backoff. Only GETs to www.getmarks.app.

import { mkdir, writeFile, readFile } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const flag = (n) => args.includes('--' + n);
const opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const OUT = opt('out', 'docs/getmarks-public');
const MAX = Number(opt('max', '200'));
const GAP_MS = Number(opt('gap', '250'));
const DUMP = flag('dump-props');
const DUMP_HTML = opt('dump-html', null);
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';

const seeds = [];
for (let i = 0; i < args.length; i++) if (args[i] === '--seed' && args[i + 1]) seeds.push(args[i + 1]);
const seedsFile = opt('seeds', null);
if (seedsFile) for (const l of (await readFile(seedsFile, 'utf8')).split(/\r?\n/)) { const t = l.trim(); if (t && !t.startsWith('#')) seeds.push(t); }

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const stripTags = (s) => String(s || '').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, ' ').trim();

async function get(url) {
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const res = await fetch(url, { headers: { 'user-agent': UA, accept: 'text/html,application/xhtml+xml' }, redirect: 'follow' });
      const text = (await res.text()).slice(0, 4 * 1024 * 1024);
      return { ok: res.ok, status: res.status, finalUrl: res.url, text };
    } catch (e) {
      if (attempt === 2) return { ok: false, status: 0, finalUrl: url, text: '', error: String((e && e.message) || e) };
      await sleep(500 * (attempt + 1));
    }
  }
}

const QID_RE = /\/exams\/questions\/[a-z0-9-]*?([0-9a-f]{24})(?:[/?#]|$)/i;
const LINK_RE = /href="(\/exams\/questions\/[^"]+)"/g;

function nextData(html) {
  const m = html.match(/<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>/);
  if (!m) return null;
  try { return JSON.parse(m[1]); } catch { return null; }
}

// ---- generic extraction from __NEXT_DATA__ pageProps -----------------------
function findQuestionObject(node, depth = 0, seen = new Set()) {
  if (!node || typeof node !== 'object' || depth > 8 || seen.has(node)) return null;
  seen.add(node);
  if (Array.isArray(node)) { for (const v of node) { const r = findQuestionObject(v, depth + 1, seen); if (r) return r; } return null; }
  const keys = Object.keys(node);
  const hasText = keys.some((k) => /question|stem|text|title/i.test(k) && typeof node[k] === 'string' && node[k].length > 15);
  const hasOpts = keys.some((k) => /option/i.test(k) && Array.isArray(node[k]));
  if (hasText && hasOpts) return node;
  for (const k of keys) { const r = findQuestionObject(node[k], depth + 1, seen); if (r) return r; }
  return null;
}

function normOptions(raw) {
  if (!Array.isArray(raw)) return [];
  return raw.map((o, i) => {
    if (typeof o === 'string') return { label: 'ABCD'[i] || String(i + 1), text: stripTags(o) };
    if (o && typeof o === 'object') {
      const text = o.text ?? o.title ?? o.value ?? o.content ?? o.option ?? '';
      const label = o.label ?? o.key ?? o.letter ?? o.id ?? 'ABCD'[i];
      const correct = o.isCorrect ?? o.correct ?? o.isAnswer ?? o.answer ?? false;
      return { label: String(label).slice(0, 4), text: stripTags(typeof text === 'string' ? text : JSON.stringify(text)), correct: Boolean(correct) };
    }
    return { label: 'ABCD'[i] || String(i + 1), text: String(o) };
  }).filter((o) => o.text);
}

function pick(obj, ...names) {
  for (const n of names) for (const k of Object.keys(obj || {})) if (k.toLowerCase() === n.toLowerCase()) return obj[k];
  return undefined;
}

function parsePage(html, url) {
  const id = (url.match(QID_RE) || [])[1] || null;
  const nd = nextData(html);
  const rec = { id, url, source: 'public-seo-page' };
  const title = (html.match(/<title[^>]*>([^<]*)<\/title>/i) || [])[1];
  rec.title = title ? stripTags(title) : null;
  // breadcrumbs like "NEET 2021 · Physics · Electrostatics · Electric Dipole"
  const crumb = stripTags((html.match(/<nav[\s\S]*?<\/nav>/i) || [])[0] || '');
  if (crumb) rec.breadcrumb = crumb.slice(0, 300);

  if (nd) {
    const pp = nd.props && nd.props.pageProps ? nd.props.pageProps : nd;
    const q = findQuestionObject(pp);
    if (q) {
      rec.question = stripTags(pick(q, 'question', 'stem', 'text', 'title', 'questionText', 'content') || '');
      rec.options = normOptions(pick(q, 'options', 'choices', 'answers'));
      const ans = pick(q, 'answer', 'correctAnswer', 'correctOption', 'correct', 'answerKey');
      rec.answer = typeof ans === 'string' || typeof ans === 'number' ? String(ans) : (ans && typeof ans === 'object' ? (ans.label ?? ans.key ?? JSON.stringify(ans).slice(0, 120)) : (rec.options.find((o) => o.correct) || {}).label || null);
      rec.solution = stripTags(pick(q, 'solution', 'explanation', 'solutionText', 'answerExplanation', 'hint') || '');
      for (const k of ['subject', 'chapter', 'topic', 'exam', 'year', 'questionType', 'difficulty', 'marks', 'tags']) {
        const v = pick(q, k);
        if (v != null && typeof v !== 'object') rec[k] = v;
      }
      if (q.chapter && typeof q.chapter === 'object') rec.chapter = q.chapter.title || q.chapter.name || null;
      if (q.subject && typeof q.subject === 'object') rec.subject = q.subject.title || q.subject.name || null;
      if (q.exam && typeof q.exam === 'object') rec.exam = q.exam.title || q.exam.name || null;
      rec.parsedFrom = '__NEXT_DATA__';
    } else {
      rec.parsedFrom = '__NEXT_DATA__ (no question object found)';
    }
  }
  if (!rec.question) {
    // fallback: rendered HTML
    const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1];
    rec.question = stripTags(h1 || '');
    const lis = [...html.matchAll(/<li[^>]*>([\s\S]*?)<\/li>/gi)].map((m) => stripTags(m[1])).filter(Boolean);
    const opts = [];
    for (const li of lis) {
      const m = li.match(/^([A-D])[\s.:\-)]+(.*)$/);
      if (!m) continue;
      const before = li.slice(0, li.indexOf(m[2]));
      opts.push({ label: m[1], text: m[2].trim(), correct: /correct/i.test(before) });
    }
    if (opts.length >= 2) rec.options = opts.slice(0, 8);
    const sol = (html.match(/<h2[^>]*>\s*Solution\s*<\/h2>([\s\S]*?)(<h2|<footer|$)/i) || [])[1];
    if (sol) rec.solution = stripTags(sol).slice(0, 4000);
    rec.parsedFrom = 'html-fallback';
  }
  rec.answer = rec.answer || (rec.options.find((o) => o.correct) || {}).label || null;
  return rec;
}

async function main() {
  await mkdir(OUT, { recursive: true });
  if (!seeds.length) { console.error('no seeds: pass --seed <url> (repeatable) or --seeds <file>'); process.exitCode = 1; return; }

  const seen = new Set();
  const queue = [...seeds];
  const records = [];
  const errors = [];
  let dumped = false;

  while (queue.length && records.length < MAX) {
    const url = queue.shift();
    let id = null;
    try { id = (new URL(url).match(QID_RE) || [])[1]; } catch { /* keep going */ }
    const key = id || url;
    if (seen.has(key)) continue;
    seen.add(key);

    const r = await get(url);
    if (!r.ok) { errors.push({ url, status: r.status, error: r.error || null }); continue; }
    const html = r.text;

    if (DUMP_HTML && !dumped) {
      await writeFile(DUMP_HTML, html);
      console.error('dumped html', r.finalUrl, '→', DUMP_HTML, html.length, 'bytes');
      dumped = true;
    }
    if (DUMP && !dumped) {
      const nd = nextData(html);
      await writeFile(path.join(OUT, 'sample-page.json'), JSON.stringify({ url, finalUrl: r.finalUrl, bytes: html.length, nextData: nd }, null, 1));
      console.error('dumped __NEXT_DATA__ of', url, '→', path.join(OUT, 'sample-page.json'));
      dumped = true;
    }

    const rec = parsePage(html, r.finalUrl || url);
    records.push(rec);

    // related questions on the same page → next frontier
    for (const m of html.matchAll(LINK_RE)) {
      const href = m[1];
      if (!/\/exams\/questions\//.test(href)) continue;
      const abs = new URL(href, 'https://www.getmarks.app').href;
      const nid = (abs.match(QID_RE) || [])[1];
      if (!nid || seen.has(nid)) continue;
      seen.add(nid);
      if (queue.length + records.length < MAX * 3) queue.push(abs);
    }
    if (records.length % 25 === 0) console.error(`crawled ${records.length} (queue ${queue.length})`);
    await sleep(GAP_MS);
  }

  const good = records.filter((r) => r.question && r.options && r.options.length >= 2);
  await writeFile(path.join(OUT, 'public-questions.json'), JSON.stringify({ generatedAt: new Date().toISOString(), source: 'www.getmarks.app public question pages', count: records.length, parsed: good.length, errors, records }, null, 1));
  await writeFile(path.join(OUT, 'public-questions.jsonl'), records.map((r) => JSON.stringify(r)).join('\n') + '\n');

  const bySubject = {};
  for (const r of good) { const k = r.subject || r.breadcrumb?.split('·')[1]?.trim() || 'unknown'; bySubject[k] = (bySubject[k] || 0) + 1; }
  const md = [
    `# MARKS public question crawl — ${new Date().toISOString()}`,
    '',
    `- seeds: ${seeds.length} · pages fetched: ${records.length} · parsed with ≥2 options: ${good.length} · errors: ${errors.length}`,
    `- parse source: ${JSON.stringify(records.reduce((a, r) => { a[r.parsedFrom] = (a[r.parsedFrom] || 0) + 1; return a; }, {}))}`,
    `- subjects: ${JSON.stringify(bySubject)}`,
    '',
    '| id | subject / breadcrumb | options | answer | solution chars |',
    '|---|---|---|---|---|',
    ...records.slice(0, 60).map((r) => `| \`${r.id || '—'}\` | ${(r.subject || r.breadcrumb || '—').toString().slice(0, 80).replace(/\|/g, '\\|')} | ${(r.options || []).length} | ${r.answer || '—'} | ${(r.solution || '').length} |`),
    '',
  ].join('\n');
  await writeFile(path.join(OUT, 'public-questions.md'), md);

  console.log(JSON.stringify({ pages: records.length, parsed: good.length, errors: errors.length, out: OUT, bySubject }, null, 2));
  if (errors.length) console.error('first errors:', JSON.stringify(errors.slice(0, 5)));
}

main().catch((e) => { console.error(e); process.exitCode = 1; });