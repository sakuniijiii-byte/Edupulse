#!/usr/bin/env node
// Browser-loader contract without a live server: the HTML must load all PDF
// questions, including image-only answer choices, even with stale GitHub data.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const loader = html.slice(html.indexOf('const FILE_OVERRIDES = {};'), html.indexOf('async function fetchDataFile('));
const start = html.indexOf('const EP_BANK_ISSUES = [];');
const normalizer = html.slice(start, html.indexOf('// ---- Figure images', start));
assert(loader.includes('async function loadRawBySlug(') && normalizer.includes('function normalizeQuestions('));
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'data/pdf-site-manifest.json')));
const names = fs.readdirSync(path.join(root, 'data')).filter(n => n.endsWith('.json'));
const localCatalog = JSON.parse(fs.readFileSync(path.join(root, 'data/practice-bank-index.json')));

for (const mode of ['site', 'complete', 'stale', 'unavailable']) {
  const cache = new Map();
  const toasts = [];
  let githubRequests = 0, missingOptionalProbes = 0;
  const fetchFile = async name => {
    if (/-(recommended|miniqbank)\.json$/.test(name) && !localCatalog.files.includes(name)) missingOptionalProbes++;
    const file = path.join(root, 'data', name);
    return fs.existsSync(file) ? { json: async () => JSON.parse(fs.readFileSync(file)) } : null;
  };
  const fetchMock = async input => {
    const url = String(input);
    if (url === '/data/practice-bank-index.json') {
      return mode === 'site' ? { ok: true, headers: { get: () => 'application/json' }, json: async () => localCatalog } :
        { ok: false, status: 404 };
    }
    if (url.startsWith('https://api.github.com/')) {
      githubRequests++;
      return mode === 'unavailable' ? { ok: false, status: 403 } :
        { ok: true, status: 200, json: async () => (mode === 'complete' ? names : []).map(name => ({ name, type: 'file' })) };
    }
    if (url === '/data/pdf-site-manifest.json') {
      return { ok: true, headers: { get: () => 'application/json' }, json: async () => manifest };
    }
    throw Error(`unexpected request ${url}`);
  };
  const context = vm.createContext({
    window: {}, localStorage: { getItem: k => cache.get(k) || null, setItem: (k, v) => cache.set(k, v) },
    location: { href: 'https://example.test/index.html' }, URL, AbortController,
    setTimeout, clearTimeout, fetch: fetchMock, fetchExerciseFile: fetchFile,
    console: { warn() {}, log() {} }, showToast: (...args) => toasts.push(args), simpleHash: () => 'fake',
  });
  // The app defines fetchExerciseFile in the extracted loader. Override it
  // after evaluating so probes read local banks, not nonexistent HTTP assets.
  vm.runInContext(loader + '\n' + normalizer, context);
  context.window.__readFile = fetchFile;
  vm.runInContext('fetchExerciseFile = window.__readFile', context);
  let total = 0;
  for (const [slug, entries] of Object.entries(manifest.chapters)) {
    const raw = await vm.runInContext(`loadRawBySlug(${JSON.stringify(slug)})`, context);
    const expected = entries.flatMap(e => JSON.parse(fs.readFileSync(path.join(root, 'data', e.file))).questions);
    const chapter = expected[0].c;
    const normalized = vm.runInContext('normalizeQuestions', context)(raw, slug.split('-')[0], chapter);
    const found = normalized.filter(q => q.source.startsWith('allen-pdf-'));
    assert.deepEqual(Array.from(found, q => q.id).sort(), expected.map(q => q.id).sort(), `${mode}: ${slug} PDF IDs`);
    assert.equal(found.length, expected.length, `${mode}: ${slug} question count`);
    assert.equal(vm.runInContext('EP_BANK_ISSUES.length', context), 0, `${mode}: ${slug} invalid-format questions`);
    if (slug === 'chemistry-oxygen-containing-compounds') assert.equal(found.length, 74);
    if (slug === 'chemistry-general-organic-chemistry') assert.equal(found.length, 213);
    if (slug === 'physics-ray-optics-and-optical-instruments') {
      assert.equal(found.length, 11);
      assert.deepEqual(found.map(q => q.no).sort((a,b) => a-b), [1,3,4,5,6,7,8,9,10,11,12]);
    }
    total += found.length;
  }
  const rayRaw = await vm.runInContext('loadRawBySlug("physics-ray-optics-and-optical-instruments")', context);
  const rayCards = vm.runInContext('normalizeQuestions', context)(rayRaw, 'Physics', 'Ray Optics and Optical Instruments');
  const rayPublished = rayCards.filter(q => q.source === 'allen-pdf-ray-optics');
  assert.equal(rayPublished.length, mode === 'site' || mode === 'complete' ? 139 : 0);
  if (rayPublished.length) assert.deepEqual(Array.from(rayPublished, q => q.id).sort(),
    ['z01', 'z02', 'z03', 'z04', 'z05', 'z06', 'z07', 'z08'].map(part => `ex1${part}`).concat('ex2z01', 'ex2z02', 'ex2z03', 'ex2z04', 'ex2z05', 'ex3z01', 'ex3z02', 'ex3z03').flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-${part}.json`))).questions.map(q => q.id)).sort());
  assert.equal(vm.runInContext('EP_BANK_ISSUES.length', context), 0);
  const semiRaw = await vm.runInContext('loadRawBySlug("physics-semiconductor-electronics")', context);
  const semiCards = vm.runInContext('normalizeQuestions', context)(semiRaw, 'Physics', 'Semiconductor Electronics');
  const semiPublished = semiCards.filter(q => q.source === 'allen-pdf-semiconductor');
  assert.equal(semiPublished.length, mode === 'site' || mode === 'complete' ? 119 : 0);
  if (semiPublished.length) assert.deepEqual(Array.from(semiPublished, q => q.id).sort(),
    ['z01', 'z02', 'z03', 'z04', 'z05', 'z06', 'z07', 'z08'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-semiconductor-electronics-allen-pdf-semiconductor-ex1${part}.json`))).questions.map(q => q.id)).concat(['z01', 'z02', 'z03', 'z04', 'z05', 'z06'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-semiconductor-electronics-allen-pdf-semiconductor-ex2${part}.json`))).questions.map(q => q.id)).concat(['z01','z02','z03','z04'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-semiconductor-electronics-allen-pdf-semiconductor-ex3${part}.json`))).questions.map(q => q.id)))).sort());
  assert.equal(vm.runInContext('EP_BANK_ISSUES.length', context), 0);
  const rotRaw = await vm.runInContext('loadRawBySlug("physics-rotational-motion")', context);
  const rotCards = vm.runInContext('normalizeQuestions', context)(rotRaw, 'Physics', 'Rotational Motion');
  const rotPublished = rotCards.filter(q => q.source === 'allen-pdf-rotational-motion');
  assert.equal(rotPublished.length, mode === 'site' || mode === 'complete' ? 136 : 0);
  if (rotPublished.length) assert.deepEqual(Array.from(rotPublished, q => q.id).sort(),
    ['z01','z02','z03','z04','z05','z06','z07','z08','z09','z10'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-rotational-motion-allen-pdf-rotational-ex1${part}.json`))).questions.map(q => q.id)).concat(['z01','z02','z03','z04','z05'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-rotational-motion-allen-pdf-rotational-ex2${part}.json`))).questions.map(q => q.id))).concat(['z01','z02'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-rotational-motion-allen-pdf-rotational-ex3${part}.json`))).questions.map(q => q.id))).sort());
  assert.equal(vm.runInContext('EP_BANK_ISSUES.length', context), 0);
  const modernRaw = await vm.runInContext('loadRawBySlug("physics-dual-nature-of-radiation-and-matter")', context);
  const modernCards = vm.runInContext('normalizeQuestions', context)(modernRaw, 'Physics', 'Dual Nature of Radiation and Matter');
  const modernPublished = modernCards.filter(q => q.source === 'allen-pdf-modern1');
  assert.equal(modernPublished.length, mode === 'site' || mode === 'complete' ? 116 : 0);
  if (modernPublished.length) assert.deepEqual(Array.from(modernPublished, q => q.id).sort(),
    ['z01','z02','z03','z04','z05','z06','z07','z08'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1${part}.json`))).questions.map(q => q.id)).concat(['z01','z02','z03','z04'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex2${part}.json`))).questions.map(q => q.id))).concat(['z01','z02','z03','z04'].flatMap(part => JSON.parse(fs.readFileSync(path.join(root, `data/physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3${part}.json`))).questions.map(q => q.id))).sort());
  for (const [chapter, count, files] of [
    ['Mechanical Properties of Solids', 32, ['physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z01.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z02.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z03.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex2z01.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex2z02.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex2z03.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex2z04.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex2z05.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex3z01.json','physics-mechanical-properties-of-solids-allen-pdf-properties-ex3z02.json']],
    ['Mechanical Properties of Fluids', 112, ['physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z01.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z02.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z03.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z04.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z05.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z06.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z07.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z08.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex2z01.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex2z02.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex2z03.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex2z04.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex2z05.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex3z01.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex3z02.json','physics-mechanical-properties-of-fluids-allen-pdf-properties-ex3z03.json']]
  ]) {
    const slug = `physics-${chapter.toLowerCase().replaceAll(' ', '-')}`;
    const raw = await vm.runInContext(`loadRawBySlug(\"${slug}\")`, context);
    const cards = vm.runInContext('normalizeQuestions', context)(raw, 'Physics', chapter).filter(q => q.source === 'allen-pdf-properties');
    assert.equal(cards.length, mode === 'site' || mode === 'complete' ? count : 0);
    if (cards.length) assert.deepEqual(Array.from(cards, q => q.id).sort(), files.flatMap(file => JSON.parse(fs.readFileSync(path.join(root, 'data', file))).questions.map(q => q.id)).sort());
  }
  assert.equal(vm.runInContext('EP_BANK_ISSUES.length', context), 0);
  assert.equal(total, 2642);
  if (mode === 'site') {
    assert.equal(githubRequests, 0, 'local catalog must never wait for GitHub');
    assert.equal(missingOptionalProbes, 0, 'local catalog must not probe nonexistent optional banks');
  } else assert(githubRequests > 0, `${mode}: GitHub fallback was not exercised`);
  assert.deepEqual(toasts, [], `${mode}: invalid-format pop-ups`);
  console.log(`PASS ${mode} listing: ${total} PDF questions, Oxygen 74, General Organic 213, no invalid-format pop-ups`);
}
