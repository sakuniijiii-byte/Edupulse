#!/usr/bin/env node
// Search the MARKS public crawl (and the built banks) for a term.
//
//   node scripts/getmarks-public-search.mjs verma
//   node scripts/getmarks-public-search.mjs "photoelectric" --limit 5
//   node scripts/getmarks-public-search.mjs "hc verma" --banks
//
// Searches question text, options, solution, chapter/topic/exam fields and the
// page URL slug. Prints id, exam, chapter and a snippet with the match
// highlighted, plus the public page URL. Exits 1 when nothing matches, so it
// can be used in CI as a "does this corpus contain X?" check.

import { readFile, readdir } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const term = args.find((a) => !a.startsWith('--'));
const LIMIT = Number((args.includes('--limit') ? args[args.indexOf('--limit') + 1] : '10'));
const BANKS = args.includes('--banks');
const CRAWL = args.find((a, i) => args[i - 1] === '--src') || 'docs/getmarks-public/public-questions.json';

if (!term) {
  console.error('usage: node scripts/getmarks-public-search.mjs <term> [--limit N] [--banks] [--src <crawl.json>]');
  process.exit(2);
}

const needle = term.toLowerCase();
const hits = [];
const scan = (rec, where) => {
  const fields = { question: rec.q ?? rec.question, solution: rec.s ?? rec.solution, chapter: rec.c ?? rec.chapter, topic: rec.topic, exam: rec.exam, url: rec.url };
  if (Array.isArray(rec.o ?? rec.options)) fields.options = (rec.o ?? rec.options).map((o) => (typeof o === 'string' ? o : o.text)).join(' | ');
  for (const [k, v] of Object.entries(fields)) {
    if (typeof v !== 'string' || !v.toLowerCase().includes(needle)) continue;
    const i = v.toLowerCase().indexOf(needle);
    const snippet = v.slice(Math.max(0, i - 60), i + needle.length + 60).replace(/\s+/g, ' ');
    hits.push({ where, id: rec.id || rec.url, exam: rec.exam || '', chapter: rec.chapter || rec.c || '', field: k, snippet, url: rec.url || '' });
    return;
  }
};

const crawl = JSON.parse(await readFile(CRAWL, 'utf8'));
for (const r of crawl.records || []) scan(r, 'crawl');

if (BANKS) {
  for (const f of (await readdir('data')).filter((f) => f.endsWith('.json'))) {
    let d; try { d = JSON.parse(await readFile(path.join('data', f), 'utf8')); } catch { continue; }
    if (!Array.isArray(d.questions)) continue;
    for (const q of d.questions) scan(q, f);
  }
}

const label = BANKS ? 'crawl + data/*-*.json banks' : 'crawl';
console.log(`search "${term}" in ${label}: ${hits.length} hit(s) (crawl records: ${(crawl.records || []).length})`);
for (const h of hits.slice(0, LIMIT)) {
  console.log(`\n[${h.where}] ${h.field} · ${h.exam} · ${h.chapter}`);
  console.log(`  id: ${h.id}${h.url ? `\n  url: ${h.url}` : ''}`);
  console.log(`  …${h.snippet}…`);
}
process.exitCode = hits.length ? 0 : 1;