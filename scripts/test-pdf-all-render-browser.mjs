#!/usr/bin/env node
// Render EVERY published PDF Practice question in the deployed app at desktop
// and mobile sizes. This detects missing/incorrect DOM placement, broken images,
// math renderer errors and obvious clipping; it does NOT prove PDF fidelity.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';

const root = path.resolve(import.meta.dirname, '..');
const { chromium } = createRequire(path.join(root, '.cache/pdf-browser/entry.cjs'))('playwright-core');
const origin = new URL(process.env.SITE_ORIGIN || 'https://edupulse.cc.cd').origin;
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'data/pdf-site-manifest.json')));
const chapters = Object.entries(manifest.chapters).map(([slug, entries]) => {
  const banks = entries.map(entry => JSON.parse(fs.readFileSync(path.join(root, 'data', entry.file))));
  return { slug, subject: banks[0].subject, chapter: banks[0].chapter,
    questions: banks.flatMap(bank => bank.questions.map(q => ({ id: q.id, q: q.q,
      o: q.o, images: q.img, choices: q.optionImages, labels: q.figureLabels || [] }))) };
});
assert.equal(chapters.length, 17);
for (const file of ['index.html', 'Js/core.js']) {
  const response = await fetch(`${origin}/${file}`, { signal: AbortSignal.timeout(60000) });
  assert.equal(response.status, 200, `${file}: HTTP ${response.status}`);
  assert.deepEqual(Buffer.from(await response.arrayBuffer()), fs.readFileSync(path.join(root, file)),
    `The public ${file} is not the audited checkout`);
}

const browser = await chromium.launch({ headless: true,
  ...(process.env.CHROMIUM_EXECUTABLE ? { executablePath: process.env.CHROMIUM_EXECUTABLE,
    args: ['--no-sandbox', '--disable-dev-shm-usage'] } : {}) });
