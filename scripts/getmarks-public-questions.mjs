#!/usr/bin/env node
// Crawl the PUBLIC, server-rendered MARKS question pages on www.getmarks.app
// (no login, no token) and turn them into question records.
//
// Why: every /api/* endpoint on production.getmarks.app needs a bearer token,
// but the site publishes one SEO page per question at
//   https://www.getmarks.app/exams/questions/<slug>-<24hexId>
// which renders the stem, the four options, the correct option and the worked
// solution, and links to sibling questions ("previous"/"next" + related).
// Those pages are anonymous and indexable, so a breadth-first crawl from a few
// seeds yields a real question bank without touching the authenticated API.
//
// Page anatomy (pinned from docs/getmarks-public/sample-question.html):
//   <h1 class="public-question-html …">stem</h1>
//   <ul data-options><li data-option data-correct="true|false">
//       <span data-option-badge>A</span><div class="public-question-html">…</div></li>…</ul>
//   <section id="solution"><h2>Solution</h2>…</section>
//   <p data-conclusion>Hence, the correct answer is option: 'D'.</p>
//   <p data-view="chapter">Q22 / 85 · NEET 2021 · Physics · Electrostatics · Electric Dipole</p>
//   <script type="application/ld+json">QAPage/Question/acceptedAnswer …</script>
//   <nav data-question-nav data-other-previous="/exams/questions/…" data-other-next="…">
//
//   node scripts/getmarks-public-questions.mjs --seeds seeds.txt --max 400 --out docs/getmarks-public
//   node scripts/getmarks-public-questions.mjs --seed <url> --max 1 --dump-html /tmp/page.html
//
// Output: <out>/public-questions.json + .jsonl + .md. Politeness: one request at
// a time, 250 ms gap, 4 MB body cap, retries with backoff, GET only.

import { mkdir, writeFile, readFile } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const flag = (n) => args.includes('--' + n);
const opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const OUT = opt('out', 'docs/getmarks-public');
const MAX = Number(opt('max', '200'));
const GAP_MS = Number(opt('gap', '250'));
const DUMP_HTML = opt('dump-html', null);
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';
const ORIGIN = 'https://www.getmarks.app';

const seeds = [];
for (let i = 0; i < args.length; i++) if (args[i] === '--seed' && args[i + 1]) seeds.push(args[i + 1]);
const seedsFile = opt('seeds', null);
if (seedsFile) for (const l of (await readFile(seedsFile, 'utf8')).split(/\r?\n/)) { const t = l.trim(); if (t && !t.startsWith('#')) seeds.push(t); }

// chapter listing pages (e.g. /exams/neet-chapter-wise-pyq/chemistry/<chapter>)
// are crawled separately: they hold dozens of question links each
const LISTING_RE = /\/exams\/[a-z0-9-]*chapter[a-z0-9-]*\//i;
const MAX_LISTINGS = Number(opt('listings', '40'));
const CONCURRENCY = Math.max(1, Number(opt('concurrency', '1')));
const URLS_FILE = opt('urls-file', null);       // sitemap-style URL list: crawl in file order
const RESUME = opt('resume', null);             // previous crawl json: skip ids already parsed
const KNOWN = RESUME ? new Set() : null;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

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

// ---- text helpers ----------------------------------------------------------
const decode = (s) => String(s || '')
  .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&hellip;/g, '…').replace(/&ndash;/g, '–').replace(/&mdash;/g, '—');
