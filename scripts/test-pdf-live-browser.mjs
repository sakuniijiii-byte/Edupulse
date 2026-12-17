#!/usr/bin/env node
// Browser acceptance test of the real, public EduPulse Practice implementation.
// Run after `npm install --prefix .cache/pdf-browser --no-save playwright-core`
// and `.cache/pdf-browser/node_modules/.bin/playwright-core install chromium`.
// Does not prove PDF transcription or diagram crop fidelity; those require human review.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';

async function main() {
const root = path.resolve(import.meta.dirname, '..');
const requireBrowser = createRequire(path.join(root, '.cache/pdf-browser/entry.cjs'));
const { chromium } = requireBrowser('playwright-core');
const origin = new URL(process.env.SITE_ORIGIN || 'https://edupulse.cc.cd').origin;
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'data/pdf-site-manifest.json'), 'utf8'));
const expected = Object.entries(manifest.chapters).map(([slug, entries]) => {
  const banks = entries.map(({ file }) => JSON.parse(fs.readFileSync(path.join(root, 'data', file), 'utf8')));
  const { subject, chapter } = banks[0];
  assert(banks.every(b => b.subject === subject && b.chapter === chapter));
  return { slug, subject, chapter, questions: banks.flatMap(b => b.questions.map(q => ({
    id: q.id, text: q.q.trim(), options: q.o.map(x => x.trim()),
    correct: q.a - 1, acceptedCorrect: q.acceptedCorrect,
    images: q.img, optionImages: q.optionImages, figureLabels: q.figureLabels || [],
  }))) };
});
assert.equal(expected.length, 17);

// The asset audit checks all 774 published banks, figures and the manifest. Check that this host also serves
// the *same application code* whose loader and practice helpers we are testing.
for (const file of ['index.html', 'Js/core.js']) {
  const response = await fetch(`${origin}/${file}`, { signal: AbortSignal.timeout(60000) });
  assert.equal(response.status, 200, `Live app file ${file} HTTP ${response.status}`);
  const actual = Buffer.from(await response.arrayBuffer());
  assert.deepEqual(actual, fs.readFileSync(path.join(root, file)), `Live app file ${file} differs from this commit`);
}
console.log(`PASS public application HTML and JS match this checkout at ${origin}`);

const browser = await chromium.launch({ headless: true,
  ...(process.env.CHROMIUM_EXECUTABLE ? { executablePath: process.env.CHROMIUM_EXECUTABLE,
    args: ['--no-sandbox', '--disable-dev-shm-usage'] } : {}) });
