#!/usr/bin/env node
// Small, deployment-local catalog of Practice banks and *normalized* chapter
// counts. The UI can show every chapter immediately without downloading all
// exercise files just to count them; opening a chapter still loads the real data.
import { readdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const between = (text, begin, end) => {
  const start = text.indexOf(begin);
  if (start < 0) throw Error(`Practice source marker missing: ${begin}`);
  const stop = text.indexOf(end, start + begin.length);
  if (stop < 0) throw Error(`Practice source marker missing: ${end}`);
  return text.slice(start, stop);
};

export async function practiceBankIndex(dataDir = path.join(root, 'data')) {
  const banks = new Map();
  for (const file of (await readdir(dataDir)).sort()) {
    if (!/^(biology|chemistry|physics)-[a-z0-9-]+\.json$/.test(file)) continue;
    const bank = JSON.parse(await readFile(path.join(dataDir, file), 'utf8'));
    if (bank?.document_metadata) continue; // archival extraction, not a Practice bank
    const questions = Array.isArray(bank) ? bank : bank?.questions || bank?.qs;
    if (Array.isArray(questions) && questions.length) banks.set(file, bank);
  }
  const files = [...banks.keys()];
  const html = await readFile(path.join(root, 'index.html'), 'utf8');
  const pdfManifest = JSON.parse(await readFile(path.join(dataDir, 'pdf-site-manifest.json'), 'utf8'));
  const catalog = { version: 1, files };
  // Reuse the site's discovery, dedupe and validation rules, rather than adding
  // raw JSON lengths (which include a few invalid questions and repeated rows).
  const loader = between(html, 'const FILE_OVERRIDES = {};', 'async function fetchDataFile(');
  const normalizer = between(html, 'const EP_BANK_ISSUES = [];', '// ---- Figure images');
  const subjects = between(html, 'const data = {\nBiology:', 'const TOTAL_CHAPTERS = ');
  const context = vm.createContext({
    window: {}, URL, AbortController, setTimeout, clearTimeout,
    location: { href: 'https://example.test/index.html' },
    localStorage: { getItem: () => null, setItem() {} },
    simpleHash: text => { let h = 0; for (const c of String(text)) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h).toString(36); },
    showToast() {}, console: { warn() {}, log() {} },
    fetch: async url => {
      if (url === '/data/practice-bank-index.json') return {
        ok: true, headers: { get: () => 'application/json' }, json: async () => catalog
      };
      if (url === '/data/pdf-site-manifest.json') return {
        ok: true, headers: { get: () => 'application/json' }, json: async () => pdfManifest
      };
      return { ok: false, status: 404 }; // old single-file fallback for empty chapters
    }
  });
  vm.runInContext(loader + '\n' + normalizer + '\n' + subjects, context);
  context.window.readBank = async name => banks.has(name) ? { json: async () => banks.get(name) } : null;
  vm.runInContext('fetchExerciseFile = window.readBank', context);
  const load = vm.runInContext('loadChapterRaw', context);
  const normalize = vm.runInContext('normalizeQuestions', context);
  const data = vm.runInContext('data', context);
  const chapterCounts = {};
  for (const [subj, chapters] of Object.entries(data)) {
    for (const ch of chapters) {
      const key = `${subj}|${ch}`;
      const qs = normalize(await load(subj, ch), subj, ch);
      chapterCounts[key] = qs.length;
    }
  }
  catalog.chapterCounts = chapterCounts;
  return catalog;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const mode = process.argv[2];
  if (!['--write', '--check'].includes(mode) || process.argv.length !== 3)
    throw Error('Usage: node scripts/generate-practice-bank-index.mjs --write|--check');
  const file = path.join(root, 'data/practice-bank-index.json');
  const expected = JSON.stringify(await practiceBankIndex(), null, 2) + '\n';
  if (mode === '--write') await writeFile(file, expected);
  else if (await readFile(file, 'utf8') !== expected) throw Error(`${file} is stale; run with --write`);
  console.log(`PASS local Practice index: ${JSON.parse(expected).files.length} banks, ${Object.keys(JSON.parse(expected).chapterCounts).length} chapter counts`);
}
