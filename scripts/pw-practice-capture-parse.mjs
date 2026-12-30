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
  if (c.reqBody) { entry.reqBody = String(c.reqBody).slice(0, 2000); out.requestSamples = out.requestSamples || []; out.requestSamples.push({ path: u.pathname, reqBody: entry.reqBody }); }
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
  if (Array.isArray(d)) {
    // /infinite-practice/chapters → array of chapters for a subject
    out.chapters = d.map(ch => ({
      name: ch.englishName || ch.name || ch.title,
      id: ch.chapterId || ch.id,
      subjectId: ch.subjectId || null,
      classId: ch.classId || null,
      questionCount: ch.questionCount != null ? Number(ch.questionCount) : null,
      easy: ch.questionCountEasy != null ? Number(ch.questionCountEasy) : null,
      medium: ch.questionCountMedium != null ? Number(ch.questionCountMedium) : null,
      hard: ch.questionCountHard != null ? Number(ch.questionCountHard) : null,
      pyq: ch.questionCountPYQ != null ? Number(ch.questionCountPYQ) : null,
    }));
  }
  if (d && Array.isArray(d.questions)) {
    // /infinite-practice/start-test → { _id: testId, questions: [...] }
    out.tests = out.tests || [];
    out.tests.push({
      testId: d._id || null,
      subjectName: d.questions[0] && d.questions[0].subjectName || null,
      chapterName: d.questions[0] && d.questions[0].chapterName || null,
      chapterId: d.questions[0] && d.questions[0].chapterId || null,
      subjectId: d.questions[0] && d.questions[0].subjectId || null,
      questions: d.questions.map(q => ({
        id: q.questionId,
        type: q.typeTitle || null,
        difficulty: q.difficulty ?? null,
        text: q.plainQuestionText || q.content || '',
        content: q.content || '',
        options: (q.options || []).map(o => (typeof o === 'string' ? o : o.text)),
      })),
    });
    out.questions = (out.questions || 0) + d.questions.length;
  }
  if (d && (d.options || d.solution || d.questionStatus)) {
    // /infinite-practice/submit-question → correct option + solution for one question
    out.submissions = out.submissions || [];
    out.submissions.push({
      questionStatus: d.questionStatus || null,
      correctAnswerPercentage: d.correctAnswerPercentage ?? null,
      markedSolution: d.markedSolution || null,
      correct: (d.options || []).filter(o => o.isCorrect).map(o => o.text),
      videoSolution: (d.solution || []).map(s => s.videoSolution && s.videoSolution.url).filter(Boolean),
      otherSolution: (d.solution || []).map(s => s.otherSolution).filter(Boolean),
    });
  }
}

if (!out.subjects.length && !out.chapters.length && !out.questions) {
  out.notes.push('No practice data yet — open a subject, then a chapter, then let the questions load before saving the capture.');
}
if (!out.notes.length && !out.tests) out.notes.push('No start-test capture yet — tap a chapter and start a test, then answer one question.');
if (!out.notes.length && out.tests && !out.submissions) out.notes.push('start-test captured but no submit-question answer yet — answer one question in the test.');
out.questions = out.questions || 0;

console.log(`capture: ${out.sourceCapture}`);
console.log(`batchId: ${out.batchId}`);
if (out.batchMeta) console.log(`batch: ${JSON.stringify(out.batchMeta)}`);
console.log(`api calls: ${out.apiCalls.length}`);
for (const a of out.apiCalls) console.log(`  ${a.status} ${a.method} ${a.path}${a.query.batchId ? '?batchId=' + a.query.batchId : ''}${a.query.subjectId ? '&subjectId=' + a.query.subjectId : ''} (${a.bytes} bytes)`);
console.log(`subjects (${out.subjects.length}): ${out.subjects.map(s => s.name).join(', ') || '-'}`);
if (out.chapters.length) console.log(`chapters (${out.chapters.length}): ${out.chapters.slice(0, 10).map(c => c.name).join(', ')}${out.chapters.length > 10 ? ' …' : ''}`);
if (out.questions) console.log(`questions captured: ${out.questions}`);
if (out.tests) console.log(`tests: ${out.tests.length} (${out.tests.map(t => t.testId + ': ' + t.questions.length + 'q').join(', ')})`);
if (out.submissions) console.log(`submissions/answers: ${out.submissions.length}`);
if (out.requestSamples) for (const r of out.requestSamples) console.log(`request ${r.path}: ${r.reqBody.slice(0, 300)}`);
for (const n of out.notes) console.log('note:', n);

if (out.batchId) {
  const dir = resolve(repo, 'data/pw-infinite-practice');
  mkdirSync(dir, { recursive: true });
  const dest = resolve(dir, `${out.batchId}.json`);
  writeFileSync(dest, JSON.stringify(out, null, 1));
  console.log(`wrote ${dest.replace(repo + '/', '')}`);
}