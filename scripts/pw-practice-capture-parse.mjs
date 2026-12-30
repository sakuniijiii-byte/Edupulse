// Parse a pw-infinite-practice-capture.json (from the userscript/console
// recorder) and summarise what the batch's practice API has revealed so far.
//
// Usage: node scripts/pw-practice-capture-parse.mjs [capture-file.json]
// Writes data/pw-infinite-practice/<batchId>.json with batch metadata and
// whatever subjects/chapters/questions the capture contains.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(here, '..');
const file = process.argv[2] || resolve(repo, 'scripts/books-export/pw-infinite-practice-capture.json');

const cap = JSON.parse(readFileSync(file, 'utf8'));
const calls = Array.isArray(cap.calls) ? cap.calls : [];
const apiCalls = calls.filter(c => /^https:\/\/api\.|^https:\/\/[a-z-]+\.penpencil\.cc\.cd\//i.test(c.url || '') || /api\.penpencil\.cc\.cd/.test(c.url || ''));

const out = {
  batchId: null,
  capturedAt: cap.stoppedAt || cap.startedAt || null,
  sourceCapture: file.replace(repo + '/', ''),
  subjects: [],
  chapters: [],
  questions: 0,
  apiCalls: [],
  notes: [],
};

for (const c of apiCalls) {
  let json = null;
  try { json = JSON.parse(c.body || ''); } catch { /* non-JSON */ }
  const u = new URL(c.url);
  const batchId = u.searchParams.get('batchId');
  if (batchId) out.batchId = batchId;
  const entry = { method: c.method || 'GET', path: u.pathname, query: Object.fromEntries(u.searchParams), status: c.status, bytes: (c.body || '').length };
  out.apiCalls.push(entry);

  const d = json && json.data;
  if (d && Array.isArray(d.subjects)) {
    out.subjects = d.subjects.map(s => ({ name: s.englishName || s.name, hindi: s.hindiName || null, id: s.subjectId || s.id }));
    out.batchMeta = {
      examCategory: d.examCategory || null,
      exams: d.exams || [],
      maxChapter: d.maxChapter ?? null,
      multiLangEnabled: d.multiLangEnabled ?? null,
      pyqEnabled: d.pyqEnabled ?? null,
    };
  }
  if (d && Array.isArray(d.chapters)) {
    out.chapters = d.chapters.map(ch => ({ name: ch.englishName || ch.name || ch.title, id: ch.chapterId || ch.id, subjectId: ch.subjectId || null }));
  }
  if (d && (Array.isArray(d.questions) || Array.isArray(d.sections) || Array.isArray(d.questionList))) {
    const qs = d.questions || d.questionList || [];
    const sections = d.sections || [];
    out.questions = qs.length || sections.reduce((n, s) => n + (s.questions ? s.questions.length : 0), 0);
  }
}

if (!out.subjects.length && !out.chapters.length && !out.questions) {
  out.notes.push('No practice data yet — open a subject, then a chapter, then let the questions load before saving the capture.');
}

console.log(`capture: ${out.sourceCapture}`);
console.log(`batchId: ${out.batchId}`);
if (out.batchMeta) console.log(`batch: ${JSON.stringify(out.batchMeta)}`);
console.log(`api calls: ${out.apiCalls.length}`);
for (const a of out.apiCalls) console.log(`  ${a.status} ${a.method} ${a.path}${a.query.batchId ? '?batchId=' + a.query.batchId : ''}${a.query.subjectId ? '&subjectId=' + a.query.subjectId : ''} (${a.bytes} bytes)`);
console.log(`subjects (${out.subjects.length}): ${out.subjects.map(s => s.name).join(', ') || '-'}`);
if (out.chapters.length) console.log(`chapters (${out.chapters.length}): ${out.chapters.slice(0, 10).map(c => c.name).join(', ')}${out.chapters.length > 10 ? ' …' : ''}`);
if (out.questions) console.log(`questions: ${out.questions}`);
for (const n of out.notes) console.log('note:', n);

if (out.batchId) {
  const dir = resolve(repo, 'data/pw-infinite-practice');
  mkdirSync(dir, { recursive: true });
  const dest = resolve(dir, `${out.batchId}.json`);
  writeFileSync(dest, JSON.stringify(out, null, 1));
  console.log(`wrote ${dest.replace(repo + '/', '')}`);
}