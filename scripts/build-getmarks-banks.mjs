#!/usr/bin/env node
// Convert the public-page crawl (docs/getmarks-public/public-questions.json)
// into EduPulse practice banks: data/<subject>-<chapter>-getmarks.json
//
// Same schema as the Pikachu importer output (see scripts/import-pikachu-export.py
// and data/*-pikachu.json): {sourceId, sourceLabel, exercise, exerciseLabel,
// chapter, subject, importSource, questions:[{id,no,q,o[],a,s,c,topic,…}]}
// with `a` as a 1-based option index, exactly like the site's own banks.
//
//   node scripts/build-getmarks-banks.mjs                       # uses defaults
//   node scripts/build-getmarks-banks.mjs --src docs/getmarks-public/public-questions.json \
//        --out data --min 5 --max-chapters 40 --max-questions 600
//
// Then: node scripts/generate-practice-bank-index.mjs --write

import { readFile, writeFile, mkdir, readdir, unlink } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const SRC = opt('src', 'docs/getmarks-public/public-questions.json');
const OUT = opt('out', 'data');
const MIN = Number(opt('min', '5'));
const MAX_CHAPTERS = Number(opt('max-chapters', '40'));
const MAX_QUESTIONS = Number(opt('max-questions', '600'));      // NEET bank budget
const MAX_QUESTIONS_JEE = Number(opt('max-questions-jee', String(MAX_QUESTIONS))); // JEE Main bank budget
const DRY = args.includes('--dry-run');
const PRUNE = args.includes('--prune'); // delete existing *-getmarks.json banks that this run does not rewrite

const SUBJECT_MAP = { physics: 'physics', chemistry: 'chemistry', biology: 'biology', botany: 'biology', zoology: 'biology' };
const slug = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60);

const src = JSON.parse(await readFile(SRC, 'utf8'));
const records = (src.records || []).filter((r) => r.ok && r.question && Array.isArray(r.options) && r.options.length >= 2);

// group by subject + chapter
const groups = new Map();
for (const r of records) {
  const subjectRaw = String(r.subject || '').toLowerCase();
  const subject = SUBJECT_MAP[subjectRaw];
  if (!subject) continue; // only Physics / Chemistry / Biology map to the site's banks
  const chapter = (r.chapter || '').trim();
  if (!chapter) continue;
  // exam family decides the bank: NEET banks keep the historical `-getmarks` name,
  // JEE Main questions go to a separate `-getmarks-jee` source so the two never mix
  const family = /^JEE/i.test(String(r.exam || '')) ? 'jee' : 'neet';
  const key = `${subject}|${slug(chapter)}|${chapter}|${family}`;
  if (!groups.has(key)) groups.set(key, { subject, chapter, family, items: [] });
  groups.get(key).items.push(r);
}

// rank chapters by size, then by subject/chapter name for stability.
// the cap applies per exam family, so a big JEE crawl cannot crowd out NEET chapters
const chapters = ['neet', 'jee'].flatMap((family) => [...groups.values()]
  .filter((g) => g.items.length >= MIN && g.family === family)
  .sort((a, b) => b.items.length - a.items.length || a.chapter.localeCompare(b.chapter))
  .slice(0, MAX_CHAPTERS));

const written = [];
let total = 0;
const familyTotal = { neet: 0, jee: 0 };
for (const g of chapters) {
  // each family gets its own budget so a big JEE crawl cannot starve the NEET banks
  const cap = g.family === 'jee' ? MAX_QUESTIONS_JEE : MAX_QUESTIONS;
  const budget = Math.min(g.items.length, cap - familyTotal[g.family]);
  if (budget <= 0) continue;
  const items = g.items.slice(0, budget);
  const questions = items.map((r, i) => {
    const opts = r.options.slice(0, 4);
    const a = r.answerIndex && r.answerIndex >= 1 && r.answerIndex <= opts.length ? r.answerIndex : (opts.findIndex((o) => o.correct) + 1) || null;
    return {
      id: 'gm-' + (r.id || `${g.subject}-${i}`),
      no: i + 1,
      q: r.question,
      o: opts.map((o) => o.text),
      a,
      s: r.solution || '',
      c: g.chapter,
      topic: r.topic || '',
      section: 'pyq',
      source: g.family === 'jee' ? 'getmarks-jee' : 'getmarks',
      exam: r.exam ? `${r.examName || r.exam},${r.year || ''}`.replace(/,$/, '') : '',
      year: r.year || null,
      url: r.url,
    };
  }).filter((q) => q.a);
  if (!questions.length) continue;

  const jee = g.family === 'jee';
  const bank = {
    sourceId: jee ? 'getmarks-jee' : 'getmarks',
    sourceLabel: jee ? 'MARKS JEE Main (getmarks.app)' : 'MARKS (getmarks.app)',
    exercise: 'pyq',
    exerciseLabel: jee ? 'JEE Main Previous Year Questions' : 'Previous Year Questions',
    chapter: g.chapter,
    subject: g.subject,
    importSource: 'https://www.getmarks.app/exams/questions/<slug>-<id> (public page crawl, docs/getmarks-public/public-questions.json)',
    questions,
  };
  const file = path.join(OUT, `${g.subject}-${slug(g.chapter)}-getmarks${jee ? '-jee' : ''}.json`);
  familyTotal[g.family] += questions.length;
  if (!DRY) await writeFile(file, JSON.stringify(bank, null, 1) + '\n');
  written.push({ file, subject: g.subject, chapter: g.chapter, family: g.family, questions: questions.length, available: g.items.length });
  total += questions.length;
}

// prune stale banks from earlier crawls
const pruned = [];
if (PRUNE && !DRY) {
  const keep = new Set(written.map((w) => path.resolve(w.file)));
  for (const f of await readdir(OUT)) {
    if (!/-getmarks(-jee)?\.json$/.test(f)) continue;
    if (keep.has(path.resolve(path.join(OUT, f)))) continue;
    await unlink(path.join(OUT, f));
    pruned.push(f);
  }
}

const md = [
  `# MARKS public-page banks — ${new Date().toISOString()}`,
  '',
  `- source records: ${records.length} · chapters written: ${written.length} · questions written: ${total} (NEET cap ${MAX_QUESTIONS}, JEE cap ${MAX_QUESTIONS_JEE}, min ${MIN}/chapter) · pruned stale banks: ${pruned.length}`,
  `- NEET: ${written.filter((w) => w.family === 'neet').length} banks / ${familyTotal.neet} questions · JEE Main: ${written.filter((w) => w.family === 'jee').length} banks / ${familyTotal.jee} questions`,
  '',
  '| file | family | subject | chapter | questions | available |',
  '|---|---|---|---|---|---|',
  ...written.map((w) => `| \`${w.file}\` | ${w.family} | ${w.subject} | ${w.chapter.replace(/\|/g, '\\|')} | ${w.questions} | ${w.available} |`),
  '',
].join('\n');
if (!DRY) { await mkdir('docs/getmarks-public', { recursive: true }); await writeFile('docs/getmarks-public/banks-summary.md', md); }

console.log(JSON.stringify({ chapters: written.length, questions: total, pruned: pruned.length, dryRun: DRY, files: written.slice(0, 5).map((w) => w.file) }, null, 2));