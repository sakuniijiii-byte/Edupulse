#!/usr/bin/env node
// MARKS "ncert-book" static content — the public, token-free NCERT→PYQ mapping.
//
// /ncert-book/<class>/<subject>/<chapter> is a pre-rendered page whose loader
// payload (window.__reactRouterContext.streamController.enqueue("…")) names two
// static files:
//
//   bodyUrl = /ncert-book/content/<subject>/<slug>.<hash>.htm    rendered textbook page
//   dataUrl = /ncert-book/content/<subject>/<slug>.<hash>.json   {DATA, FIGS, PAR, SEN, SMP}
//
// Both are anonymous GETs on www.getmarks.app. The JSON is the gold mine:
//
//   DATA  one entry per PYQ asked from this chapter:
//         {id, y (year), p (paper), c (chapter), own, t (stem html),
//          o:[[option, correctBool]…], s (worked solution html),
//          r:[{s: source sentence/option label, a:'a'|'s', m: EXACT|PARAPHRASE|
//              TABLE_OR_FIGURE|COMBINED, t: sentence text, l:[lineIds], h, n:[numbers]}],
//          oos (out of syllabus), k}
//   PAR   paragraphs  = arrays of line ids
//   SEN   sentences   = [paraIdx, [[lineId, start, end]…], "sentence text"]
//   FIGS  figures/tables with line ids + cells that name question ids
//   SMP   sample words
//
// Line ids look like "11-01-p7-L05" (class 11, book 01, page 7, line 5), so a
// question can be tied to the exact NCERT line it was asked from — the data the
// site shades its sentences with.
//
//   node scripts/getmarks-ncert-content.mjs \
//        --sitemap docs/getmarks-public/probe/r4/sitemaps/www-getmarks-app-ncert-book-sitemap-xml.txt \
//        --out docs/getmarks-public/ncert-book --banks data --min 5 --gap 150
//
// Writes <out>/content/<class>-<subject>-<slug>.json (raw, as served),
// <out>/questions.json (normalized: stem, options, answer, solution, refs),
// <out>/sentence-map.json (line id → sentence → question ids),
// <out>/summary.md, and optionally EduPulse banks data/<subject>-<chapter>-ncertbook.json.

import { mkdir, writeFile, readFile } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const SITEMAP = opt('sitemap', 'docs/getmarks-public/probe/r4/sitemaps/www-getmarks-app-ncert-book-sitemap-xml.txt');
const OUT = opt('out', 'docs/getmarks-public/ncert-book');
const BANKS = opt('banks', null);          // e.g. data → also write practice banks
const MIN = Number(opt('min', '5'));        // min questions per chapter for a bank
const MAX_CHAPTERS = Number(opt('max-chapters', '90'));
const GAP_MS = Number(opt('gap', '150'));
const FROM_DIR = opt('from-dir', null);     // rebuild from raw <out>/content/*.json without network
const RAW = args.includes('--raw');          // also keep the raw per-chapter JSONs
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';
const ORIGIN = 'https://www.getmarks.app';

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function get(url) {
  for (let a = 0; a < 3; a++) {
    try {
      const res = await fetch(url, { headers: { 'user-agent': UA, accept: '*/*' }, redirect: 'follow' });
      const text = await res.text();
      return { ok: res.ok, status: res.status, ct: res.headers.get('content-type') || '', text };
    } catch (e) { if (a === 2) return { ok: false, status: 0, ct: '', text: '', error: String(e.message || e) }; await sleep(400 * (a + 1)); }
  }
}

const decode = (s) => String(s || '')
  .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&hellip;/g, '…').replace(/&ndash;/g, '–').replace(/&mdash;/g, '—')
  .replace(/&nbsp;/g, ' ');
// keep table rows readable, drop every other tag
const textOf = (html) => decode(String(html || '')
  .replace(/<\/t[dh]>/gi, ' | ')
  .replace(/<\/tr>/gi, ' ')
  .replace(/<br\s*\/?>/gi, ' ')
  .replace(/<[^>]*>/g, ' '))
  .replace(/\s*\|\s*(\|\s*)+/g, ' | ')
  .replace(/\s+/g, ' ').trim();

const slug = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60);