const report = { origin, corpus: 2642, viewports: [], inspected: 0, errors: [], warnings: [] };
try {
  for (const viewport of [{ width: 1280, height: 900 }, { width: 390, height: 844 }]) {
    const context = await browser.newContext({ viewport,
      extraHTTPHeaders: { 'Cache-Control': 'no-cache' } });
    const page = await context.newPage();
    const response = await page.goto(`${origin}/index.html?pdf-audit=${Date.now()}`,
      { waitUntil: 'domcontentloaded', timeout: 90000 });
    assert.equal(response.status(), 200);
    const sha = bytes => createHash('sha256').update(bytes).digest('hex');
    assert.equal(sha(await response.body()), sha(fs.readFileSync(path.join(root, 'index.html'))),
      'Chromium navigated to outdated index.html, despite the Node asset check');
    await page.waitForFunction(() => typeof loadChapterRaw === 'function' && typeof renderPracticeQuiz === 'function');
    assert.equal(await page.evaluate(() => typeof window.katex?.renderToString), 'function',
      'Locally hosted KaTeX is required to display PDF equations on Practice');
    let checked = 0;
    for (const ch of chapters) {
      const count = await page.evaluate(async ({ subject, chapter, ids }) => {
        const raw = await loadChapterRaw(subject, chapter);
        const pdf = normalizeQuestions(raw, subject, chapter).filter(q => q.source.startsWith('allen-pdf-'));
        window.__allPdfReviewQuestions = pdf;
        return { count: pdf.length, ids: pdf.map(q => q.id) };
      }, { subject: ch.subject, chapter: ch.chapter });
      assert.equal(count.count, ch.questions.length, `${ch.slug} question count mismatch`);
      assert.deepEqual(count.ids, ch.questions.map(q => q.id), `${ch.slug} question order mismatch`);
      for (let offset = 0; offset < ch.questions.length; offset += 30) {
        const expected = ch.questions.slice(offset, offset + 30);
        const issues = await page.evaluate(({ start, expected, subject, chapter }) => {
          const problems = [];
          const qs = window.__allPdfReviewQuestions;
          Object.assign(quizState, { mode: 'practice', subject, chapter, title: `${subject} — ${chapter}`,
            questions: qs, userAnswers: {}, eliminatedOptions: {}, marked: {}, bookmarked: {},
            skippedQuestions: {}, questionTimes: {}, wrongReasons: {}, infinite: null,
            questionStartTimer: Date.now() });
          for (let n = 0; n < expected.length; n++) {
            const item = expected[n], q = qs[start + n];
            try {
              quizState.currentIndex = start + n;
              renderPracticeQuiz();
              // The current public Practice renderer mounts its #epq canvas
              // directly in the modal (the legacy implementation used .quiz-session-layout).
              const root = document.querySelector('#epq[data-m="practice"], .quiz-session-layout');
              const modal = root || document.getElementById('modalContentSlot');
              const stem = modal?.querySelector('#epq-body .q, .quiz-stem');
              const choices = [...(modal?.querySelectorAll('#epq-ops .op, .select-none button[role="radio"]') || [])];
              if (!root || !stem || choices.length !== 4) {
                problems.push(`${item.id}: stem/session/four answers not rendered; epq=${!!document.querySelector('#epq')}, root=${!!root}, stem=${!!stem}, choices=${choices.length}`); continue;
              }
              if (q.id !== item.id || q.question !== item.q.trim()
                  || JSON.stringify(q.options) !== JSON.stringify(item.o.map(x => x.trim())))
                problems.push(`${item.id}: displayed question/answers do not match published bank`);
              const stemRefs = [...modal.querySelectorAll('.ep-figs img[data-ref]')].map(el => el.dataset.ref);
              const optionRefs = choices.map(button => [...button.querySelectorAll('img.ep-opt-img[data-ref]')]
                .map(el => el.dataset.ref));
              if (JSON.stringify(stemRefs) !== JSON.stringify(item.images)
                  || JSON.stringify(optionRefs) !== JSON.stringify(item.choices))
                problems.push(`${item.id}: figure assigned to wrong stem/answer slot: ${JSON.stringify({stemRefs, optionRefs})}`);
              const labels = [...modal.querySelectorAll('.ep-figs figcaption b')].map(el => el.textContent.trim());
              if (JSON.stringify(labels) !== JSON.stringify(item.labels))
                problems.push(`${item.id}: source diagram label mismatch: ${JSON.stringify(labels)}`);
              if (modal.querySelector('.katex-error, .ep-math-raw, .ep-miss, .ep-opt-miss'))
                problems.push(`${item.id}: visible math fallback/error or missing-image error`);
              // Scroll vertically is intentional; losing text horizontally is not.
              const panel = stem.closest('#epq-body, .select-none');
              if (panel && panel.scrollWidth > panel.clientWidth + 8)
                problems.push(`${item.id}: question panel overflows horizontally by ${panel.scrollWidth - panel.clientWidth}px`);
              for (const el of [stem, ...choices]) if (el.scrollWidth > el.clientWidth + 12)
                problems.push(`${item.id}: ${el === stem ? 'stem' : 'answer'} content overflows horizontally`);
            } catch (err) { problems.push(`${item.id}: render threw ${String(err).slice(0, 200)}`); }
          }
          return problems;
        }, { start: offset, expected, subject: ch.subject, chapter: ch.chapter });
        report.errors.push(...issues.map(message => ({ viewport: `${viewport.width}x${viewport.height}`, message })));
        checked += expected.length;
      }
      console.log(`Rendered ${ch.slug}: ${ch.questions.length} PDF questions at ${viewport.width}px`);
    }
    report.viewports.push({ width: viewport.width, height: viewport.height, rendered: checked });
    report.inspected += checked;
    await context.close();
  }
} finally { await browser.close(); }
const dest = path.join(root, '.cache/pdf-browser/pdf-all-render-audit.json');
fs.mkdirSync(path.dirname(dest), { recursive: true });
fs.writeFileSync(dest, JSON.stringify(report, null, 2) + '\n');
console.log(`PASS render coverage: ${report.inspected} on-screen renders from ${chapters.length} chapters (${report.viewports.map(v => v.width + 'px: ' + v.rendered).join(', ')})`);
for (const issue of report.errors.slice(0, 30)) console.log(`::error title=PDF live render issue::${issue.viewport} ${issue.message}`);
console.log(`Live render issues: ${report.errors.length}; report: ${dest}`);
assert.equal(report.inspected, 5284);
assert.equal(report.errors.length, 0, `${report.errors.length} live rendering or figure-placement errors`);
