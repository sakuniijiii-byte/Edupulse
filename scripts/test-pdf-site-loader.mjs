#!/usr/bin/env node
// Execute the actual browser loader/normalizer against the local served site,
// without installing a browser or relying on the production GitHub API.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const origin = process.argv[2] || 'http://127.0.0.1:4173';
const html = fs.readFileSync('index.html', 'utf8');
const loader = html.slice(html.indexOf('const FILE_OVERRIDES = {};'), html.indexOf('async function fetchDataFile('));
const normalizer = html.slice(html.indexOf('function epIsCorrect(q, chosen) {'), html.indexOf('// ---- Figure images', html.indexOf('function epIsCorrect(q, chosen) {')));
assert(loader.includes('async function loadRawBySlug('));
assert(normalizer.includes('function normalizeQuestions('));
const manifest = JSON.parse(fs.readFileSync('data/pdf-site-manifest.json', 'utf8'));
const names = fs.readdirSync('data').filter(n => n.endsWith('.json'));

async function run(indexMode) {
  const saved = new Map();
  const fetchFromSite = async (input, options) => {
    const value = String(input);
    if (value === '/data/practice-bank-index.json' && indexMode !== 'site') return { ok: false, status: 404 };
    if (value.startsWith('https://api.github.com/')) {
      if (indexMode === 'unavailable') return { ok: false, status: 403 };
      const rows = (indexMode === 'complete' ? names : []).map(name => ({ type: 'file', name }));
      return { ok: true, status: 200, json: async () => rows };
    }
    const url = new URL(value, origin + '/index.html');
    return fetch(url, options);
  };
  const context = vm.createContext({ window: {}, localStorage: {
    getItem: key => saved.get(key) || null,
    setItem: (key, value) => saved.set(key, value),
  }, location: { href: origin + '/index.html' }, console, URL, AbortController,
  setTimeout, clearTimeout, fetch: fetchFromSite, showToast: () => {},
  simpleHash: () => 'fake' });
  vm.runInContext(loader + '\nconst EP_BANK_ISSUES = [];\n' + normalizer, context);
  let questions = 0, figures = 0, multi = 0;
  for (const [chapterSlug, entries] of Object.entries(manifest.chapters)) {
    let raw;
    try { raw = await vm.runInContext(`loadRawBySlug(${JSON.stringify(chapterSlug)})`, context); }
    catch (error) { throw new Error(`${indexMode}: ${chapterSlug}: ${error.message}`, { cause: error }); }
    const pdf = raw.filter(q => q.source?.startsWith('allen-pdf-'));
    const expected = entries.reduce((n, e) => n + e.count, 0);
    assert.equal(pdf.length, expected, `${indexMode}: ${chapterSlug} missing PDF questions`);
    const normalized = vm.runInContext('normalizeQuestions', context)(pdf, chapterSlug.split('-')[0], chapterSlug);
    assert.equal(normalized.length, expected, `${indexMode}: ${chapterSlug} rejected PDF questions`);
    for (const q of normalized) {
      assert.equal(q.options.length, 4);
      assert.equal(q.acceptedCorrect.includes(q.correct), true);
      assert(q.options.every((o, j) => o || q.optionImages[j]?.length));
      assert(q.qKey && q.sourcePdf && q.sourcePage);
      for (const key of q.acceptedCorrect) {
        assert.equal(vm.runInContext('epIsCorrect', context)(q, key), true);
      }
      questions++;
      multi += q.acceptedCorrect.length > 1 ? 1 : 0;
      figures += (q.img || []).length + (q.optionImages || []).reduce((n, o) => n + o.length, 0);
    }
  }
  assert.equal(questions, 2642);
  assert.equal(figures, 686);
  assert.equal(multi, 3);
  const issues = vm.runInContext('EP_BANK_ISSUES', context);
  assert.equal(issues.length, 0, issues.join('\n'));
  console.log(`PASS ${indexMode} catalog: ${questions} normalized questions, ${figures} figure placements, ${multi} multi-key questions`);
}
await run('site');
await run('complete');
await run('stale');
await run('unavailable');