async function main() {
  await mkdir(path.join(OUT, 'content'), { recursive: true });
  const urls = (await readFile(SITEMAP, 'utf8')).split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
  // chapter pages only: /ncert-book/<class>/<subject>/<chapter>
  const chapters = [];
  const failures = [];
  const chapterUrls = urls.filter((u) => u.replace(/^https?:\/\/[^/]+/, '').split('/').filter(Boolean).length === 4);
  console.error(`sitemap ${urls.length} urls · chapter pages ${chapterUrls.length}`);

  // offline rebuild: raw <class>-<subject>-<slug>.json files stand in for the page fetch
  if (FROM_DIR) {
    const { readdir } = await import('node:fs/promises');
    const files = (await readdir(FROM_DIR)).filter((f) => f.endsWith('.json')).sort();
    for (const f of files) {
      const m = f.match(/^class-(\d+)-(biology|chemistry-neet|chemistry-jee)-(.+)\.json$/);
      if (m) { m[1] = 'class-' + m[1]; }
      if (!m) continue;
      const raw = JSON.parse(await readFile(path.join(FROM_DIR, f), 'utf8'));
      const slugName = m[3];
      const DATA = Array.isArray(raw.DATA) ? raw.DATA : [];
      const lineMap = new Map();
      for (const q of DATA) for (const r of (q.r || [])) for (const l of (r.l || [])) {
        if (!lineMap.has(l)) lineMap.set(l, { text: r.t || null, questions: [], matches: new Set(), kinds: new Set() });
        const e = lineMap.get(l);
        if (!e.questions.includes(q.id)) e.questions.push(q.id);
        if (r.m) e.matches.add(r.m);
        if (r.s) e.kinds.add(r.s);
      }
      chapters.push({
        slug: slugName, class: Number(m[1].replace('class-', '')), subject: m[2], title: slugName,
        exam: /chemistry-jee/.test(m[2]) ? 'JEE Main' : 'NEET',
        dataUrl: `/ncert-book/content/${m[2]}/${slugName}.json`, bodyUrl: null, pageQuestions: DATA.length,
        questions: DATA.map((q) => {
          const opts = Array.isArray(q.o) ? q.o : [];
          const answerIdx = opts.findIndex((o) => o && o[1] === true) + 1;
          return {
            id: q.id, year: q.y ?? null, exam: q.p ?? null, chapter: q.c ?? null,
            stem: textOf(q.t), options: opts.map((o) => textOf(o && o[0])), answer: answerIdx > 0 ? answerIdx : null,
            solution: textOf(q.s), outOfSyllabus: !!q.oos, topicHint: q.k || null,
            refs: (q.r || []).map((r) => ({ lineIds: r.l || [], sentence: r.t || null, match: r.m || null, kind: r.s || null, asked: r.a || null, numbers: r.n || [] })),
          };
        }),
        refs: [],
        lines: Object.fromEntries([...lineMap].map(([k, v]) => [k, { text: v.text, questions: v.questions, matches: [...v.matches], kinds: [...v.kinds] }])),
        figures: Array.isArray(raw.FIGS) ? raw.FIGS.length : 0,
        paragraphs: Array.isArray(raw.PAR) ? raw.PAR.length : 0,
        sentences: Array.isArray(raw.SEN) ? raw.SEN.length : 0,
      });
    }
    await finish();
    return;
  }

  const rawByFile = new Map();
  if (FROM_DIR) {
    for (const f of (await import('node:fs/promises')).readdir(FROM_DIR)) if (f.endsWith('.json')) rawByFile.set(f, path.join(FROM_DIR, f));
    console.error(`from-dir: ${rawByFile.size} raw chapter JSONs in ${FROM_DIR}`);
  }
  for (const url of (FROM_DIR ? [] : chapterUrls).slice(0, MAX_CHAPTERS)) {
    const page = await get(url);
    const parts = url.replace(/^https?:\/\/[^/]+\//, '').split('/'); // ncert-book class subject slug
    const [, cls, subject, slugName] = parts;
    if (!page.ok) { failures.push({ url, status: page.status }); continue; }
    // the flight payload is a flat array of strings: \"key\",\"value\",\"key\",\"value\"…
    const pick = (k) => { const mm = page.text.match(new RegExp(k + '\\\\*",\\\\*"([^"\\\\]+)\\\\*"')); return mm ? mm[1] : null; };
    const dataUrlRaw = pick('dataUrl');
    const body = pick('bodyUrl');
    const h1 = (page.text.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1];
    const title = h1 ? textOf(h1) : (pick('title') || slugName);
    const qm = page.text.match(/questions\\\\*",(\d+)/);
    const qCount = qm ? Number(qm[1]) : 0;
    if (!dataUrlRaw) { failures.push({ url, status: page.status, reason: 'no dataUrl in loader payload' }); continue; }
    const dataUrl = dataUrlRaw.replace(/\\\//g, '/');
    const j = await get(ORIGIN + dataUrl);
    if (!j.ok) { failures.push({ url, dataUrl, status: j.status }); continue; }
    let raw = null;
    try { raw = JSON.parse(j.text); } catch (e) { failures.push({ url, dataUrl, reason: 'not json' }); continue; }
    const file = path.join(OUT, 'content', `${cls}-${subject}-${slugName}.json`);
    if (RAW) { await mkdir(path.join(OUT, 'content'), { recursive: true }); await writeFile(file, j.text); }
    const DATA = Array.isArray(raw.DATA) ? raw.DATA : [];
    const refs = [];
    const lineMap = new Map();
    for (const q of DATA) {
      for (const r of (q.r || [])) {
        const lines = Array.isArray(r.l) ? r.l : [];
        const ref = { lineIds: lines, sentence: r.t || null, match: r.m || null, kind: r.s || null, asked: r.a || null, figures: r.l && r.l.some((l) => /-C\d+$/.test(l)) };
        refs.push({ id: q.id, ...ref });
        for (const l of lines) {
          if (!lineMap.has(l)) lineMap.set(l, { text: r.t || null, questions: [], matches: new Set(), kinds: new Set() });
          const e = lineMap.get(l);
          if (!e.questions.includes(q.id)) e.questions.push(q.id);
          if (r.m) e.matches.add(r.m);
          if (r.s) e.kinds.add(r.s);
        }
      }
    }
    const questions = DATA.map((q) => {
      const opts = Array.isArray(q.o) ? q.o : [];
      const answerIdx = opts.findIndex((o) => o && o[1] === true) + 1;
      return {
        id: q.id, year: q.y ?? null, exam: q.p ?? null, chapter: q.c ?? null,
        stem: textOf(q.t), options: opts.map((o) => textOf(o && o[0])), answer: answerIdx > 0 ? answerIdx : null,
        solution: textOf(q.s), outOfSyllabus: !!q.oos, topicHint: q.k || null,
        refs: (q.r || []).map((r) => ({ lineIds: r.l || [], sentence: r.t || null, match: r.m || null, kind: r.s || null, asked: r.a || null, numbers: r.n || [] })),
      };
    });
    chapters.push({
      slug: slugName, class: Number(cls.replace('class-', '')), subject, title: title || slugName,
      exam: /chemistry-jee/.test(subject) ? 'JEE Main' : 'NEET',
      dataUrl, bodyUrl: body, pageQuestions: qCount, questions, refs,
      lines: Object.fromEntries([...lineMap].map(([k, v]) => [k, { text: v.text, questions: v.questions, matches: [...v.matches], kinds: [...v.kinds] }])),
      figures: Array.isArray(raw.FIGS) ? raw.FIGS.length : 0,
      paragraphs: Array.isArray(raw.PAR) ? raw.PAR.length : 0,
      sentences: Array.isArray(raw.SEN) ? raw.SEN.length : 0,
    });
    console.error(`${cls} ${subject} ${slugName}: ${questions.length} questions (page said ${qCount}) · ${lineMap.size} lines · ${j.text.length}b`);
    await sleep(GAP_MS);
  }

  await finish();

  async function finish() {
  const questions = chapters.flatMap((c) => c.questions.map((q) => ({ ...q, slug: c.slug, subject: c.subject, cls: c.class, source: 'getmarks-ncertbook', dataUrl: c.dataUrl })));
  const uniq = new Map();
  for (const q of questions) if (!uniq.has(q.id)) uniq.set(q.id, q);

  await writeFile(path.join(OUT, 'questions.json'), JSON.stringify({
    generatedAt: new Date().toISOString(),
    source: 'www.getmarks.app/ncert-book/content/<subject>/<slug>.<hash>.json (anonymous static files)',
    note: 'id is the site id (e.g. MOGRENEET2026105); refs[].lineIds are NCERT line ids like 11-01-p7-L05',
    chapters: chapters.map((c) => ({
      slug: c.slug, class: c.class, subject: c.subject, title: c.title, exam: c.exam, dataUrl: c.dataUrl, bodyUrl: c.bodyUrl,
      pageQuestions: c.pageQuestions, questions: c.questions.length, lines: Object.keys(c.lines).length, figures: c.figures, paragraphs: c.paragraphs, sentences: c.sentences,
    })),
    questions: [...uniq.values()],
  }));

  const lineOut = {};
  for (const c of chapters) for (const [lineId, v] of Object.entries(c.lines)) (lineOut[lineId] ||= { chapter: c.slug, subject: c.subject, ...v });
  await writeFile(path.join(OUT, 'sentence-map.json'), JSON.stringify({ generatedAt: new Date().toISOString(), note: 'NCERT line id → sentence text + the PYQs asked from it', lines: lineOut }));

  // ---- EduPulse banks -----------------------------------------------------
  const bankSummary = [];
  if (BANKS) {
    await mkdir(BANKS, { recursive: true });
    const groups = new Map();
    for (const q of [...uniq.values()]) {
      const subject = /chemistry/i.test(q.subject) ? 'chemistry' : 'biology';
      const chapter = (q.chapter || '').trim();
      if (!chapter) continue;
      const key = `${subject}|${slug(chapter)}`;
      if (!groups.has(key)) groups.set(key, { subject, chapter, items: [] });
      groups.get(key).items.push(q);
    }
    const list = [...groups.values()].filter((g) => g.items.length >= MIN).sort((a, b) => b.items.length - a.items.length || a.chapter.localeCompare(b.chapter)).slice(0, MAX_CHAPTERS);
    for (const g of list) {
      const questions = g.items.map((q, i) => {
        const refLines = [...new Set(q.refs.flatMap((r) => r.lineIds || []))];
        const refSentence = (q.refs.find((r) => r.sentence) || {}).sentence || '';
        return {
          id: `nc-${slug(g.chapter)}-${i + 1}`,
          no: i + 1,
          q: q.stem,
          o: q.options,
          a: q.answer,
          s: q.solution,
          c: g.chapter,
          topic: refSentence ? refSentence.replace(/\s+/g, ' ').slice(0, 120) : 'NCERT Concepts',
          section: 'pyq',
          source: 'getmarks-ncertbook',
          exam: q.exam,
          year: q.year,
          url: `https://www.getmarks.app/ncert-book/${q.cls ? `class-${q.cls}/` : ''}${q.subject}/${q.slug}`,
          ref: refLines.join(' '),
        };
      }).filter((q) => q.q && q.o && q.o.length >= 2 && q.a);
      const file = path.join(BANKS, `${g.subject}-${slug(g.chapter)}-ncertbook.json`);
      await writeFile(file, JSON.stringify({
        sourceId: 'getmarks-ncertbook',
        sourceLabel: 'MARKS NCERT-line PYQs',
        exercise: 'pyq',
        exerciseLabel: 'NCERT-line Previous Year Questions',
        chapter: g.chapter,
        subject: g.subject,
        importSource: 'www.getmarks.app/ncert-book static content JSON (anonymous) — docs/getmarks-public/ncert-book/questions.json',
        questions,
      }));
      bankSummary.push({ file: path.relative(process.cwd(), file), chapter: g.chapter, subject: g.subject, questions: questions.length });
    }
  }

  // ---- summary ------------------------------------------------------------
  const rows = chapters.map((c) => `| ${c.class} | ${c.subject} | ${c.slug} | ${c.questions.length} | ${c.pageQuestions} | ${Object.keys(c.lines).length} | ${c.figures} | \`${c.dataUrl.replace('/ncert-book/content/', '')}\` |`);
  const md = [
    `# MARKS ncert-book static content — ${new Date().toISOString()}`,
    '',
    `- sitemap: \`${SITEMAP}\` · chapter pages fetched: ${chapters.length} · failures: ${failures.length}`,
    `- questions: **${uniq.size}** unique of ${questions.length} (chapter occurrences) · lines mapped: ${Object.keys(lineOut).length}`,
    `- exams: ${JSON.stringify([...new Set(questions.map((q) => (q.exam || '').replace(/\s*\(.*$/, '')))])}`,
    `- per class/subject: ${JSON.stringify(Object.entries(questions.reduce((a, q) => { const k = `${q.cls}/${q.subject}`; a[k] = (a[k] || 0) + 1; return a; }, {})).sort((a, b) => b[1] - a[1]).slice(0, 12))}`,
    `- banks written: ${bankSummary.length}${BANKS ? ` → \`${BANKS}\`` : ''}`,
    '',
    '## Chapters',
    '',
    '| class | subject | chapter | questions | page count | lines | figures | dataUrl |',
    '|---|---|---|---|---|---|---|---|',
    ...rows,
    '',
    '## Sample question (The Living World)',
    '',
    '```json',
    JSON.stringify((chapters[0] && chapters[0].questions[0]) || null, null, 1).slice(0, 1600),
    '```',
    '',
  ].join('\n');
  await writeFile(path.join(OUT, 'summary.md'), md);

  if (BANKS) {
    const lines = [`# ncert-book → EduPulse banks — ${new Date().toISOString()}`, '', '| file | subject | chapter | questions |', '|---|---|---|---|',
      ...bankSummary.map((b) => `| \`${b.file}\` | ${b.subject} | ${b.chapter} | ${b.questions} |`), '',
      `Total: **${bankSummary.length} banks · ${bankSummary.reduce((a, b) => a + b.questions, 0)} questions**.`, ''].join('\n');
    await writeFile(path.join(OUT, 'banks-summary.md'), lines);
  }

  console.log(JSON.stringify({
    chapters: chapters.length, failures, questions: uniq.size, lines: Object.keys(lineOut).length,
    banks: bankSummary.length, bankQuestions: bankSummary.reduce((a, b) => a + b.questions, 0),
    bySubject: questions.reduce((a, q) => { const k = `${q.cls}/${q.subject}`; a[k] = (a[k] || 0) + 1; return a; }, {}),
  }, null, 2));
  }
}

main().catch((e) => { console.error(e); process.exitCode = 1; });