const textOf = (html) => decode(String(html || '').replace(/<br\s*\/?>/gi, ' ').replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();

const QID_RE = /\/exams\/questions\/[a-z0-9-]*?([0-9a-f]{24})(?:[/?#]|$)/i;
const LINK_RE = /href="(\/exams\/questions\/[^"]+)"/g;
// chapter listing pages render only the first 50 questions as <a href>, but the
// flight payload carries every question of the chapter as "<slug>-<24hexId>"
const SLUG_ID_RE = /\\?"([a-z0-9][a-z0-9-]{7,}?)-([0-9a-f]{24})\\?"/g;

function ldJson(html) {
  const out = [];
  for (const m of html.matchAll(/<script[^>]*application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi)) {
    try { out.push(JSON.parse(m[1])); } catch { /* ignore malformed block */ }
  }
  return out;
}

function parsePage(html, url) {
  const id = (url.match(QID_RE) || [])[1] || null;
  const rec = { id, url, source: 'www.getmarks.app public question page', parsedFrom: 'semantic-html' };

  // stem
  const h1 = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  rec.question = textOf(h1 ? h1[1] : '');

  // options: <li data-option data-correct="…"> <span data-option-badge>A</span> … </li>
  const options = [];
  for (const m of html.matchAll(/<li[^>]*data-option[^>]*>([\s\S]*?)<\/li>/gi)) {
    const openTag = m[0].slice(0, m[0].indexOf('>') + 1);
    const correct = /data-correct="(?:true|1)"/i.test(openTag);
    const badge = (m[1].match(/data-option-badge[^>]*>\s*([^<]*?)\s*</i) || [])[1] || String.fromCharCode(65 + options.length);
    const body = m[1].replace(/<span[^>]*data-option-badge[\s\S]*?<\/span>/i, '');
    // some pages render the "Correct answer" badge as plain text inside the option
    const text = textOf(body).replace(/correct answer/gi, '').replace(/\s{2,}/g, ' ').trim();
    if (text) options.push({ label: badge.trim().slice(0, 3), text, correct });
  }
  rec.options = options;

  // figure images (question diagrams live on cdn-question-pool.getmarks.app)
  const imgs = [];
  for (const m of html.matchAll(/<img[^>]+src="([^"]+)"/gi)) {
    let abs = m[1];
    try { abs = new URL(abs, 'https://www.getmarks.app').href; } catch { continue; }
    if (/cdn-question-pool\.getmarks\.app/i.test(abs)) imgs.push(abs);
  }
  rec.images = [...new Set(imgs)].slice(0, 4);

  // solution + conclusion
  const sol = html.match(/<section[^>]*id="solution"[\s\S]*?<h2[^>]*>\s*Solution\s*<\/h2>([\s\S]*?)<\/section>/i);
  rec.solution = sol ? textOf(sol[1]) : '';
  const con = html.match(/<p[^>]*data-conclusion[^>]*>([\s\S]*?)<\/p>/i);
  rec.conclusion = con ? textOf(con[1]) : '';

  // header: data-view="chapter" → "Q22 / 85 · NEET 2021 · Physics · Electrostatics · Electric Dipole"
  const chapterView = html.match(/<p[^>]*data-view="chapter"[^>]*>([\s\S]*?)<\/p>/i);
  const paperView = html.match(/<p[^>]*data-view="paper"[^>]*>([\s\S]*?)<\/p>/i);
  const hdr = textOf(chapterView ? chapterView[1] : (paperView ? paperView[1] : ''));
  rec.header = hdr || null;
  if (hdr) {
    const parts = hdr.split('·').map((p) => p.trim()).filter(Boolean);
    const qPart = parts.find((p) => /^Q\d+\s*\/\s*\d+/.test(p));
    if (qPart) { const m = qPart.match(/^Q(\d+)\s*\/\s*(\d+)/); rec.paperQNo = Number(m[1]); rec.paperQTotal = Number(m[2]); }
    const rest = parts.filter((p) => p !== qPart);
    rec.exam = rest[0] || null;
    rec.subject = rest[1] || null;
    rec.chapter = rest[2] || null;
    rec.topic = rest[3] || null;
    const ym = (rec.exam || '').match(/(20\d\d)/);
    rec.year = ym ? Number(ym[1]) : null;
    rec.examName = (rec.exam || '').replace(/\s*\(?20\d\d\)?.*$/, '').trim() || null;
  }

  // ld+json cross-check: QAPage → acceptedAnswer, about (chapter)
  const lds = ldJson(html);
  for (const b of lds) {
    const q = b && b.mainEntity && b.mainEntity['@type'] === 'Question' ? b.mainEntity : (b && b['@type'] === 'Question' ? b : null);
    if (!q) continue;
    rec.ldQuestion = q.name || null;
    rec.ldAbout = q.about && q.about.name ? q.about.name : null;
    const ans = q.acceptedAnswer && q.acceptedAnswer.text;
    if (ans) {
      rec.ldAnswerText = String(ans);
      const m = String(ans).match(/Correct answer:\s*\(?([A-D])\)?/i);
      if (m) rec.answer = m[1];
      const solPart = String(ans).replace(/^Correct answer:\s*\(?[A-D]\)?[^.]*\.\s*/i, '');
      if (!rec.solution && solPart.length > 20) rec.solution = textOf(solPart);
    }
    if (!rec.chapter && rec.ldAbout) rec.chapter = rec.ldAbout;
  }
  for (const b of lds) {
    if (b && b['@type'] === 'BreadcrumbList' && Array.isArray(b.itemListElement)) {
      const names = b.itemListElement.map((i) => i.name).filter(Boolean);
      if (names.length) (rec.breadcrumbs ||= []).push(names.join(' › '));
    }
  }

  // answer letter: correct option → conclusion → ld+json
  const correctOpt = rec.options.find((o) => o.correct);
  if (!rec.answer) {
    if (correctOpt) rec.answer = correctOpt.label;
    else {
      const m = (rec.conclusion || '').match(/option:\s*['"]?([A-D])/i);
      if (m) rec.answer = m[1];
    }
  }
  rec.answerIndex = rec.answer ? 'ABCD'.indexOf(String(rec.answer).toUpperCase()) + 1 : null;
  if (rec.answerIndex === 0) rec.answerIndex = null;
  rec.ok = Boolean(rec.question && rec.options.length >= 2 && rec.answer);
  return rec;
}

async function main() {
  await mkdir(OUT, { recursive: true });
  if (!seeds.length) { console.error('no seeds: pass --seed <url> (repeatable) or --seeds <file>'); process.exitCode = 1; return; }

  const addUrl = (href) => {
    if (!href) return;
    const abs = new URL(href, ORIGIN).href;
    const nid = (abs.match(QID_RE) || [])[1];
    if (!nid || seen.has(nid)) return;
    seen.add(nid);
    queue.push(abs);
  };
  const seen = new Set();          // ids already queued (or resumed)
  const done = new Set();          // ids already parsed
  const inflight = new Set();
  const queue = [];
  const listingQueue = [];
  const listingsSeen = new Set();
  const records = [];
  const errors = [];
  let dumped = false;
  let listingsDone = 0;

  if (RESUME) {
    try {
      const prev = JSON.parse(await readFile(RESUME, 'utf8'));
      for (const r of prev.records || []) { records.push(r); if (r.id) { seen.add(r.id); done.add(r.id); KNOWN.add(r.id); } }
      console.error(`resume: ${records.length} records already parsed from ${RESUME}`);
    } catch (e) { console.error('resume failed, starting fresh:', e.message); }
  }
  if (URLS_FILE) {
    const list = (await readFile(URLS_FILE, 'utf8')).split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
    for (const u of list) {
      const abs = new URL(u, 'https://www.getmarks.app').href;
      const nid = (abs.match(QID_RE) || [])[1];
      if (!nid || seen.has(nid)) continue;
      seen.add(nid);
      queue.push(abs);
    }
    console.error(`urls-file: ${queue.length} queued from ${URLS_FILE}`);
  }
  for (const s of seeds) (LISTING_RE.test(s) ? listingQueue : queue).push(s);

  const pushFrontier = (html) => {
    for (const m of html.matchAll(SLUG_ID_RE)) addUrl(`/exams/questions/${m[1]}-${m[2]}`);
    for (const m of html.matchAll(LINK_RE)) addUrl(m[1]);
    const prev = html.match(/data-other-previous="([^"]+)"/i);
    const next = html.match(/data-other-next="([^"]+)"/i);
    if (prev) addUrl(prev[1]);
    if (next) addUrl(next[1]);
    // chapter listing pages discovered along the way (bounded)
    if (listingsDone < MAX_LISTINGS) {
      for (const m of html.matchAll(/href="(\/exams\/[a-z0-9-]*chapter[a-z0-9-]*\/[^"]*)"/gi)) {
        const abs = new URL(m[1], ORIGIN).href.replace(/\/$/, '');
        if (listingsSeen.has(abs)) continue;
        listingsSeen.add(abs);
        listingQueue.push(abs);
      }
    }
  };

  // crawl a listing page: harvest its question links (no record emitted)
  const crawlListing = async (url) => {
    const r = await get(url);
    if (!r.ok) { errors.push({ url, status: r.status, error: r.error || null, kind: 'listing' }); return 0; }
    let n = 0;
    const before = queue.length;
    for (const m of r.text.matchAll(LINK_RE)) addUrl(m[1]);
    for (const m of r.text.matchAll(SLUG_ID_RE)) addUrl(`/exams/questions/${m[1]}-${m[2]}`);
    n = queue.length - before;
    listingsDone++;
    console.error(`listing ${listingsDone}: ${url} → ${n} new question links (queue ${queue.length})`);
    await sleep(GAP_MS);
    return n;
  };

  // listings first (they seed the question frontier), bounded
  while (listingQueue.length && listingsDone < MAX_LISTINGS && records.length < MAX) {
    await crawlListing(listingQueue.shift());
  }

  // worker pool over the question queue (--concurrency N, default 1)
  const takeJob = () => {
    while (queue.length) {
      const url = queue.shift();
      const id = (url.match(QID_RE) || [])[1] || url;
      if (done.has(id) || inflight.has(id)) continue;
      inflight.add(id);
      return { url, id };
    }
    return null;
  };

  const worker = async () => {
    for (;;) {
      if (records.length >= MAX) return;
      const job = takeJob();
      if (!job) return;
      const r = await get(job.url);
      inflight.delete(job.id);
      if (!r.ok) { errors.push({ url: job.url, status: r.status, error: r.error || null }); }
      else {
        const html = r.text;
        if (DUMP_HTML && !dumped) { await writeFile(DUMP_HTML, html); dumped = true; console.error('dumped html →', DUMP_HTML, html.length, 'bytes'); }
        const rec = parsePage(html, r.finalUrl || job.url);
        records.push(rec);
        done.add(rec.id || job.id);
        pushFrontier(html);
      }
      if (records.length % 100 === 0) console.error(`crawled ${records.length} · queue ${queue.length} · errors ${errors.length}`);
      await sleep(GAP_MS);
    }
  };
  await Promise.all(Array.from({ length: CONCURRENCY }, () => worker()));

  const uniq = new Map();
  for (const r of records) { const k = r.id || r.url; if (!uniq.has(k)) uniq.set(k, r); }
  records.length = 0; records.push(...uniq.values());

  const good = records.filter((r) => r.ok);
  // slim records: keep what the bank builder and the search tool read, drop the
  // verbose parse leftovers (ld+json echo, breadcrumbs, headers) — 7k pages of
  // those would be tens of MB of git for nothing
  const slim = records.map((r) => ({
    id: r.id, url: r.url, question: r.question, options: r.options, solution: r.solution,
    exam: r.exam, examName: r.examName, subject: r.subject, chapter: r.chapter, topic: r.topic,
    year: r.year, answer: r.answer, answerIndex: r.answerIndex, ok: r.ok, images: r.images,
  }));
  await writeFile(path.join(OUT, 'public-questions.json'), JSON.stringify({
    generatedAt: new Date().toISOString(),
    source: 'www.getmarks.app public question pages (anonymous, server-rendered)',
    count: slim.length, parsed: good.length, errors, records: slim,
  }));
  if (args.includes('--jsonl')) await writeFile(path.join(OUT, 'public-questions.jsonl'), slim.map((r) => JSON.stringify(r)).join('\n') + '\n');

  const by = (key) => records.reduce((a, r) => { const k = r[key] || 'unknown'; a[k] = (a[k] || 0) + 1; return a; }, {});
  const md = [
    `# MARKS public question crawl — ${new Date().toISOString()}`,
    '',
    `- seeds: ${seeds.length} · pages fetched: ${records.length} · fully parsed (stem + ≥2 options + answer): **${good.length}** · errors: ${errors.length}`,
    `- parse source: ${JSON.stringify(slim.reduce((a, r) => { const k = r.parsedFrom || 'semantic-html'; a[k] = (a[k] || 0) + 1; return a; }, {}))}`,
    `- figure images: ${records.filter((r) => (r.images || []).length).length} questions carry cdn-question-pool images`,
    `- exams: ${JSON.stringify(by('exam'))}`,
    `- subjects: ${JSON.stringify(by('subject'))}`,
    `- chapters: ${JSON.stringify(Object.entries(by('chapter')).sort((a, b) => b[1] - a[1]).slice(0, 20))}`,
    '',
    '| id | exam | subject | chapter | options | answer | solution chars |',
    '|---|---|---|---|---|---|---|',
    ...records.slice(0, 80).map((r) => `| \`${r.id || '—'}\` | ${(r.exam || '—').toString().slice(0, 24)} | ${(r.subject || '—').toString().slice(0, 18)} | ${(r.chapter || '—').toString().slice(0, 28).replace(/\|/g, '\\|')} | ${(r.options || []).length} | ${r.answer || '—'} | ${(r.solution || '').length} |`),
    '',
  ].join('\n');
  await writeFile(path.join(OUT, 'public-questions.md'), md);

  console.log(JSON.stringify({ pages: records.length, parsed: good.length, errors: errors.length, out: OUT, max: MAX, seeds: seeds.length, listingsDone, queueLeft: queue.length, listingsLeft: listingQueue.length, resumed: RESUME || null, urlsFile: URLS_FILE || null, exams: by('exam'), subjects: by('subject') }, null, 2));
  if (errors.length) console.error('first errors:', JSON.stringify(errors.slice(0, 5)));
}

main().catch((e) => { console.error(e); process.exitCode = 1; });