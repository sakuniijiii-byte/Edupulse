// Map a PW EduVibe infinite-practice batch's chapters onto the practice banks
// EduPulse already ships (Allen / DR Ali / NK Sharma / Pikachu), so the batch
// gets a working practice bank without touching the signed PW API.
//
// Usage: node scripts/map-pw-batch-chapters.mjs [batchId]
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(here, '..');
const batchId = process.argv[2] || '678b4cf5a3a368218a2b16e7';
const batchFile = resolve(repo, `data/pw-infinite-practice/${batchId}.json`);
if (!existsSync(batchFile)) { console.error('No batch file:', batchFile); process.exit(1); }
const batch = JSON.parse(readFileSync(batchFile, 'utf8'));

// App chapter names come from index.html's data object.
const html = readFileSync(resolve(repo, 'index.html'), 'utf8');
const bioLine = html.split('\n').find(l => l.startsWith('Biology: ['));
const appChapters = [...String(bioLine).matchAll(/'([^']+)'/g)].map(m => m[1]);
const index = JSON.parse(readFileSync(resolve(repo, 'data/practice-bank-index.json'), 'utf8'));
const counts = index.chapterCounts || {};

// PW chapter name -> app chapter name (where they differ)
const ALIAS = {
  'Morphology of Flowering plants': 'Morphology and Anatomy of Flowering Plants',
  'Anatomy of Flowering Plants': 'Morphology and Anatomy of Flowering Plants',
  'The Living World': 'Diversity in the Living World',
  'Photosynthesis in Higher Plants': 'Photosynthesis in Plants',
};
const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();

const out = { batchId, generatedAt: new Date().toISOString(), subject: 'Biology', pwChapters: [], totalQuestions: 0 };
const seenApp = new Set();
for (const ch of (batch.chapters || [])) {
  const appName = ALIAS[ch.name] || appChapters.find(a => norm(a) === norm(ch.name)) || null;
  const q = appName ? (counts['Biology|' + appName] || 0) : 0;
  out.pwChapters.push({ pw: ch.name, pwChapterId: ch.id, pwQuestionCount: ch.questionCount, appChapter: appName, appQuestions: q });
  if (appName && !seenApp.has(appName)) { seenApp.add(appName); out.totalQuestions += q; }
}
out.covered = out.pwChapters.filter(c => c.appChapter).length;
out.uncovered = out.pwChapters.filter(c => !c.appChapter).map(c => c.pw);

const dest = resolve(repo, `data/pw-infinite-practice/${batchId}-bank.json`);
writeFileSync(dest, JSON.stringify(out, null, 1));
console.log(`batch ${batchId}: ${out.covered}/${out.pwChapters.length} PW chapters mapped, ~${out.totalQuestions} questions already in EduPulse banks`);
for (const c of out.pwChapters) console.log(`  ${c.appChapter ? 'OK  ' : 'MISS'} ${c.pw.padEnd(42)} -> ${c.appChapter || '-'} (${c.appQuestions})`);
if (out.uncovered.length) console.log('uncovered:', out.uncovered.join(', '));
console.log('wrote', dest.replace(repo + '/', ''));