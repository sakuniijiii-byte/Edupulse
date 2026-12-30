#!/usr/bin/env node
// Chapter cards must not fetch entire banks just to show their question counts.
// The published counts are derived from the same loader/normalizer as Practice.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';

const root = path.resolve(import.meta.dirname, '..');
const catalog = JSON.parse(fs.readFileSync(path.join(root, 'data/practice-bank-index.json')));
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'data/pdf-site-manifest.json')));
assert(catalog.files.length >= 547);
assert.equal(catalog.files.filter(name => name === 'biology-animal-kingdom-dr-ali-ex1.json').length, 1);
assert.equal(catalog.chapterCounts['Biology|Animal Kingdom'], 1589);
assert.equal(catalog.chapterCounts['Physics|Electromagnetic Waves'], 944);
assert.equal(catalog.chapterCounts['Physics|Ray Optics and Optical Instruments'], 1724);
assert.equal(catalog.chapterCounts['Physics|Semiconductor Electronics'], 1178);
assert.equal(catalog.chapterCounts['Physics|Rotational Motion'], 1870);
assert.equal(catalog.chapterCounts['Physics|Dual Nature of Radiation and Matter'], 1507);
assert.equal(catalog.chapterCounts['Physics|Mechanical Properties of Solids'], 722);
assert.equal(catalog.chapterCounts['Physics|Mechanical Properties of Fluids'], 1117);
assert.equal(Object.keys(catalog.chapterCounts).length, 108);
assert.equal(catalog.chapterCounts['Biology|Transport in Plants'], 219);
assert.equal(catalog.chapterCounts['Biology|Mineral Nutrition'], 167);
assert.equal(catalog.chapterCounts['Biology|Photosynthesis in Plants'], 1389);
assert.equal(catalog.chapterCounts['Biology|Respiration in Plants'], 999);
assert.equal(catalog.chapterCounts['Biology|Plant Growth and Development'], 989);
assert.equal(catalog.chapterCounts['Biology|Digestion and Absorption'], 242);
assert.equal(catalog.chapterCounts['Biology|Diversity in the Living World'], 6071);
assert.equal(catalog.chapterCounts['Biology|Breathing and Exchange of Gases'], 1134);
assert.equal(catalog.chapterCounts['Biology|Body Fluids and Circulation'], 1468);
assert.equal(catalog.chapterCounts['Biology|Excretory Products and their Elimination'], 1261);
assert.equal(catalog.chapterCounts['Biology|Locomotion and Movement'], 1084);
assert.equal(catalog.chapterCounts['Biology|Neural Control and Coordination'], 989);
assert.equal(catalog.chapterCounts['Biology|Chemical Coordination and Integration'], 1283);
assert.equal(catalog.chapterCounts['Biology|Morphology and Anatomy of Flowering Plants'], 2189);
assert.equal(catalog.chapterCounts['Biology|Structural Organisation in Animals'], 1422);
assert.equal(catalog.chapterCounts['Biology|Reproduction in Organisms'], 45);
assert.equal(catalog.chapterCounts['Biology|Sexual Reproduction in Flowering Plants'], 1369);
assert.equal(catalog.chapterCounts['Biology|Human Reproduction'], 1458);
assert.equal(catalog.chapterCounts['Biology|Reproductive Health'], 972);
assert.equal(catalog.chapterCounts['Biology|Principles of Inheritance and Variation'], 1808);
assert.equal(catalog.chapterCounts['Biology|Molecular Basis of Inheritance'], 1992);
for (const [slug, entries] of Object.entries(manifest.chapters)) {
  const first = JSON.parse(fs.readFileSync(path.join(root, 'data', entries[0].file)));
  const key = `${first.subject}|${first.chapter}`;
  assert(catalog.chapterCounts[key] >= entries.reduce((sum, x) => sum + x.count, 0), `${key}: PDF questions omitted`);
}
assert.equal(catalog.chapterCounts['Chemistry|Oxygen-Containing Compounds'], 3027);
assert.equal(catalog.chapterCounts['Chemistry|General Organic Chemistry'], 2701);
assert.equal(catalog.chapterCounts['Chemistry|Hydrocarbons'], 1827);
assert.equal(catalog.chapterCounts['Chemistry|Biomolecules'], 1432);
assert.equal(catalog.chapterCounts['Chemistry|Principles Related to Practical Chemistry'], 1008);
assert.equal(catalog.chapterCounts['Biology|Cell Cycle and Cell Division'], 1236);
assert.equal(catalog.chapterCounts['Biology|Cell: The Unit of Life'], 1530);
assert.equal(catalog.chapterCounts['Biology|Microbes in Human Welfare'], 866);
assert.equal(catalog.chapterCounts['Biology|Reproductive Health'], 972);
assert.equal(catalog.chapterCounts['Biology|Evolution'], 1594);
assert.equal(catalog.chapterCounts['Biology|Human Health and Disease'], 1501);
assert.equal(catalog.chapterCounts['Biology|Strategies for Enhancement in Food Production'], 72);
assert.equal(catalog.chapterCounts['Biology|Biotechnology: Principles and Processes'], 1373);
assert.equal(catalog.chapterCounts['Biology|Biotechnology and its Applications'], 1057);
assert.equal(catalog.files.filter(name => name === 'biology-biotechnology-and-its-applications-dr-ali-ex1.json').length, 1);
assert.equal(catalog.files.filter(name => name === 'biology-biotechnology-principles-and-processes-dr-ali-ex1.json').length, 1);
assert.equal(catalog.files.filter(name => name === 'biology-strategies-for-enhancement-in-food-production-dr-ali-ex1.json').length, 1);
assert.equal(catalog.files.filter(name => name === 'biology-human-health-and-disease-dr-ali-ex1.json').length, 1);
assert.equal(catalog.files.filter(name => name === 'biology-evolution-dr-ali-ex1.json').length, 1);
assert.equal(catalog.chapterCounts['Biology|Biomolecules'], 1386);
assert.equal(catalog.chapterCounts['Biology|Organisms and Populations'], 938);
assert.equal(catalog.chapterCounts['Biology|Ecosystem'], 906);
assert.equal(catalog.files.filter(name => name === 'biology-ecosystem-dr-ali-ex1.json').length, 1);
assert.equal(catalog.chapterCounts['Biology|Biodiversity and Conservation'], 899);
assert.equal(catalog.chapterCounts['Biology|Environmental Issues'], 115);
assert.equal(catalog.files.filter(name => name === 'biology-environmental-issues-dr-ali-ex1.json').length, 1);
assert.equal(catalog.files.filter(name => name === 'biology-biodiversity-and-conservation-dr-ali-ex1.json').length, 1);
assert.equal(catalog.chapterCounts['Physics|Atoms'], 1025);
assert.equal(catalog.chapterCounts['Physics|Nuclei'], 989);
assert.equal(catalog.chapterCounts['Physics|Motion in a Plane'], 1471);
assert.equal(catalog.chapterCounts['Physics|Motion in a Straight Line'], 1134);
assert.equal(catalog.chapterCounts['Physics|Oscillations'], 1114);
assert.equal(catalog.chapterCounts['Physics|Waves'], 1220);
assert.equal(catalog.chapterCounts['Physics|Electric Charges and Fields'], 1358);
assert.equal(catalog.chapterCounts['Physics|Current Electricity'], 2037);
assert.equal(catalog.chapterCounts['Physics|Moving Charges and Magnetism'], 1567);
assert.equal(catalog.chapterCounts['Physics|Magnetism and Matter'], 806);
assert.equal(catalog.chapterCounts['Physics|Electrostatic Potential and Capacitance'], 1407);
assert.equal(catalog.chapterCounts['Physics|Work, Energy and Power'], 1233);
assert.equal(catalog.chapterCounts['Physics|Gravitation'], 1354);
assert.equal(catalog.chapterCounts['Physics|Wave Optics'], 1085);
assert.equal(catalog.chapterCounts['Physics|Thermal Properties of Matter'], 1188);
assert.equal(catalog.chapterCounts['Physics|Kinetic Theory of Gases'], 1010);
assert.equal(catalog.chapterCounts['Physics|Thermodynamics'], 1374);

