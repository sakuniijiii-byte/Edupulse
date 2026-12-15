#!/usr/bin/env node
// Smoke-test the real option-image and multi-key helpers from both app copies.
// This checks the markup and image URLs, not browser layout or manual PDF fidelity.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';

const manifest = JSON.parse(fs.readFileSync('data/pdf-site-manifest.json', 'utf8'));
for (const filename of ['index.html', 'Js/core.js']) {
  const source = fs.readFileSync(filename, 'utf8');
  const segment = (start, end) => {
    const a = source.indexOf(start), b = source.indexOf(end, a + start.length);
    assert(a >= 0 && b > a, `${filename}: missing ${start} or ${end}`);
    return source.slice(a, b);
  };
  const code = segment('function epIsCorrect(q, chosen) {', 'function normalizeQuestion(')
    + segment('function epImgCands(stems) {', 'const epImgAttrs =')
    + segment('function epOptImg(q, i) {', 'function epImgOk(el)');
  const context = vm.createContext({
    EP_IMG_BASES: ['/images/', '/images/output/images/', '/images/images/'],
    EP_IMG_EXT: ['png', 'jpg', 'jpeg', 'webp'], EP_BASE_OK: '', EP_EXT_OK: '', EP_IMG_OK: {},
    epCanonBase: () => '', escapeHtml: s => String(s),
    epImgAttrs: (_ref, candidates) => `src="${candidates[0]}"`,
  });
  vm.runInContext(code, context);
  const render = vm.runInContext('epOptImg', context);
  const isCorrect = vm.runInContext('epIsCorrect', context);
  const correctLetters = vm.runInContext('epCorrectLetters', context);
  let questions = 0, images = 0, multiKey = 0;
  for (const entries of Object.values(manifest.chapters)) for (const entry of entries) {
    const bank = JSON.parse(fs.readFileSync(path.join('data', entry.file), 'utf8'));
    for (const q of bank.questions) {
      const normalized = { ...q, correct: q.a - 1, acceptedCorrect: q.acceptedCorrect };
      assert(q.acceptedCorrect.every(i => isCorrect(normalized, i)), q.id);
      assert(q.acceptedCorrect.every(i => correctLetters(normalized).includes('ABCD'[i])), q.id);
      for (let i = 0; i < 4; i++) {
        const markup = render(q, i);
        const refs = q.optionImages[i];
        assert.equal((markup.match(/<img /g) || []).length, refs.length, `${filename}: ${q.id} option ${i}`);
        for (const ref of refs) {
          assert(markup.includes(`src="/images/${ref}"`), `${filename}: ${q.id} missing ${ref}`);
          assert(fs.existsSync(path.join('images', ref)), `${filename}: absent ${ref}`);
          images++;
        }
      }
      questions++;
      multiKey += q.acceptedCorrect.length > 1;
    }
  }
  assert.equal(questions, 2642);
  assert.equal(multiKey, 3);
  assert(images > 100);
  console.log(`PASS ${filename}: ${questions} practice questions, ${images} option-image tags, ${multiKey} multi-key questions`);
}