try {
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 },
    extraHTTPHeaders: { 'Cache-Control': 'no-cache' } });
  const page = await context.newPage();
  // Chromium can land on a stale HTML edge even when Node's earlier byte check
  // fetched the current app. Verify the actual document used by Practice too.
  const navigation = await page.goto(`${origin}/index.html?pdf-audit=${Date.now()}`,
    { waitUntil: 'domcontentloaded', timeout: 90000 });
  assert.equal(navigation.status(), 200);
  const sha = bytes => createHash('sha256').update(bytes).digest('hex');
  assert.equal(sha(await navigation.body()), sha(fs.readFileSync(path.join(root, 'index.html'))),
    'Chromium navigated to an outdated index.html, despite the Node asset check');
  await page.waitForFunction(() => typeof loadChapterRaw === 'function' && typeof normalizeQuestions === 'function' && typeof openPracticeSetup === 'function', null, { timeout: 60000 });
  assert.equal(await page.evaluate(() => typeof window.katex?.renderToString), 'function',
    'The local KaTeX bundle must load; raw TeX is not an acceptable PDF question rendering');

  // Exercise the site's actual chapter discovery/normalization in a real browser,
  // rather than merely GETting JSON or repeating its parsing in a separate script.
  const results = await page.evaluate(async chapters => {
    const checks = [];
    for (const { slug, subject, chapter, questions } of chapters) {
      const raw = await loadChapterRaw(subject, chapter);
      const normalized = normalizeQuestions(raw, subject, chapter);
      const found = normalized.filter(q => q.source.startsWith('allen-pdf-'));
      const byId = new Map(found.map(q => [q.id, q]));
      const issues = [];
      if (found.length !== questions.length || byId.size !== questions.length)
        issues.push(`expected ${questions.length}, got ${found.length} (${byId.size} unique)`);
      for (const original of questions) {
        const live = byId.get(original.id);
        if (!live) { issues.push(`missing ${original.id}`); continue; }
        if (live.question !== original.text || JSON.stringify(live.options) !== JSON.stringify(original.options)
            || live.correct !== original.correct
            || JSON.stringify(live.acceptedCorrect) !== JSON.stringify(original.acceptedCorrect)
            || JSON.stringify(live.img) !== JSON.stringify(original.images)
            || JSON.stringify(live.optionImages) !== JSON.stringify(original.optionImages)
            || JSON.stringify(live.figureLabels) !== JSON.stringify(original.figureLabels))
          issues.push(`normalized mismatch ${original.id}`);
      }
      checks.push({ slug, expected: questions.length, actual: found.length, issues: issues.slice(0, 10),
        rawCount: raw.length, normalizedCount: normalized.length,
        sources: [...new Set(normalized.map(q => q.source))].slice(0, 12),
        rawSample: raw[0] ? { id: raw[0].id, source: raw[0].source } : null });
    }
    return { checks, bankIssues: EP_BANK_ISSUES.filter(x => x.includes('allen-pdf-')),
      diagnostics: EP_DIAGNOSTICS,
      manifestCount: Object.keys(await epPdfManifest()).length,
      failedFiles: EP_DIAGNOSTICS.failedQuestionFiles.filter(x => JSON.stringify(x).includes('allen-pdf-')) };
  }, expected);
  for (const chapter of results.checks) if (chapter.issues.length) throw new Error(
    `${chapter.slug}: ${JSON.stringify({ count: chapter.rawCount, normalized: chapter.normalizedCount, sources: chapter.sources, rawSample: chapter.rawSample, manifestCount: results.manifestCount, diagnostics: results.diagnostics, failedFiles: results.failedFiles }).slice(0, 1050)}`);
  assert.deepEqual(results.bankIssues, []);
  assert.deepEqual(results.failedFiles, []);
  assert.equal(results.checks.reduce((sum, ch) => sum + ch.actual, 0), 2642);
  console.log(`PASS browser Practice loader: ${results.checks.length} chapters, 2642 PDF questions, no skipped questions or missing files`);

  // The web platform should decode every served PNG (the byte audit alone does
  // not ensure images are renderable). Avoid flooding the browser/network.
  const refs = [...new Set(expected.flatMap(ch => ch.questions.flatMap(q =>
    [...q.images, ...q.optionImages.flat()])))];
  assert.equal(refs.length, manifest.figures, 'served figure references must match the published manifest');
  const decoded = await page.evaluate(async names => {
    const bad = [];
    for (let start = 0; start < names.length; start += 12) {
      await Promise.all(names.slice(start, start + 12).map(async ref => {
        const image = new Image();
        image.src = '/images/' + ref;
        try { await image.decode(); if (image.naturalWidth < 10 || image.naturalHeight < 10) bad.push(ref); }
        catch { bad.push(ref); }
      }));
    }
    return { checked: names.length, bad };
  }, refs);
  assert.deepEqual(decoded.bad, [], `Undecodable figures: ${decoded.bad.slice(0, 10).join(', ')}`);
  console.log(`PASS browser PNG decode: ${decoded.checked} PDF figures`);

  // Start practice through the real setup pathway, then render both a stem
  // diagram and a choice diagram to confirm the on-screen image references.
  const renderExample = async ({ subject, chapter }, withOptionImage, targetId = '') => {
    // Open, select and start in one browser task. The scope dialog is drawn
    // synchronously by openPracticeSetup, while a separate preload may repaint
    // the modal between Playwright tasks. An intermediate wait can therefore
    // observe a button that has vanished by the following evaluate call.
    await page.evaluate(async ({ subject, chapter }) => {
      openPracticeSetup(subject, chapter, { length: 'all', source: 'All' }, true);
      const button = document.querySelector('#modalContentSlot [data-value="all"]');
      if (!button) throw new Error(`All-length Practice control missing for ${chapter}`);
      button.click();
      if (!button.classList.contains('ring-2')) throw new Error('All-length Practice selection did not apply');
      await startConfiguredPractice(subject, chapter);
    }, { subject, chapter });
    const sample = await page.evaluate(({ option, targetId }) => {
      const index = quizState.questions.findIndex(q => targetId ? q.id === targetId : option
        ? q.optionImages?.some(group => group.length)
        : (Array.isArray(q.img) ? q.img.length : !!q.img));
      if (index < 0) return null;
      quizState.currentIndex = index;
      renderPracticeQuiz();
      return { id: quizState.questions[index].id,
        stemImages: quizState.questions[index].img || [],
        optionImages: quizState.questions[index].optionImages.flat(),
        images: [...(quizState.questions[index].img || []), ...quizState.questions[index].optionImages.flat()] };
    }, { option: withOptionImage, targetId });
    assert(sample, `No ${withOptionImage ? 'option' : 'stem'} image in ${chapter}`);
    const displayed = await page.locator('img[data-ref]').evaluateAll(images => images.map(el => el.getAttribute('data-ref')));
    for (const ref of sample.images) assert(displayed.includes(ref), `${sample.id} not displaying ${ref}`);
    if (targetId === 'chemistry-alcohols-phenols-and-ethers-ex3-q15') {
      assert.equal(sample.stemImages.length, 1, 'Alcohols Q15 must show its complete reaction in the stem');
      assert.equal(sample.optionImages.length, 4, 'Alcohols Q15 must show four distinct complete product pairs in answer cards');
      const counts = await page.locator('.ep-opt-img').count();
      assert.equal(counts, 4, 'All four Alcohols Q15 product pairs must render in their answer cards');
    }
    if (targetId === 'chemistry-reaction-mechanism-ex2-q18') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'All four Q18 carbocation charges must typeset rather than display raw TeX');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q25', 'q30', 'q32', 'q38', 'q44', 'q58'].some(n => targetId === `chemistry-ionic-equilibrium-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(),
        ['q30', 'q58'].some(n => targetId.endsWith(n)) ? 3 : 4,
        'Ionic Equilibrium source-checked formulas and ionic powers must typeset');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q56') {
      assert.equal(await page.locator('.katex .mtable').count(), 1,
        'Q56 three-row solubility product table must typeset as aligned columns');
      assert.equal(await page.locator('.ep-math-raw, .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q66') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'All four Q66 acid-mixture choices must typeset');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 12,
        'Each Q66 choice must contain three source-checked molar fractions');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q76') {
      assert.equal(await page.locator('.katex .mfrac').count(), 2,
        'Q76 candidates (b) and (c) must retain their distinct printed fractions');
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q78') {
      assert.equal(await page.locator('.katex .mtable').count(), 1,
        'Q78 five-solution table must render as aligned rows');
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q87') {
      assert.equal(await page.locator('#epq-ops .sqrt').count(), 5,
        'Q87 options A–C must retain all five printed square roots');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q95', 'q97', 'q99', 'q105', 'q113', 'q114', 'q116'].some(n => targetId === `chemistry-ionic-equilibrium-ex1-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: source-checked buffer powers and subscripts must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q113') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 2,
        'Q113 must retain both N/10 titration fractions');
    }
    if (['q114', 'q117', 'q126'].some(n => targetId === `chemistry-ionic-equilibrium-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(),
        targetId.endsWith('q126') ? 8 : 4,
        `${targetId}: all four printed ionic choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q118', 'q126'].some(n => targetId === `chemistry-ionic-equilibrium-ex1-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: complete acid-base reaction must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q130') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 1,
        'Q130 choice C must retain its printed half-mole H2 coefficient');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q136') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Q136 must display four typeset printed species');
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q138') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 3,
        'Q138 must typeset its reaction and the two named Bronsted bases');
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex1-q140') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Q140 must retain both charged proton symbols');
    }
    if (['q136', 'q138', 'q140'].some(n => targetId === `chemistry-ionic-equilibrium-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex2-q9') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 8,
        'Ionic II Q9 must retain two printed molarity fractions per mixture');
    }
    if (['q6', 'q8', 'q9', 'q20'].some(n => targetId === `chemistry-ionic-equilibrium-ex2-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: restored Exercise II ions and scientific notation must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (['q10', 'q15', 'q24'].some(n => targetId === `chemistry-ionic-equilibrium-ex2-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four solubility choices must retain their powers and units`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex2-q27') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 0,
        'The separately printed pKa/pKb condition belongs with Q27, not option D');
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Q27 must render its two source-printed buffer constants');
    }
    if (['q8', 'q12'].some(n => targetId === `chemistry-ionic-equilibrium-ex3-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four source-checked solubility powers must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q14', 'q23'].some(n => targetId === `chemistry-ionic-equilibrium-ex3-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four printed solubility-product choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q23') {
      assert.equal(await page.locator('#epq-ops .sqrt').count(), 3,
        'Q23 must render one square root and two fourth roots');
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q17') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 7,
        'Q17 must typeset the printed AgIO3 equilibrium, Ksp and concentration');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q30') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Q30 must retain all four printed indicator concentration ratios');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q32') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 8,
        'Q32 must typeset four acid/base pairs with the printed ionic charges');
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q35') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 1,
        'Q35 choice C must preserve the printed reciprocal of Ka1');
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q49') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 12,
        'Q49 must render all three conjugate-acid species in each printed option');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q42', 'q51'].some(n => targetId === `chemistry-ionic-equilibrium-ex3-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: restored temperature or unusual printed complex must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q52') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 3,
        'Q52 Column-II must display all three printed hydrolysis formulas');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q53') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 5,
        'Q53 must render its salt formulas and Ka/Kb conditions');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-ionic-equilibrium-ex3-q11') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 3,
        'Q11 must typeset three acetate/acetic acid concentrations without PDF debris');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q44', 'q46', 'q47', 'q48', 'q50'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >=
        (targetId.endsWith('q44') ? 2 : 4),
        `${targetId}: printed rate units and fractions must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q48') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Q48 must display two complete numerator/denominator answers');
    }
    if (['q46', 'q48', 'q50', 'q51', 'q57'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: source units, rate law or half-life must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q43') {
      assert.equal(sample.stemImages.length, 1, 'Q43 complete X/Y concentration graph belongs in stem');
      assert.equal(sample.optionImages.length, 0, 'Q43 time fractions remain text choices');
      assert.equal(await page.locator('#epq-ops .katex').count(), 3,
        'Q43 must typeset all three printed time-fraction choices');
    }
    if (['q32', 'q39', 'q40'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 3,
        `${targetId}: distinct printed rate-law powers must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q32', 'q33', 'q39', 'q41', 'q42'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() >= 2,
        `${targetId}: mechanism reactions or zero-order units must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q20') {
      assert.equal(sample.stemImages.length, 1, 'Q20 complete rate table belongs in the stem');
      assert.equal(sample.optionImages.length, 0, 'Q20 choices are numeric text, not images');
    }
    if (['q21', 'q22', 'q31'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four source rate-law powers must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q26', 'q27', 'q28', 'q30'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: printed fractions, indexed reaction or powers must typeset`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (['q16', 'q17', 'q18', 'q19'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert.equal(sample.stemImages.length, 1, `${targetId}: complete data table belongs in the stem`);
      assert.equal(sample.optionImages.length, 0, `${targetId}: rate-law answers are text, not crops`);
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 0);
    }
    if (['q10', 'q11', 'q12', 'q13', 'q15', 'q16', 'q17', 'q18'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >=
        (['q10', 'q11', 'q12', 'q15', 'q18'].some(n => targetId.endsWith(n)) ? 2 : 4),
        `${targetId}: printed fractions or rate-law powers must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q1', 'q2', 'q3', 'q5', 'q6', 'q7', 'q8', 'q9'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >=
        (targetId.endsWith('q5') ? 3 : 4),
        `${targetId}: source-checked rate formulae, signs or units must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q2', 'q3', 'q5', 'q6', 'q7', 'q9'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() >= 2,
        `${targetId}: source rate-law notation must typeset in the stem`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q74') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 10,
        'Bonding Q74 must typeset all four printed orbital configurations');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q76') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Bonding Q76 must preserve both plus and minus one-half answers');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q80', 'q81', 'q82'].some(n => targetId === `chemistry-chemical-bonding-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four molecular-orbital/charged-species choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q89') {
      assert.equal(sample.stemImages.length, 0, 'Q89 has no stem artwork');
      assert.equal(sample.optionImages.length, 4, 'Q89 has four distinct option structures');
      assert.equal(await page.locator('.ep-opt-img').count(), 4,
        'Q89 must display exactly one hydrogen-bond drawing in each answer card');
    }
    if (['q99', 'q100', 'q114', 'q115'].some(n => targetId === `chemistry-chemical-bonding-ex1-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all four printed ionic answer choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q107') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Q107 must preserve the four distinct oxide subscripts');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (['q2', 'q3', 'q4', 'q5', 'q7', 'q8', 'q9', 'q11', 'q15', 'q16', 'q19', 'q22'].some(n =>
      targetId === `chemistry-chemical-bonding-ex2-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: source-checked charges and orbital species must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q14', 'q21', 'q34', 'q42', 'q43', 'q47', 'q50', 'q59'].some(n => targetId === `chemistry-chemical-bonding-ex2-${n}`)) {
      assert.equal(sample.stemImages.length, 1, `${targetId}: complete two-column matching table belongs in stem`);
      assert.equal(sample.optionImages.length, 0, `${targetId}: code choices are text, not cropped images`);
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 0);
    }
    if (['q23', 'q24', 'q25', 'q26', 'q27', 'q31', 'q32', 'q35'].some(n =>
      targetId === `chemistry-chemical-bonding-ex2-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: four source-checked species/order choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q36', 'q37', 'q39', 'q41', 'q44'].some(n =>
      targetId === `chemistry-chemical-bonding-ex2-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all four printed molecular species must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex2-q38') {
      assert(await page.locator('#epq-body .q .katex').count() >= 1,
        'Q38 hydrated copper sulphate must typeset with five water molecules');
    }
    if (targetId === 'chemistry-chemical-bonding-ex2-q45') {
      assert.equal(sample.stemImages.length, 1, 'Q45 labelled energy curve and prompt belong to the stem');
      assert.equal(sample.optionImages.length, 0, 'Q45 fractional choices must remain text');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Q45 choices B and C must show their distinct half-energy fractions');
    }
    if (['q46', 'q48', 'q49', 'q53', 'q54'].some(n =>
      targetId === `chemistry-chemical-bonding-ex2-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all four source-checked formulas must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q55', 'q57', 'q58', 'q63'].some(n =>
      targetId === `chemistry-chemical-bonding-ex2-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all four restored species/rankings must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex2-q56') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Q56 must display carbonate with its printed 2- charge');
    }
    if (['q54', 'q55', 'q59', 'q60', 'q61', 'q62', 'q64', 'q65'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all four printed charges or orbital species must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q54', 'q57', 'q58', 'q59', 'q61', 'q65'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: printed ions or hybridisation must typeset in the stem`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex3-q66') {
      assert.equal(sample.stemImages.length, 0, 'Q66 Lewis structures are not stem artwork');
      assert.equal(sample.optionImages.length, 4, 'Q66 must assign four printed SO3 drawings');
      assert.equal(new Set(sample.optionImages).size, 4,
        'Q66 must assign one different printed SO3 drawing to each answer');
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 4,
        'Q66 must display all four separately cropped Lewis structures');
    }
    if (['q67', 'q68', 'q69', 'q70', 'q71', 'q72', 'q73', 'q74', 'q75', 'q76', 'q77'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all four printed molecular/ion choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex3-q63') {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        'Q63 all four linearity candidates must retain their formula subscripts');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q44', 'q45', 'q46', 'q47', 'q48', 'q49', 'q50', 'q51', 'q52', 'q53'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: all printed ionic species or orders must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q45', 'q46', 'q49', 'q52'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: source molecular formulae must typeset in the stem`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex3-q35') {
      assert.equal(sample.stemImages.length, 1, 'Q35 full matching columns belong in the stem');
      assert.equal(sample.optionImages.length, 0, 'Q35 code choices remain text-only');
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 0);
    }
    if (['q29', 'q30', 'q31', 'q34', 'q36', 'q38', 'q39', 'q42'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() > 0,
        `${targetId}: restored PDF orbital or molecular notation must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q32', 'q37', 'q39', 'q40', 'q41', 'q42'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: printed molecular symbols must typeset in the stem`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex3-q19') {
      assert.equal(sample.stemImages.length, 0, 'Q19 has no stem diagrams');
      assert.equal(sample.optionImages.length, 4, 'Q19 has four distinct answer structure pairs');
      assert.equal(await page.locator('.ep-opt-img').count(), 4,
        'Each Q19 answer card must display its own full CO2/H2O shape pair');
    }
    if (['q21', 'q25', 'q26', 'q27'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >=
        (targetId.endsWith('q25') ? 2 : 3),
        `${targetId}: molecular ions or formulae must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q22', 'q23'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four monoion charges must typeset`);
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error').count(), 0);
    }
    if (['q1', 'q4', 'q6', 'q8', 'q9', 'q10', 'q11', 'q12', 'q13', 'q14'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        `${targetId}: source-checked orbital and charged-species choices must typeset`);
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q1', 'q2', 'q3', 'q9'].some(n =>
      targetId === `chemistry-chemical-bonding-ex3-${n}`)) {
      assert(await page.locator('#epq-body .q .katex').count() > 0,
        `${targetId}: source-checked ions and sulphate must typeset in the stem`);
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex2-q64') {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        'Q64 must typeset antibonding pi, bonding pi and both 2p orbital subscripts');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex2-q61') {
      assert(await page.locator('#epq-ops .katex').count() >= 12,
        'All four complete orbital rankings must typeset across readable lines');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q30') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Bonding Q30 must render all four printed orbital lists with x/y/z indices');
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q35') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Bonding Q35 List I must render all four xenon formulae');
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q38') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Bonding Q38 must render all four printed compounds and charges');
    }
    if (['q30', 'q35', 'q38'].some(n => targetId === `chemistry-chemical-bonding-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-solutions-ex2-q8') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 8,
        'Solutions II Q8 must retain two distinct fractions in each printed choice');
    }
    if (targetId === 'chemistry-solutions-ex2-q13') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Solutions II Q13 must typeset four mixing-quantity alternatives');
    }
    if (targetId === 'chemistry-solutions-ex2-q20') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 6,
        'Solutions II Q20 must show all three molecules and P1–P3 labels');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Solutions II Q20 must show four distinct ordered choices');
    }
    if (targetId === 'chemistry-solutions-ex2-q24') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 6,
        'Solutions II Q24 must show both KH headers, CO2, HCHO power, CH4 and KH definition');
      assert.equal(await page.locator('#epq-ops .katex').count(), 8,
        'Solutions II Q24 must render both species in each choice');
    }
    if ([8,10,13,20,24].some(n => targetId === `chemistry-solutions-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-solutions-ex1-q39') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 3,
        'Solutions I Q39 must display both printed equalities and three fractions');
    }
    if (targetId === 'chemistry-solutions-ex1-q52') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 1,
        'Solutions I Q52 must display only the printed choice C fraction');
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Solutions I Q52 must show both printed Kf and Kb constants');
    }
    if (targetId === 'chemistry-solutions-ex1-q80') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 1,
        'Solutions I Q80 fourth choice must show 1/3');
    }
    if (targetId === 'chemistry-solutions-ex1-q85') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Solutions I Q85 must show its complete phenol association reaction');
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Solutions I Q85 must show the one-half coefficient');
    }
    if (targetId === 'chemistry-solutions-ex1-q95') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Solutions I Q95 printed choice D must show both separate ratios');
    }
    if (targetId === 'chemistry-solutions-ex1-q99') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Solutions I Q99 must show four distinct alpha-dependent masses');
    }
    if ([39, 52, 80, 85, 95, 99, 109].some(n => targetId === `chemistry-solutions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-solutions-ex1-q31') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 3,
        'Solutions I Q31 must render three distinct source fractions');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Solutions I Q31 must render all four vapour-pressure relations');
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Solutions I Q31 must retain Y_A, both X_A and P_A^0');
    }
    if (targetId === 'chemistry-purification-and-analysis-ex1-q17') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Purification I Q17 must show four complete distinct compounds');
    }
    if (targetId === 'chemistry-purification-and-analysis-ex2-q6') {
      assert.equal(sample.stemImages.length, 0,
        'Purification II Q6 has only answer structures, not stem figures');
      assert.equal(sample.optionImages.length, 4,
        'Purification II Q6 must show one complete structure per answer card');
    }
    if ([7,8].some(n => targetId === `chemistry-purification-and-analysis-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .op').count(), 4,
        'Purification II matching lists must retain four distinct choice rows');
    }
    if (targetId === 'chemistry-d-and-f-block-ex2-q11') {
      assert.equal(await page.locator('#epq-body .q .sqrt').count(), 5,
        'D/F II Q11 must render all five printed magnetic-moment radicals');
    }
    if (targetId === 'chemistry-d-and-f-block-ex2-q12') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'D/F II Q12 must render all four full printed reaction lines');
    }
    if (targetId === 'chemistry-d-and-f-block-ex2-q19') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'D/F II Q19 must show the four complete underlined-atom species');
    }
    if (targetId === 'chemistry-d-and-f-block-ex3-q1') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'D/F III Q1 must render all four distinct four-ion radius orders');
    }
    if (targetId === 'chemistry-d-and-f-block-ex3-q19') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'D/F III Q19 must render four complete source equations');
    }
    if ([11,12,19].some(n => targetId === `chemistry-d-and-f-block-ex2-q${n}`)
        || [1,12,19].some(n => targetId === `chemistry-d-and-f-block-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-d-and-f-block-ex1-q6') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'D/F I Q6 must show the complete reversible dichromate/chromate reaction');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'D/F I Q6 must show all four distinct X/Y reagent choices');
    }
    if (targetId === 'chemistry-d-and-f-block-ex1-q21') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'D/F I Q21 must typeset all four printed oxidation-power orders');
    }
    if (targetId === 'chemistry-d-and-f-block-ex1-q33') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'D/F I Q33 must typeset four distinct gadolinium configurations');
    }
    if ([6,21,33].some(n => targetId === `chemistry-d-and-f-block-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-solutions-ex3-q7') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Solutions III Q7 must display four distinct vapour-pressure formulas');
    }
    if (targetId === 'chemistry-solutions-ex3-q33') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 2,
        'Solutions III Q33 must show both stacked printed fractions');
    }
    if (targetId === 'chemistry-solutions-ex3-q40') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Solutions III Q40 must show all four distinct alpha expressions');
    }
    if (targetId === 'chemistry-solutions-ex3-q54') {
      assert.equal(sample.stemImages.length, 1,
        'Solutions III Q54 must show one complete graph with both axis labels');
      assert.equal(sample.optionImages.length, 0,
        'Solutions III Q54 graph must not appear inside choice A');
    }
    if (targetId === 'chemistry-solutions-ex3-q60') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 2,
        'Solutions III Q60 must render both differentiated and enthalpy fractions');
    }
    if ([7,33,40,54,60].some(n => targetId === `chemistry-solutions-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-solutions-ex1-q30') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Solutions I Q30 must display both pure-component vapour pressures');
    }
    if (targetId === 'chemistry-solutions-ex1-q5') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Solutions I Q5 complete glycerine formula must typeset');
    }
    if (targetId === 'chemistry-solutions-ex1-q13') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 1,
        'Solutions I Q13 must show exactly the printed 8/15 fraction');
    }
    if (targetId === 'chemistry-solutions-ex1-q14') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Solutions I Q14 must typeset benzene and toluene formulas');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Solutions I Q14 must show four distinct printed fractions');
    }
    if (targetId === 'chemistry-redox-reactions-ex3-q23') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Redox III Q23 must typeset charged perchlorate in both assertion and reason');
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex3-q18') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Redox III Q18 must render all four source matching-list processes');
      assert.equal(await page.locator('#epq-ops .katex .mrel').count(), 16,
        'Redox III Q18 must display four real math arrows in each option');
    }
    if (targetId === 'chemistry-redox-reactions-ex3-q19') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Redox III Q19 must render all four reaction lines');
      assert.equal(await page.locator('#epq-ops .katex .mrel').count(), 16,
        'Redox III Q19 must display four real math arrows in each option');
    }
    if (targetId === 'chemistry-redox-reactions-ex3-q10') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Redox III Q10 printed z/2 must typeset as a fraction');
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Redox III Q10 charged equation must typeset');
    }
    if (targetId === 'chemistry-redox-reactions-ex3-q11') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 5,
        'Redox III Q11 must typeset H2O2 in the stem and all four half reactions');
    }
    if (Array.from({length: 11}, (_, i) => i+1).some(n =>
      targetId === `chemistry-redox-reactions-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex2-q11') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Redox II Q11 must display both printed reaction lines and all ionic charges');
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Redox II Q11 product coefficient c/2 must be a rendered fraction');
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex2-q5') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Redox II Q5 must show all four printed disproportionation reactions');
      assert.equal(await page.locator('#epq-body .q .x-arrow').count(), 1,
        'Redox II Q5 heating arrow must keep the delta above it');
    }
    if (targetId === 'chemistry-redox-reactions-ex2-q7') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Redox II Q7 must show four printed equivalent-weight fractions');
    }
    if ([3, 9, 10].some(n => targetId === `chemistry-redox-reactions-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four printed chemical choices must typeset`);
    }
    if (Array.from({length: 10}, (_, i) => i+1).some(n =>
      targetId === `chemistry-redox-reactions-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q80') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Redox I Q80 must show the full dichromate equation with five coefficient symbols');
      assert.equal(await page.locator('#epq-ops .op').count(), 4,
        'Redox I Q80 must show all four printed five-coefficient rows');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q88') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Redox I Q88 must render all four charged-electron choices');
    }
    if (Array.from({length: 10}, (_, i) => i+80).some(n =>
      targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q68') {
      assert.equal(await page.locator('#epq-ops .x-arrow').count(), 1,
        'Redox I Q68 choice C must retain dilution above and Water below its arrow');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q70') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Redox I Q70 choices C/D each require a one-half molecule');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q79') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Redox I Q79 must show all four complete charged half-reactions');
    }
    if (Array.from({length: 13}, (_, i) => i+67).some(n =>
      targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q53') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Redox I Q53 must render both printed negative charges and the electron');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Redox I Q53 must render the four n1/n2 choices');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q54') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Redox I Q54 must render the complete printed charged ferricyanide reaction');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q61') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Redox I Q61 must render four printed fractions, including 3/5 in D');
    }
    if ([62, 63, 65, 66].some(n => targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four printed reactions must typeset`);
    }
    if (Array.from({length: 14}, (_, i) => i+53).some(n =>
      targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q43') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Redox I Q43 must show four complete printed peroxide reactions');
    }
    if ([48, 49].some(n => targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 3,
        `${targetId}: all three printed equivalent-weight fractions must typeset`);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q50') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Redox I Q50 must show ionic thiosulphate reaction and sodium thiosulphate');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q52') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Redox I Q52 must show potassium bromate and charged bromate-to-bromide equation');
    }
    if ([38, 40, 41, 42, 43, 46, 47, 48, 49, 50, 51, 52].some(n =>
      targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q22') {
      assert.equal(sample.stemImages.length, 1,
        'Redox I Q22 must display both source-aligned matching lists as one stem crop');
      assert.equal(sample.optionImages.length, 0, 'Q22 printed code rows remain text choices');
      const image = page.locator('#epq-body img[data-ref*="redox-reactions-ex1-Q22_fig1.png"]');
      assert.equal(await image.count(), 1);
      assert(await image.evaluate(img => img.naturalWidth >= 840 && img.naturalHeight >= 395),
        'Q22 complete source-PDF matching lists and A–D code header must display');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q24') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Redox I Q24 must show both printed bromine and bromate species');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q29') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Redox I Q29 must show the distinct minus-one-third and plus-two-thirds fractions');
    }
    if ([19, 20, 21, 23, 24, 27, 29, 30, 32, 33, 34, 35, 36].some(n =>
      targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q5') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 5,
        'Redox I Q5 must show all five printed carbon compounds');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q8') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 5,
        'Redox I Q8 must show four formulae and the printed minus-one-half fraction');
    }
    if (targetId === 'chemistry-redox-reactions-ex1-q18') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Redox I Q18 must show four fully charged printed species');
    }
    if ([5, 8, 18].some(n => targetId === `chemistry-redox-reactions-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex3-q26') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole III Q26 must render Avogadro constant with inverse-mole unit');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Mole III Q26 must render all four printed scientific options');
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex3-q13') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 3,
        'Mole III Q13 must render the three printed organic formulae');
    }
    if (targetId === 'chemistry-mole-concept-ex3-q15') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Mole III Q15 must render three H2 references and full Na/water reaction');
    }
    if ([17, 22].some(n => targetId === `chemistry-mole-concept-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four printed scientific choices must typeset`);
    }
    if (targetId === 'chemistry-mole-concept-ex3-q23') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole III Q23 must render complete lead-chloride reaction');
    }
    if ([13, 15, 17, 22, 23].some(n => targetId === `chemistry-mole-concept-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex3-q2') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Mole III Q2 must display four printed B/A compound formulae');
    }
    if ([5, 6].some(n => targetId === `chemistry-mole-concept-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four printed oxide/organic formula choices must typeset`);
    }
    if (targetId === 'chemistry-mole-concept-ex3-q10') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Mole III Q10 must show both iodoform and its complete reaction');
    }
    if (targetId === 'chemistry-mole-concept-ex3-q12') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole III Q12 magnesium-phosphate formula must typeset');
    }
    if ([2, 5, 6, 10, 12].some(n => targetId === `chemistry-mole-concept-ex3-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex2-q23') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole II Q23 must typeset density units with negative-one exponent');
      assert.equal(await page.locator('#epq-ops .katex').count(), 1,
        'Mole II Q23 must typeset the printed 5375 x 10^-3 choice');
    }
    if (targetId === 'chemistry-mole-concept-ex2-q24') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Mole II Q24 must render its complete 1200 K reaction arrow');
    }
    if ([23, 24].some(n => targetId === `chemistry-mole-concept-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex2-q13') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole II Q13 must typeset the printed gas-constant units');
    }
    if (targetId === 'chemistry-mole-concept-ex2-q21') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Mole II Q21 must render the calcium carbonate formula and full neutralisation reaction');
    }
    if (targetId === 'chemistry-mole-concept-ex2-q22') {
      assert.equal(sample.stemImages.length, 1,
        'Mole II Q22 matching columns and instructions must be one stem figure');
      assert.equal(sample.optionImages.length, 0, 'Q22 printed matching codes are text choices');
      const image = page.locator('#epq-body img[data-ref*="mole-concept-ex2-Q22_fig1.png"]');
      assert.equal(await image.count(), 1);
      assert(await image.evaluate(img => img.naturalWidth >= 950 && img.naturalHeight >= 750),
        'Q22 must display the complete source-PDF matching stem crop');
    }
    if ([13, 18, 19, 21, 22].some(n => targetId === `chemistry-mole-concept-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex2-q6') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 3,
        'Mole II Q6 must render Avogadro number and both powers with units');
    }
    if (targetId === 'chemistry-mole-concept-ex2-q9') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Mole II Q9 must retain four printed X/Y subscript occurrences');
    }
    if (targetId === 'chemistry-mole-concept-ex2-q10') {
      assert(await page.locator('#epq-body .q .katex').count() >= 8,
        'Mole II Q10 must show both complete acid dehydration reactions');
      assert(!((await page.locator('#epq-body .q').innerText()).includes(String.raw`\n`)),
        'Mole II Q10 must display line breaks, not literal escaped newline text');
    }
    if (targetId === 'chemistry-mole-concept-ex2-q11') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 1,
        'Mole II Q11 option D must render its printed negative-three exponent');
    }
    if ([1, 6, 9, 10, 11, 12].some(n => targetId === `chemistry-mole-concept-ex2-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q61') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 2,
        'Mole I Q61 must retain both X2 subscripts');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q62') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole I Q62 must show its complete ethylene-polymerization equation');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Mole I Q62 must show the two printed fraction choices');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q63') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 3,
        'Mole I Q63 must retain all three printed compound formulae');
    }
    if ([61, 62, 63].some(n => targetId === `chemistry-mole-concept-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if ([45, 50, 51].some(n => targetId === `chemistry-mole-concept-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        `${targetId}: all four printed empirical/molecular formulae must typeset`);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q56') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Mole I Q56 must typeset the complete reaction and three species');
    }
    if ([45, 50, 51, 56].some(n => targetId === `chemistry-mole-concept-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q34') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Mole I Q34 must show the printed 3/2 oxygen coefficient');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q35') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Mole I Q35 must retain its reaction coefficient');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 5,
        'Mole I Q35 must retain each printed 3/2 and 7/2 answer coefficient');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q39') {
      assert(await page.locator('#epq-body .q .katex').count() >= 4,
        'Mole I Q39 must typeset both reagents, product and reaction');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q42') {
      assert(await page.locator('#epq-body .q .katex').count() >= 4,
        'Mole I Q42 must typeset the amount, reagents and reaction');
    }
    if ([34, 35, 36, 37, 39, 42, 43].some(n => targetId === `chemistry-mole-concept-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0,
        `${targetId}: source-checked math must render in Practice`);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q17') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Mole I Q17 must typeset all four printed exponent choices');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q21') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 0,
        'Mole I Q21 must not repeat a displaced numerator in its stem');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q22') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole I Q22 must typeset the carbon-12 isotope stack');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q23') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 3,
        'Mole I Q23 must render the displaced 10^26 exponent in choice A');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q29') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 1,
        'Mole I Q29 fraction must belong to choice D, not B');
    }
    if ([17, 21, 22, 23, 25, 26, 27, 29, 32].some(n => targetId === `chemistry-mole-concept-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q8') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 1,
        'Mole I Q8 must typeset the printed (CO) subscript x');
    }
    if (targetId === 'chemistry-mole-concept-ex1-q12') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 3,
        'Mole I Q12 must retain the three printed ratio answer choices');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q13') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 0,
        'Mole I Q13 must not leak extracted numerator debris into the stem');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 3);
    }
    if (targetId === 'chemistry-mole-concept-ex1-q15') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Mole I Q15 must render both Avogadro-constant fractions');
    }
    if ([8, 12, 13, 15].some(n => targetId === `chemistry-mole-concept-ex1-q${n}`)) {
      assert.equal(await page.locator('#epq-body .ep-math-raw, #epq-body .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q31') {
      assert.equal(sample.stemImages.length, 1, 'Q31 two-column matching table belongs to the stem');
      assert.equal(sample.optionImages.length, 0, 'Q31 printed matching codes are text answers');
      const tableImage = page.locator('#epq-body img[data-ref*="Q31_fig1.png"]');
      assert.equal(await tableImage.count(), 1);
      assert(await tableImage.evaluate(image => image.naturalWidth >= 900 && image.naturalHeight >= 700),
        'Q31 stem figure must be the complete two-column source crop');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q33') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 3,
        'Q33 must typeset both KMnO4 mentions and the oxalic-acid formula');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q21') {
      assert.equal(sample.stemImages.length, 0, 'Q21 energy profiles belong to answer choices');
      assert.equal(sample.optionImages.length, 4, 'Q21 has four complete printed energy profiles');
      assert.equal(new Set(sample.optionImages).size, 4);
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 4);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q24') {
      assert(await page.locator('#epq-body .q .katex .mtable').count() > 0,
        'Q24 four-row kinetic data table must render as a table');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q27') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Q27 must display the printed 1/16 concentration fraction');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q8') {
      assert(await page.locator('#epq-ops .mfrac').count() >= 8,
        'Q8 four distinct pressure fractions and four time denominators must render');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q10') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Q10 must show both printed first-order logarithm ratios');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q6') {
      assert.equal(sample.stemImages.length, 1, 'Kinetics III Q6 has a complete printed data table in its stem');
      assert.equal(sample.optionImages.length, 0, 'Q6 rate-law answers are text');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Q6 must typeset all four printed reaction rate-law choices');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex3-q7') {
      assert(await page.locator('#epq-body .q .katex').count() >= 3,
        'Q7 must typeset the printed reversible and rate-determining mechanism steps');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q29') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Q29 stem must show the printed average formation-rate fraction');
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Q29 must show the four distinct printed disappearance-rate fractions');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q30') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Q30 must typeset all four distinct rate-law exponents');
    }
    if (['q27', 'q29', 'q30'].some(n => targetId === `chemistry-chemical-kinetics-ex2-${n}`)) {
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q21') {
      assert.equal(sample.stemImages.length, 1, 'Q21 needs the complete printed horizontal-line graph in the stem');
      assert.equal(sample.optionImages.length, 0, 'Q21 choices describe graph axes in text');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (['q20', 'q24', 'q26'].some(n => targetId === `chemistry-chemical-kinetics-ex2-${n}`)) {
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0,
        `${targetId}: Arrhenius/stoichiometric rates must typeset without raw TeX`);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q20' || targetId === 'chemistry-chemical-kinetics-ex2-q24') {
      assert(await page.locator('#epq-body .q .mfrac').count() >= 1,
        `${targetId}: printed Arrhenius plot has 1/T on its horizontal axis`);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q12') {
      assert(await page.locator('#epq-ops .mfrac').count() >= 3,
        'Kinetics II Q12 printed formation/consumption rates need complete fractions');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q19') {
      assert.equal(sample.stemImages.length, 0, 'Q19 energy profiles are four answer choices');
      assert.equal(sample.optionImages.length, 4, 'Q19 must show four complete source curves');
      assert.equal(new Set(sample.optionImages).size, 4);
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 4);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q1') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Kinetics II Q1 must display the printed ratio and reciprocal plotting choices');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q7') {
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0,
        'Q7 must typeset all three printed mechanism steps');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex2-q9') {
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0,
        'Q9 printed half-life comparison must retain [A] initial subscripts');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q97') {
      assert.equal(sample.stemImages.length, 0, 'Q97 graphs are answer choices, not stem diagrams');
      assert.equal(sample.optionImages.length, 4, 'Q97 must show all four printed Arrhenius plots');
      assert.equal(new Set(sample.optionImages).size, 4);
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 4);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q99') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 4,
        'Q99 must show four separate complete activation-energy fractions');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (['q84', 'q85', 'q86', 'q87', 'q93'].some(n =>
      targetId === `chemistry-chemical-kinetics-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0,
        `${targetId}: source Arrhenius formulae or decomposition reactions must typeset`);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q84') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 2,
        'Q84 must show 1/T and log(1/T), not bare 1 or scrambled text');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q93') {
      assert.equal(await page.locator('#epq-body .q .mfrac').count(), 1,
        'Q93 second decomposition equation must retain the one-half oxygen coefficient');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q69') {
      assert.equal(await page.locator('#epq-ops .mfrac').count(), 7,
        'Q69 must display its four leading fractions and three log arguments');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q74') {
      assert(await page.locator('#epq-ops .katex').count() >= 4,
        'Q74 must typeset completion and half-life relations');
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q78') {
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0,
        'Q78 must typeset both printed oxidation reactions');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q61') {
      assert.equal(sample.stemImages.length, 1, 'Q61 labelled half-life graph belongs to the stem');
      assert.equal(sample.optionImages.length, 0, 'Q61 answer choices are text');
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q65') {
      assert.equal(sample.stemImages.length, 0, 'Q65 graphs belong to answers, not the stem');
      assert.equal(sample.optionImages.length, 3, 'Q65 has three separate printed graph choices');
      assert.equal(new Set(sample.optionImages).size, 3, 'Q65 must not repeat the same graph');
      assert.equal(await page.locator('#epq-ops .ep-opt-img').count(), 3);
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q66') {
      assert.equal(await page.locator('#epq-body .q .katex-error, #epq-body .q .ep-math-raw').count(), 0,
        'Q66 pressure and half-life table must render without raw TeX');
      assert.equal(await page.locator('#epq-body .q .katex .mtable').count() > 0, true,
        'Q66 must render the source three-column pressure table');
    }
    if (targetId === 'chemistry-chemical-kinetics-ex1-q68') {
      assert.equal(await page.locator('#epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0,
        'Q68 second-order constant units must typeset');
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q16') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 4,
        'Bonding Q16 must typeset all four labelled species and charges');
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q23') {
      assert.equal(await page.locator('#epq-ops .katex').count(), 13,
        'Bonding Q23 options must keep each charged carbonate, chlorate and sulfite');
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q24') {
      assert.equal(await page.locator('#epq-body .q .katex').count(), 3,
        'Bonding Q24 must typeset three distinct chlorine oxyanions');
    }
    if (['q16', 'q23', 'q24'].some(n => targetId === `chemistry-chemical-bonding-ex1-${n}`)) {
      assert.equal(await page.locator('#epq-body .q .ep-math-raw, #epq-body .q .katex-error, #epq-ops .ep-math-raw, #epq-ops .katex-error').count(), 0);
    }
    if (targetId === 'chemistry-chemical-bonding-ex1-q14') {
      assert.equal(sample.stemImages.length, 1,
        'Bonding Q14 numbered compound and C2–C3 bond belong in the question stem');
      assert.equal(sample.optionImages.length, 0,
        'Q14 answer A is a text hybridisation choice, not the molecular diagram');
      assert.equal(await page.locator('#epq-ops .katex').count(), 4,
        'Q14 four printed hybridisation choices must typeset');
    }
    if (targetId === 'chemistry-haloalkanes-and-haloarenes-ex1-q16') {
      assert.equal(sample.stemImages.length, 3, 'Q16 must show all three compound diagrams in the stem');
      assert.equal(sample.optionImages.length, 0, 'Q16 answer rankings must not contain compound diagrams');
      const labels = await page.locator('.ep-figs figure figcaption b').allTextContents();
      assert.deepEqual(labels, ['(b)', '(c)', '(d)'], 'Q16 figure captions must match PDF compounds');
    }
    await page.waitForFunction(names => names.every(ref => {
      const image = [...document.querySelectorAll('img[data-ref]')].find(x => x.getAttribute('data-ref') === ref);
      return image && image.complete && image.naturalWidth > 0
        && !image.closest('.ep-load') && getComputedStyle(image).opacity !== '0';
    }), sample.images, { timeout: 30000 });
    if (targetId) {
      // A late Practice repaint can replace the loaded image after the first
      // check; give that paint a frame and verify the final attached element.
      await page.waitForTimeout(200);
      await page.waitForFunction(names => names.every(ref => {
        const image = [...document.querySelectorAll('img[data-ref]')].find(x => x.getAttribute('data-ref') === ref);
        return image && image.isConnected && image.complete && image.naturalWidth > 0
          && !image.closest('.ep-load') && Number(getComputedStyle(image).opacity) >= 0.99;
      }), sample.images, { timeout: 30000 });
      const shot = path.join(root, '.cache/pdf-browser', `${targetId}.png`);
      fs.mkdirSync(path.dirname(shot), { recursive: true });
      await page.screenshot({ path: shot, fullPage: true });
      console.log(`Saved live Practice screenshot for source comparison: ${shot}`);
    }
    console.log(`PASS Practice UI: ${sample.id} displays ${sample.images.length} ${withOptionImage ? 'answer-choice' : 'stem'} figure(s)`);
  };
  for (let n = 1; n <= 65; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-some-basic-concepts-of-chemistry'), false,
      `chemistry-mole-concept-ex1-q${n}`);
  for (let n = 1; n <= 24; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-some-basic-concepts-of-chemistry'), false,
      `chemistry-mole-concept-ex2-q${n}`);
  for (let n = 1; n <= 27; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-some-basic-concepts-of-chemistry'), false,
      `chemistry-mole-concept-ex3-q${n}`);
  for (let n = 1; n <= 109; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-solutions'), false,
      `chemistry-solutions-ex1-q${n}`);
  for (let n = 1; n <= 25; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-solutions'), false,
      `chemistry-solutions-ex2-q${n}`);
  for (let n = 1; n <= 65; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-solutions'), false,
      `chemistry-solutions-ex3-q${n}`);
  for (let n = 1; n <= 40; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-d-and-f-block-elements'), false,
      `chemistry-d-and-f-block-ex1-q${n}`);
  for (let n = 1; n <= 27; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-d-and-f-block-elements'), false,
      `chemistry-d-and-f-block-ex2-q${n}`);
  for (let n = 1; n <= 33; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-d-and-f-block-elements'), false,
      `chemistry-d-and-f-block-ex3-q${n}`);
  for (let n = 1; n <= 22; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-purification-and-characterisation'), false,
      `chemistry-purification-and-analysis-ex1-q${n}`);
  for (let n = 1; n <= 8; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-purification-and-characterisation'), n === 6,
      `chemistry-purification-and-analysis-ex2-q${n}`);
  for (let n = 1; n <= 3; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-purification-and-characterisation'), false,
      `chemistry-purification-and-analysis-ex3-q${n}`);
  for (let n = 1; n <= 89; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-electrochemistry-and-redox-reactions'), false,
      `chemistry-redox-reactions-ex1-q${n}`);
  for (let n = 1; n <= 12; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-electrochemistry-and-redox-reactions'), false,
      `chemistry-redox-reactions-ex2-q${n}`);
  for (let n = 1; n <= 23; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-electrochemistry-and-redox-reactions'), false,
      `chemistry-redox-reactions-ex3-q${n}`);
  await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-kinetics'), false);
  for (let n = 1; n <= 103; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-kinetics'), false,
      `chemistry-chemical-kinetics-ex1-q${n}`);
  for (let n = 1; n <= 30; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-kinetics'), false,
      `chemistry-chemical-kinetics-ex2-q${n}`);
  for (let n = 1; n <= 35; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-kinetics'), false,
      `chemistry-chemical-kinetics-ex3-q${n}`);
  await renderExample(expected.find(ch => ch.slug === 'chemistry-general-organic-chemistry'), true);
  await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-bonding'), false,
    'chemistry-chemical-bonding-ex1-q14');
  for (const n of [16, 23, 24, 30, 35, 38, 74, 76, 80, 81, 82, 99, 100, 107, 114, 115])
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-bonding'), false,
      `chemistry-chemical-bonding-ex1-q${n}`);
  await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-bonding'), true,
    'chemistry-chemical-bonding-ex1-q89');
  for (const n of [2, 3, 4, 5, 7, 8, 9, 11, 14, 15, 16, 19, 21, 22,
                   23, 24, 25, 26, 27, 31, 32, 34, 35,
                   36, 37, 38, 39, 41, 42, 43, 44,
                   45, 46, 47, 48, 49, 50, 53, 54,
                   55, 56, 57, 58, 59, 60, 61, 63, 64])
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-bonding'), false,
      `chemistry-chemical-bonding-ex2-q${n}`);
  for (let n = 1; n <= 77; n++)
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-bonding'), n === 19,
      `chemistry-chemical-bonding-ex3-q${n}`);
  await renderExample(expected.find(ch => ch.slug === 'chemistry-haloalkanes-and-haloarenes'), false,
    'chemistry-haloalkanes-and-haloarenes-ex1-q16');
  await renderExample(expected.find(ch => ch.slug === 'chemistry-oxygen-containing-compounds'), true,
    'chemistry-alcohols-phenols-and-ethers-ex3-q15');
  await renderExample(expected.find(ch => ch.slug === 'chemistry-general-organic-chemistry'), false,
    'chemistry-reaction-mechanism-ex2-q18');
  for (const id of ['chemistry-ionic-equilibrium-ex1-q25', 'chemistry-ionic-equilibrium-ex1-q30',
                    'chemistry-ionic-equilibrium-ex1-q32', 'chemistry-ionic-equilibrium-ex1-q38',
                    'chemistry-ionic-equilibrium-ex1-q44', 'chemistry-ionic-equilibrium-ex1-q56',
                    'chemistry-ionic-equilibrium-ex1-q58', 'chemistry-ionic-equilibrium-ex1-q66',
                    'chemistry-ionic-equilibrium-ex1-q76', 'chemistry-ionic-equilibrium-ex1-q78',
                    'chemistry-ionic-equilibrium-ex1-q87', 'chemistry-ionic-equilibrium-ex1-q95',
                    'chemistry-ionic-equilibrium-ex1-q97', 'chemistry-ionic-equilibrium-ex1-q99',
                    'chemistry-ionic-equilibrium-ex1-q105', 'chemistry-ionic-equilibrium-ex1-q113',
                    'chemistry-ionic-equilibrium-ex1-q114', 'chemistry-ionic-equilibrium-ex1-q116',
                    'chemistry-ionic-equilibrium-ex1-q117', 'chemistry-ionic-equilibrium-ex1-q118',
                    'chemistry-ionic-equilibrium-ex1-q126', 'chemistry-ionic-equilibrium-ex1-q130',
                    'chemistry-ionic-equilibrium-ex1-q136', 'chemistry-ionic-equilibrium-ex1-q138',
                    'chemistry-ionic-equilibrium-ex1-q140', 'chemistry-ionic-equilibrium-ex2-q6',
                    'chemistry-ionic-equilibrium-ex2-q8', 'chemistry-ionic-equilibrium-ex2-q9',
                    'chemistry-ionic-equilibrium-ex2-q10', 'chemistry-ionic-equilibrium-ex2-q15',
                    'chemistry-ionic-equilibrium-ex2-q20', 'chemistry-ionic-equilibrium-ex2-q24',
                    'chemistry-ionic-equilibrium-ex2-q27', 'chemistry-ionic-equilibrium-ex3-q8',
                    'chemistry-ionic-equilibrium-ex3-q11', 'chemistry-ionic-equilibrium-ex3-q12',
                    'chemistry-ionic-equilibrium-ex3-q14', 'chemistry-ionic-equilibrium-ex3-q17',
                    'chemistry-ionic-equilibrium-ex3-q23', 'chemistry-ionic-equilibrium-ex3-q30',
                    'chemistry-ionic-equilibrium-ex3-q32', 'chemistry-ionic-equilibrium-ex3-q35',
                    'chemistry-ionic-equilibrium-ex3-q42', 'chemistry-ionic-equilibrium-ex3-q49',
                    'chemistry-ionic-equilibrium-ex3-q51', 'chemistry-ionic-equilibrium-ex3-q52',
                    'chemistry-ionic-equilibrium-ex3-q53'])
    await renderExample(expected.find(ch => ch.slug === 'chemistry-chemical-and-ionic-equilibrium'), false, id);
  await context.close();
} finally {
  await browser.close();
}
console.log('PASS live browser acceptance (PDF text/crop source-proofreading remains separate)');
}

main().catch(error => {
  console.error(error);
  // GitHub's check-run annotations remain accessible when its archived job logs
  // are unavailable, so preserve the failing assertion without hiding the exit.
  const message = String(error?.message || error).replace(/\s+/g, ' ').slice(0, 1200);
  console.log(`::error title=Live PDF browser audit failed::${message}`);
  process.exitCode = 1;
});