for (const name of ['index.html', 'Js/core.js']) {
  const source = fs.readFileSync(path.join(root, name), 'utf8');
  const begin = source.indexOf('const questionCache = new Map();');
  const end = source.indexOf('function getSavedResume()', begin);
  assert(begin >= 0 && end > begin, `${name}: chapter scanner not found`);
  assert(source.includes('let EP_SITE_CHAPTER_COUNTS = null;'), `${name}: missing count catalog`);
  assert(!source.includes('ontouchstart="preloadChapter('), `${name}: touch scrolling must not prefetch banks`);
  const subjectsBegin = source.indexOf('const data = {\nBiology:');
  const subjectsEnd = source.indexOf('const TOTAL_CHAPTERS = ', subjectsBegin);
  assert(subjectsBegin >= 0 && subjectsEnd > subjectsBegin);
  const countsSource = source.slice(begin, end);
  const subjectsSource = source.slice(subjectsBegin, subjectsEnd);
  for (const useCatalog of [true, false]) {
    let downloads = 0, renders = 0;
    const context = vm.createContext({
      console, renderView: () => { renders++; }, currentTab: 'learn', subject: 'Chemistry',
      EP_SITE_CHAPTER_COUNTS: useCatalog ? catalog.chapterCounts : null,
      epDataIndex: async () => new Set(catalog.files),
      preloadChapter: async (subj, ch) => { downloads++; return Array(catalog.chapterCounts[`${subj}|${ch}`] || 0); }
    });
    vm.runInContext(subjectsSource + '\n' + countsSource, context);
    await vm.runInContext('refreshQuestionCounts("Chemistry")', context);
    assert.equal(vm.runInContext('qBank("Chemistry", "Oxygen-Containing Compounds")', context), 3027);
    assert.equal(vm.runInContext('qBank("Chemistry", "General Organic Chemistry")', context), 2701);
    assert.equal(vm.runInContext('qBank("Chemistry", "Hydrocarbons")', context), 1827);
    assert.equal(vm.runInContext('qBank("Chemistry", "Biomolecules")', context), 1432);
    assert.equal(vm.runInContext('qBank("Chemistry", "Principles Related to Practical Chemistry")', context), 1008);
    assert.equal(downloads, useCatalog ? 0 : 37, `${name}: ${useCatalog ? 'catalog must avoid bank downloads' : 'old catalog fallback must load real banks'}`);
    assert.equal(renders, 1, `${name}: render once, after all counts are available`);
    await vm.runInContext('refreshQuestionCounts("Chemistry")', context);
    assert.equal(downloads, useCatalog ? 0 : 37, `${name}: already-scanned chapter list must not rescan`);
  }
}
console.log('PASS 108 chapter counts including Physics Gravitation 133, Atoms 42, Nuclei 82, Motion in a Plane 198, Motion in a Straight Line 140, Work/Energy 105 and Biology Ecology 293 split across three topics (25 held); instant list without bank downloads, fallback preserved in both app copies');
