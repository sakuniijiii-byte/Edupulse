#!/usr/bin/env node
// Import the Team MEDZENITH JEE Main PYQ Portal into EduPulse as neutral
// "PYQ" sets:  data/<subject>-<chapter>-pyq.json  (source id `pyq` already
// exists in EP_SOURCE_LABELS, so students see the set as "PYQ").
//
// Source: https://medzenithjeepyq.pages.dev/
//   - index.html embeds `const CHAPTERS = [...]`
//     {id, subj:'phy'|'chem', cls, name, short, count, secA/secB/secC, years[]}
//   - per chapter: GET /data/<id>.json -> array of questions
//     {id, cid, cn, cs, on, s:'A'|'B'|'C', t:exam label, yr,
//      stem:{blocks:[{type:'text',content}|{type:'img',src}]} |
//            {intro, match_table:{h1,h2,rows:[{l_label,l_text,r_label,r_text}]}, outro},
//      opts:{A:{text,imgs:[]},...}, ans:'A'..'D', exp, multi, hi, is, im, it}
//   - figures are inline base64 data URIs (or URLs). They are extracted to
//     images/medzenith-pyq/<sha1>.<ext> (content-addressed, de-duplicated)
//     and referenced the way EduPulse banks already reference figures
//     (`img` for the stem, `optionImages` per option).
//
// EduPulse rules mirrored here (Js/core.js normalizeQuestion):
//   - `a` is a 1-based number, or an acceptedCorrect array (0-based) for
//     multi-answer questions.
//   - fatal: empty stem, <2 options, an empty option without images,
//     answer out of range, >8 options, stem > 4000 chars. Such questions
//     are skipped and counted in the report — never silently "fixed".
//   - Section B (integer) questions have no options in the source; they are
//     skipped + counted (EduPulse practice is MCQ) instead of inventing
//     distractors.
//
// Usage:
//   node scripts/import-medzenith-pyq.mjs [--only=units,vectors] [--self-test]
// Writes data/*-pyq.json, images/medzenith-pyq/* and
// MEDZENITH-PYQ-IMPORT-REPORT.md. Re-running overwrites its own bank files.

import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SOURCE_BASE = 'https://medzenithjeepyq.pages.dev';
const IMG_DIR_REL = 'images/medzenith-pyq';
const REPORT_REL = 'MEDZENITH-PYQ-IMPORT-REPORT.md';
const UA = 'EduPulse-Importer/1.0 (JEE PYQ import; https://github.com/sakuniijiii-byte/Edupulse)';

// MedZenith chapter id -> [EduPulse subject, EduPulse chapter].
// Start with ids whose names do not match any registry chapter by the generic
// rules below; extend from MEDZENITH-PYQ-IMPORT-REPORT.md after each run.
const CHAPTER_OVERRIDES = {
  vectors: ['Physics', 'Basic Mathematics and Vectors'],
  com: ['Physics', 'Rotational Motion'],
  shm: ['Physics', 'Oscillations'],
  electro: ['Physics', 'Electric Charges and Fields'],
  cap: ['Physics', 'Electrostatic Potential and Capacitance'],
  mec: ['Physics', 'Moving Charges and Magnetism'],
  mpm: ['Physics', 'Magnetism and Matter'],
  geo_opt: ['Physics', 'Ray Optics and Optical Instruments'],
  semi: ['Physics', 'Semiconductor Electronics'],
  c_per: ['Chemistry', 'Classification of Elements and Periodicity'],
  c_goc: ['Chemistry', 'General Organic Chemistry'],
  c_salt: ['Chemistry', 'Principles Related to Practical Chemistry'],
  c_poc: ['Chemistry', 'Principles Related to Practical Chemistry'],
  c_ape: ['Chemistry', 'Oxygen-Containing Compounds'],
  c_akc: ['Chemistry', 'Oxygen-Containing Compounds'],
};

// The source chapter "Atoms and Nuclei" is split per question: strong nuclei
// signals go to Nuclei, everything else (Bohr model, spectra, Rutherford
// scattering, ...) stays in Atoms. Counts/samples land in the report.
const NUCLEI_RE = /(binding energy|radioactiv|half[\s-]?life|alpha decay|beta decay|gamma decay|nuclear fission|nuclear fusion|decay constant|disintegration|mass defect|isotopes?|isotones?|isobars?)/i;
function classifyAtoms(mzq) {
  const blob = `${JSON.stringify(mzq.stem || '')} ${Object.values(mzq.opts || {}).map(o => (o && typeof o === 'object' ? o.text || '' : o || '')).join(' ')}`;
  return NUCLEI_RE.test(blob) ? 'Nuclei' : 'Atoms';
}

const slugify = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
const STOP = new Set(['and', 'of', 'the', 'in', 'a', 'an']);
const nameTokens = s => slugify(String(s || '').replace(/&/g, ' and ')).split('-').filter(w => w && !STOP.has(w));
const tokenKey = s => [...new Set(nameTokens(s))].sort().join(' ');
const uniqueInts = a => [...new Set(a)];

// ---------- EduPulse chapter registry (single source of truth: index.html) ----------
export function parseRegistry(html) {
  const start = html.indexOf('const data = {');
  const stop = html.indexOf('const TOTAL_CHAPTERS', start);
  if (start < 0 || stop < 0) throw new Error('EduPulse registry markers not found in index.html');
  const slice = html.slice(start, stop);
  const out = {};
  for (const subj of ['Biology', 'Chemistry', 'Physics']) {
    const m = new RegExp(`${subj}:\\s*\\[([^\\]]*)\\]`).exec(slice);
    if (!m) throw new Error(`Registry subject missing: ${subj}`);
    out[subj] = [...m[1].matchAll(/'((?:[^'\\]|\\.)*)'/g)].map(x => x[1].replace(/\\'/g, "'").replace(/\\\\/g, '\\'));
  }
  return out;
}

export function parseSourceChapters(html) {
  const key = 'const CHAPTERS = ';
  const start = html.indexOf(key);
  if (start < 0) throw new Error('Source CHAPTERS marker not found');
  let i = start + key.length, depth = 0, inStr = false, esc = false;
  for (let j = i; j < html.length; j++) {
    const c = html[j];
    if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true;
    else if (c === '[' || c === '{') depth++;
    else if (c === ']' || c === '}') { depth--; if (depth === 0) return JSON.parse(html.slice(i, j + 1)); }
  }
  throw new Error('Source CHAPTERS array is unterminated');
}

// ---------- Chapter mapping ----------
export function resolveChapter(mzch, registry) {
  const subject = mzch.subj === 'phy' ? 'Physics' : mzch.subj === 'chem' ? 'Chemistry' : '';
  if (!subject || !registry[subject]) return { status: 'unmapped', reason: `unknown subject "${mzch.subj}"` };
  const chapters = registry[subject];
  if (CHAPTER_OVERRIDES[mzch.id]) {
    const [s, c] = CHAPTER_OVERRIDES[mzch.id];
    if (s === subject && chapters.includes(c)) return { status: 'mapped', subject, chapter: c, via: 'override' };
    return { status: 'unmapped', reason: `override target ${s}/${c} not in registry` };
  }
  if (mzch.id === 'atoms') return { status: 'mapped', subject: 'Physics', chapter: 'Atoms', via: 'atoms-split' };
  const key = tokenKey(mzch.name);
  const exact = chapters.filter(c => tokenKey(c) === key);
  if (exact.length === 1) return { status: 'mapped', subject, chapter: exact[0], via: 'token-match' };
  if (exact.length > 1) return { status: 'ambiguous', candidates: exact };
  const mzTokens = new Set(nameTokens(mzch.name));
  const subset = chapters.filter(c => { const t = new Set(nameTokens(c)); return [...mzTokens].every(x => t.has(x)) || [...t].every(x => mzTokens.has(x)); });
  if (subset.length === 1) return { status: 'mapped', subject, chapter: subset[0], via: 'token-subset' };
  if (subset.length > 1) return { status: 'ambiguous', candidates: subset };
  const scored = chapters
    .map(c => ({ c, score: nameTokens(c).filter(x => mzTokens.has(x)).length }))
    .sort((a, b) => b.score - a.score).slice(0, 3);
  return { status: 'unmapped', reason: 'no token match', suggestions: scored };
}

// ---------- Fetch helpers ----------
async function fetchText(url, tries = 4) {
  let lastErr;
  for (let k = 0; k < tries; k++) {
    try {
      const r = await fetch(url, { headers: { 'user-agent': UA }, signal: AbortSignal.timeout(90000) });
      if (!r.ok) throw new Error(`HTTP ${r.status} for ${url}`);
      return await r.text();
    } catch (e) {
      lastErr = e;
      if (k < tries - 1) await new Promise(r => setTimeout(r, 600 * 2 ** k));
    }
  }
  throw lastErr;
}
const fetchJson = async url => JSON.parse(await fetchText(url));

// ---------- Figure store (content-addressed) ----------
const MIME_EXT = { 'image/webp': 'webp', 'image/png': 'png', 'image/jpeg': 'jpg', 'image/jpg': 'jpg', 'image/gif': 'gif', 'image/svg+xml': 'svg' };
class ImageStore {
  constructor(dirAbs) {
    this.dir = dirAbs;
    this.byHash = new Map();
    this.stats = { dataUri: 0, downloaded: 0, failed: 0, uniqueFiles: 0, bytes: 0 };
    this.failures = [];
    mkdirSync(dirAbs, { recursive: true });
  }
  async store(src) {
    // Returns an EduPulse figure ref (no capture of extension needed except svg)
    // or null when the figure could not be stored.
    try {
      let buf, ext;
      const dataUri = /^data:([^;,]+)(;base64)?,([\s\S]*)$/.exec(String(src || '').trim());
      if (dataUri) {
        this.stats.dataUri++;
        ext = MIME_EXT[dataUri[1].toLowerCase()] || 'png';
        buf = dataUri[2] ? Buffer.from(dataUri[3], 'base64') : Buffer.from(decodeURIComponent(dataUri[3]), 'utf8');
      } else if (/^https?:\/\//i.test(String(src || '')) || String(src || '').startsWith('/')) {
        const url = /^https?:\/\//i.test(src) ? src : SOURCE_BASE + src;
        const r = await fetch(url, { headers: { 'user-agent': UA }, signal: AbortSignal.timeout(60000) });
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        this.stats.downloaded++;
        buf = Buffer.from(await r.arrayBuffer());
        ext = MIME_EXT[(r.headers.get('content-type') || '').split(';')[0].trim()] || (url.match(/\.([a-z0-9]+)(?:\?|$)/i)?.[1] || 'png').toLowerCase();
        if (ext === 'jpeg') ext = 'jpg';
      } else {
        throw new Error(`unsupported image src shape: ${String(src).slice(0, 60)}`);
      }
      if (!buf?.length) throw new Error('empty image payload');
      const hash = createHash('sha1').update(buf).digest('hex').slice(0, 20);
      const ref = ext === 'svg' ? `${IMG_DIR_REL.split('/').pop()}/${hash}.svg` : `${IMG_DIR_REL.split('/').pop()}/${hash}`;
      if (!this.byHash.has(hash)) {
        const file = path.join(this.dir, `${hash}.${ext}`);
        if (!existsSync(file)) writeFileSync(file, buf);
        this.byHash.set(hash, ref);
        this.stats.uniqueFiles++;
        this.stats.bytes += buf.length;
      }
      return ref;
    } catch (e) {
      this.stats.failed++;
      if (this.failures.length < 20) this.failures.push(`${String(src).slice(0, 80)} — ${e.message}`);
      return null;
    }
  }
}

// ---------- Question conversion ----------
function stripSolutionHeader(exp) {
  const s = String(exp || '');
  const stripped = s.replace(/^\s*Q\d+\.\s*\([\s\S]*?\)\s*⇒\s*Correct Answer:\s*\([^\n)]*\)\s*\n?/, '').trim();
  return stripped.replace(/,\s*MISTAKE ALERTS\s*&?\s*SHORT TRICKS\s*$/i, '').trim();
}

// ---------- Source HTML -> EduPulse text conventions ----------
// EduPulse practice rendering escapes raw HTML in plain segments and renders
// $...$ via KaTeX, so source markup must be converted, not passed through:
//   <span class="frac"><span class="num">..</span><span class="den">..</span></span> -> $\frac{..}{..}$
//   <sub>x</sub>/<sup>x</sup> -> Unicode sub/superscripts when mappable, else _{x}/^{x}
//   entities (&rArr; &nbsp; &#945; ...) -> decoded characters
//   <br> -> newline; any other tag -> stripped (inner text kept)
const SUB_MAP = { '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄', '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉', 'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ', 'k': 'ₖ', 'l': 'ₗ', 'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ', 'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ', 'u': 'ᵤ', 'v': 'ᵥ', 'x': 'ₓ', '+': '₊', '-': '₋', '−': '₋', '=': '₌', '(': '₍', ')': '₎' };
const SUP_MAP = { '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '+': '⁺', '-': '⁻', '−': '⁻', '=': '⁼', '(': '⁽', ')': '⁾', 'n': 'ⁿ', 'i': 'ⁱ', 'x': 'ˣ', 'p': 'ᵖ', 'b': 'ᵇ', 'd': 'ᵈ', 'e': 'ᵉ', 'g': 'ᵍ', 'h': 'ʰ', 'j': 'ʲ', 'k': 'ᵏ', 'l': 'ˡ', 'm': 'ᵐ', 'o': 'ᵒ', 'r': 'ʳ', 's': 'ˢ', 't': 'ᵗ', 'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ', 'y': 'ʸ', 'z': 'ᶻ', 'c': 'ᶜ', 'f': 'ᶠ' };
const NAMED_ENTITIES = {
  amp: '&', lt: '__LT__', gt: '__GT__', quot: '"', apos: "'", nbsp: ' ',
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', zeta: 'ζ', eta: 'η', theta: 'θ', iota: 'ι', kappa: 'κ', lambda: 'λ', mu: 'μ', nu: 'ν', xi: 'ξ', omicron: 'ο', pi: 'π', rho: 'ρ', sigmaf: 'ς', sigma: 'σ', tau: 'τ', upsilon: 'υ', phi: 'φ', chi: 'χ', psi: 'ψ', omega: 'ω',
  Alpha: 'Α', Beta: 'Β', Gamma: 'Γ', Delta: 'Δ', Epsilon: 'Ε', Zeta: 'Ζ', Eta: 'Η', Theta: 'Θ', Iota: 'Ι', Kappa: 'Κ', Lambda: 'Λ', Mu: 'Μ', Nu: 'Ν', Xi: 'Ξ', Omicron: 'Ο', Pi: 'Π', Rho: 'Ρ', Sigma: 'Σ', Tau: 'Τ', Upsilon: 'Υ', Phi: 'Φ', Chi: 'Χ', Psi: 'Ψ', Omega: 'Ω',
  lsquo: '‘', rsquo: '’', ldquo: '“', rdquo: '”', sbquo: '‚', bdquo: '„', ndash: '–', mdash: '—',
  rArr: '⇒', lArr: '⇐', hArr: '⇔', uarr: '↑', darr: '↓', rarr: '→', larr: '←', harr: '↔', hellip: '…', middot: '·', deg: '°', plusmn: '±', times: '×', divide: '÷', minus: '−', infin: '∞', ne: '≠', le: '≤', ge: '≥', asymp: '≈', prop: '∝', radic: '√', cap: '∩', cup: '∪', sub: '⊂', sup: '⊃', oplus: '⊕', otimes: '⊗', perp: '⊥', prime: '′', Prime: '″', ohm: 'Ω', micro: 'µ', ang: '∠', triangle: '△', therefore: '∴', because: '∵', sim: '∼', cong: '≅', sum: '∑', prod: '∏', int: '∫', part: '∂', nabla: '∇', euro: '€', pound: '£', yen: '¥', cent: '¢', copy: '©', reg: '®', trade: '™',
};
function decodeEntities(s, stats) {
  return String(s ?? '')
    .replace(/&#(\d+);/g, (m, n) => { stats && stats.entities++; try { return String.fromCodePoint(Number(n)); } catch { return m; } })
    .replace(/&#x([0-9a-fA-F]+);/g, (m, n) => { stats && stats.entities++; try { return String.fromCodePoint(parseInt(n, 16)); } catch { return m; } })
    .replace(/&([A-Za-z][A-Za-z0-9]+);/g, (m, name) => {
      if (stats) stats.entities++;
      if (Object.prototype.hasOwnProperty.call(NAMED_ENTITIES, name)) return NAMED_ENTITIES[name];
      if (stats) { stats.unknownEntities[name] = (stats.unknownEntities[name] || 0) + 1; }
      return '';
    });
}
function findSpanOpen(s, from, cls) {
  const re = new RegExp(`<span[^>]*\\bclass\\s*=\\s*(["'])${cls}\\1[^>]*>`, 'i');
  const m = re.exec(s.slice(from));
  return m ? { start: from + m.index, end: from + m.index + m[0].length } : null;
}
function parseSpanInner(s, contentStart) {
  let depth = 1;
  const re = /<\/?span[^>]*>/gi;
  re.lastIndex = contentStart;
  let m;
  while ((m = re.exec(s))) {
    if (m[0][1] === '/') { depth--; if (!depth) return { inner: s.slice(contentStart, m.index), end: m.index + m[0].length }; }
    else depth++;
  }
  return null;
}
function extractFracs(s, stats, inFrac) {
  let out = '', pos = 0;
  for (;;) {
    const open = findSpanOpen(s, pos, 'frac');
    if (!open) { out += s.slice(pos); break; }
    out += s.slice(pos, open.start);
    const body = parseSpanInner(s, open.end);
    if (!body) { out += s.slice(open.start); break; }
    if (stats) stats.frac++;
    const numOpen = findSpanOpen(body.inner, 0, 'num');
    const denOpen = findSpanOpen(body.inner, 0, 'den');
    let replacement = null;
    if (numOpen && denOpen) {
      const num = parseSpanInner(body.inner, numOpen.end);
      const den = parseSpanInner(body.inner, denOpen.end);
      if (num && den) {
        const n = cleanText(num.inner, stats, true);
        const d = cleanText(den.inner, stats, true);
        replacement = inFrac ? `\\frac{${n}}{${d}}` : `$\\frac{${n}}{${d}}$`;
      }
    }
    out += replacement ?? cleanText(body.inner, stats, inFrac);
    pos = body.end;
  }
  return out;
}
function cleanText(s, stats, inFrac = false) {
  let t = extractFracs(String(s ?? ''), stats, inFrac);
  t = t.replace(/<br\s*\/?>/gi, () => { if (stats) stats.br++; return '\n'; });
  const conv = (kind, map) => (m, inner) => {
    if (stats) stats[kind]++;
    const content = decodeEntities(inner, stats).trim();
    // Inside $rac{...}$ proper LaTeX braces render best; in plain text prefer
    // Unicode super/subscripts (the practice renderer shows braced forms literally).
    if (!inFrac && content && [...content].every(ch => Object.prototype.hasOwnProperty.call(map, ch))) return [...content].map(ch => map[ch]).join('');
    return kind === 'sub' ? `_{${content}}` : `^{${content}}`;
  };
  t = t.replace(/<sub[^>]*>([^<]*)<\/sub>/gi, conv('sub', SUB_MAP));
  t = t.replace(/<sup[^>]*>([^<]*)<\/sup>/gi, conv('sup', SUP_MAP));
  t = t.replace(/<[^>]+>/g, () => { if (stats) stats.tagsStripped++; return ''; });
  t = decodeEntities(t, stats);
  t = t.replace(/[ \t]{2,}/g, ' ').replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
  if (!inFrac) t = t.replace(/__LT__/g, '<').replace(/__GT__/g, '>');
  return t;
}

// Some source questions ship with opts:{} and the four options written inline
// at the end of the stem: "... would be : (A)X (B)Y (C)Z (D)W". Recover them
// only under strict conditions (ordered A-D markers late in the stem, short
// non-empty segments); anything else stays skipped and is sampled in the report.
function tryInlineOptions(text) {
  const marks = [];
  const re = /(?:^|[\s:])\(([A-Da-d])\)\s*/g;
  let m;
  while ((m = re.exec(text))) marks.push({ letter: m[1].toUpperCase(), start: m.index, end: m.index + m[0].length });
  const seq = [];
  for (const want of ['A', 'B', 'C', 'D']) {
    const i = marks.findIndex((x, idx) => x.letter === want && idx >= seq.length && (seq.length === 0 || x.start > seq[seq.length - 1].start));
    if (i < 0) return null;
    seq.push(marks[i]);
  }
  const [a, b, c, d] = seq;
  if (a.start < text.length * 0.35) return null;
  const beforeA = text.slice(0, a.start).trim();
  const segs = [text.slice(a.end, b.start), text.slice(b.end, c.start), text.slice(c.end, d.start), text.slice(d.end)].map(x => x.trim());
  if (beforeA.length < 10 || segs.some(x => !x || x.length > 200 || /[.!?]\s/.test(x))) return null;
  return { stem: beforeA, options: segs };
}

const newShapeStats = () => ({
  stemKinds: {}, blockTypes: {}, optionCounts: {}, ansForms: {}, sections: {},
  multiFlag: 0, multiLetter: 0, missingExp: 0, stemImages: 0, optionImages: 0, matchTables: 0,
  html: { frac: 0, sub: 0, sup: 0, br: 0, entities: 0, tagsStripped: 0, unknownEntities: {} },
  bonus: 0, tableBlockSamples: [], unknownBlockSamples: [], missingOptSamples: [], inlineOpts: { tried: 0, ok: 0 }, inlineOptSamples: [],
});
function bump(obj, k) { obj[k] = (obj[k] || 0) + 1; }

async function convertQuestion(mzq, ctx) {
  const { images, shape, mergedNames } = ctx;
  const skip = reason => ({ skip: reason, sample: { id: mzq.id, cid: mzq.cid, on: mzq.on, s: mzq.s, yr: mzq.yr, ans: mzq.ans, t: mzq.t, stem: JSON.stringify(mzq.stem || '').slice(0, 200), opts: JSON.stringify(mzq.opts || '').slice(0, 250) } });
  bump(shape.sections, String(mzq.s ?? '?'));
  if (mzq.multi) shape.multiFlag++;

  // --- stem ---
  const stem = mzq.stem;
  const textParts = [];
  const stemImgRefs = [];
  let stemImgLost = 0;
  let table = null;
  const handleImg = async src => {
    const ref = await images.store(src);
    if (ref) stemImgRefs.push(ref); else stemImgLost++;
  };
  if (typeof stem === 'string') {
    bump(shape.stemKinds, 'string');
    textParts.push(stem);
  } else if (stem && typeof stem === 'object') {
    const hasBlocks = Array.isArray(stem.blocks);
    const hasMatch = !!(stem.match_table || stem.matchTable);
    bump(shape.stemKinds, hasBlocks && hasMatch ? 'blocks+match_table' : hasBlocks ? 'blocks' : hasMatch ? 'match_table' : Object.keys(stem).sort().join('+') || 'empty-object');
    const walkBlocks = async blocks => {
      for (const b of blocks || []) {
        if (typeof b === 'string') { textParts.push(b); continue; }
        if (!b || typeof b !== 'object') continue;
        const type = String(b.type || 'text');
        bump(shape.blockTypes, type);
        if (type === 'img') { shape.stemImages++; await handleImg(b.src || b.url || b.image || ''); continue; }
        if (type === 'stmt_box') { await walkBlocks(Array.isArray(b.items) ? b.items : []); continue; }
        if (type === 'table') {
          if (shape.tableBlockSamples.length < 3) shape.tableBlockSamples.push(JSON.stringify(b).slice(0, 300));
          const bh = b.headers || b.h || b.table?.headers;
          const br = b.rows || b.r || b.table?.rows;
          if ((bh || br) && !table) table = { headers: (bh || []).map(x => cleanText(x, shape.html)), rows: (br || []).map(r => (Array.isArray(r) ? r : [r]).map(x => cleanText(x, shape.html))) };
          else if (b.content ?? b.text ?? b.html) textParts.push(String(b.content ?? b.text ?? b.html));
          else if (br) textParts.push(br.map(r => (Array.isArray(r) ? r : [r]).map(x => cleanText(x, shape.html)).join(' | ')).join('\n'));
          continue;
        }
        const txt = b.content ?? b.text ?? b.html;
        if (txt != null) textParts.push(String(txt));
        if (Array.isArray(b.items)) await walkBlocks(b.items);
        if (txt == null && !Array.isArray(b.items) && shape.unknownBlockSamples.length < 3) shape.unknownBlockSamples.push(JSON.stringify(b).slice(0, 300));
      }
    };
    if (hasBlocks) await walkBlocks(stem.blocks);
    const mt = stem.match_table || stem.matchTable;
    if (mt) {
      shape.matchTables++;
      const rows = Array.isArray(mt.rows) ? mt.rows : [];
      table = {
        headers: [cleanText(mt.h1 ?? 'List I', shape.html), cleanText(mt.h2 ?? 'List II', shape.html)],
        rows: rows.map(r => {
          if (Array.isArray(r)) return r.map(x => cleanText(x, shape.html));
          return [
            cleanText(`${r?.l_label ?? ''} ${r?.l_text ?? ''}`, shape.html),
            cleanText(`${r?.r_label ?? ''} ${r?.r_text ?? ''}`, shape.html),
          ];
        }),
      };
      if (stem.intro) textParts.unshift(String(stem.intro));
      if (stem.outro) textParts.push(String(stem.outro));
    }
    if (stem.intro && !hasMatch) textParts.unshift(String(stem.intro));
    if (stem.outro && !hasMatch) textParts.push(String(stem.outro));
  }
  let stemText = textParts.map(x => cleanText(x, shape.html)).filter(Boolean).join('\n').trim();

  // --- options ---
  const rawOpts = mzq.opts || mzq.options || {};
  const optKeys = Array.isArray(rawOpts)
    ? rawOpts.map((_, i) => String.fromCharCode(65 + i))
    : Object.keys(rawOpts).sort((a, b) => String(a).localeCompare(String(b)));
  const options = [];
  const optionImages = [];
  let anyOptImg = false;
  for (let i = 0; i < optKeys.length; i++) {
    const v = Array.isArray(rawOpts) ? rawOpts[i] : rawOpts[optKeys[i]];
    const text = cleanText(typeof v === 'string' ? v : String(v?.text ?? ''), shape.html);
    const imgs = (v && typeof v === 'object' && Array.isArray(v.imgs)) ? v.imgs : [];
    const refs = [];
    for (const src of imgs) { shape.optionImages++; const r = await images.store(src); if (r) refs.push(r); }
    if (refs.length) anyOptImg = true;
    options.push(text);
    optionImages.push(refs);
  }
  bump(shape.optionCounts, String(options.length));

  // --- inline options fallback (opts:{} with (A)..(D) written into the stem) ---
  if (options.length < 2 && stemText) {
    shape.inlineOpts.tried++;
    const inline = tryInlineOptions(stemText);
    if (inline) {
      shape.inlineOpts.ok++;
      if (shape.inlineOptSamples.length < 3) shape.inlineOptSamples.push({ stemTail: inline.stem.slice(-90), options: inline.options });
      stemText = inline.stem;
      options.length = 0; options.push(...inline.options);
      optionImages.length = 0; optionImages.push([], [], [], []);
      optKeys.length = 0; optKeys.push('A', 'B', 'C', 'D');
    }
  }

  // --- answer ---
  const rawAns = mzq.ans ?? mzq.answer;
  let indices = null;
  let ansForm = 'letter';
  if (typeof rawAns === 'number') {
    ansForm = 'numeric';
    if (options.length && rawAns >= 1 && rawAns <= options.length) indices = [rawAns - 1];
  } else if (typeof rawAns === 'string' && rawAns.trim()) {
    const letters = rawAns.toUpperCase().match(/[A-Z]/g) || [];
    const looksNumeric = /^-?\d+(?:\.\d+)?$/.test(rawAns.trim());
    if (options.length && /bonus/i.test(rawAns)) {
      // Officially dropped/bonus question: any answer is accepted.
      indices = options.map((_, i) => i); ansForm = 'bonus'; shape.bonus++;
    } else if (letters.length && optKeys.length) {
      ansForm = letters.length > 1 ? 'multi-letter' : 'letter';
      const idx = letters.map(L => optKeys.indexOf(L));
      if (idx.every(x => x >= 0)) indices = uniqueInts(idx);
    } else if (looksNumeric) {
      ansForm = 'numeric';
      const n = Number(rawAns.trim());
      if (options.length && n >= 1 && n <= options.length && Number.isInteger(n)) indices = [n - 1];
    } else ansForm = 'other';
  } else ansForm = 'missing';
  bump(shape.ansForms, ansForm);
  if (indices && indices.length > 1) shape.multiLetter++;

  // --- validation (mirrors normalizeQuestion fatals) ---
  if (!stemText) return skip('empty-stem');
  if (stemText.length > 4000) return skip('stem-too-long');
  if (options.length < 2) {
    if (mzq.s !== 'B' && ansForm !== 'numeric' && shape.missingOptSamples.length < 5) {
      shape.missingOptSamples.push(JSON.stringify(mzq).replace(/data:[^"']{20,}/g, 'data:...').slice(0, 700));
    }
    return skip((mzq.s === 'B' || ansForm === 'numeric') ? 'numerical-no-options' : 'missing-options');
  }
  if (options.some((o, j) => !o && !optionImages[j].length)) return skip('empty-option-no-image');
  if (options.length > 8) return skip('too-many-options');
  if (!indices) {
    if (ansForm === 'numeric' && !options.length) return skip('numerical-answer-no-options');
    if (ansForm === 'numeric') return skip('numerical-answer-out-of-range');
    if (ansForm === 'missing' || ansForm === 'other') return skip('answer-missing');
    return skip('answer-not-in-options');
  }

  const exp = stripSolutionHeader(cleanText(mzq.exp || mzq.explanation || '', shape.html));
  if (!exp) shape.missingExp++;
  const examLabel = String(mzq.t || '').trim();
  const note = mergedNames ? `${mzq.cn || ''} · ${examLabel}`.replace(/^ · | · $/g, '') : examLabel;
  const q = {
    id: `mz-${mzq.cid}-${mzq.on}`,
    no: mzq.on,
    q: stemText,
    o: options,
    a: indices[0] + 1,
  };
  if (indices.length > 1) q.acceptedCorrect = indices;
  q.s = exp;
  q.c = ctx.targetChapter;
  q.topic = 'JEE Main PYQ';
  q.section = 'pyq';
  q.source = 'pyq';
  if (mzq.yr != null) q.year = mzq.yr;
  if (examLabel) q.exam = examLabel;
  if (note) q.note = note;
  if (stemImgRefs.length) q.img = stemImgRefs.length === 1 ? stemImgRefs[0] : stemImgRefs;
  else if (stemImgLost) q.needsImage = true;
  if (table) q.table = table;
  if (anyOptImg) q.optionImages = optionImages;
  return { q };
}

// ---------- Main import ----------
async function importAll({ only } = {}) {
  const registry = parseRegistry(readFileSync(path.join(ROOT, 'index.html'), 'utf8'));
  const sourceIndex = await fetchText(`${SOURCE_BASE}/index.html`);
  const chapters = parseSourceChapters(sourceIndex);
  const images = new ImageStore(path.join(ROOT, IMG_DIR_REL));
  const shape = newShapeStats();
  const report = { when: new Date().toISOString(), source: SOURCE_BASE, chapters: [], totals: { sourceQuestions: 0, converted: 0, skipped: 0 }, skipReasons: {}, skipSamples: {}, unmapped: [], merged: [] };

  const selected = chapters.filter(c => !only?.length || only.includes(c.id));

  // Resolve targets first so merges (several source chapters -> one EduPulse
  // file) are known before notes are composed.
  const resolved = new Map();
  const byFile = new Map();
  for (const ch of selected) {
    const r = resolveChapter(ch, registry);
    resolved.set(ch.id, r);
    if (r.status === 'mapped') {
      const file = `${slugify(r.subject)}-${slugify(r.chapter)}-pyq.json`;
      if (!byFile.has(file)) byFile.set(file, []);
      byFile.get(file).push(ch.id);
    }
  }

  const bankQuestions = new Map(); // file -> questions[]
  const bankMeta = new Map();      // file -> {subject, chapter, sourceChapters[]}
  const pool = async (items, worker, size = 4) => {
    let i = 0;
    await Promise.all(Array.from({ length: size }, async () => {
      while (i < items.length) { const x = items[i++]; await worker(x); }
    }));
  };

  await pool(selected, async ch => {
    const r = resolved.get(ch.id);
    const row = { id: ch.id, name: ch.name, subj: ch.subj, cls: ch.cls, status: r.status, via: r.via || '', sourceCount: 0, converted: 0, skipped: {} };
    if (r.status === 'mapped') { row.subject = r.subject; row.chapter = r.chapter; row.file = `${slugify(r.subject)}-${slugify(r.chapter)}-pyq.json`; if (ch.id === 'atoms') row.file += ' + physics-nuclei-pyq.json (split)'; }
    if (r.status === 'unmapped') { row.reason = r.reason; row.suggestions = (r.suggestions || []).map(s => `${s.c} (${s.score})`); report.unmapped.push(row); }
    if (r.status === 'ambiguous') { row.candidates = r.candidates; report.unmapped.push(row); }
    report.chapters.push(row);
    if (r.status !== 'mapped') return;

    let list;
    try {
      const raw = await fetchJson(`${SOURCE_BASE}/data/${ch.id}.json`);
      list = Array.isArray(raw) ? raw : raw?.questions || [];
    } catch (e) {
      row.error = `fetch failed: ${e.message}`;
      return;
    }
    row.sourceCount = list.length;
    report.totals.sourceQuestions += list.length;
    const isAtoms = ch.id === 'atoms';
    const ensureBank = (file, chapter) => {
      if (!bankQuestions.has(file)) { bankQuestions.set(file, []); bankMeta.set(file, { subject: r.subject, chapter, sourceChapters: [] }); }
      if (!bankMeta.get(file).sourceChapters.includes(ch.id)) bankMeta.get(file).sourceChapters.push(ch.id);
    };
    ensureBank(row.file.split(' ')[0], r.chapter);
    const merged = isAtoms ? true : (byFile.get(row.file.split(' ')[0])?.length || 0) > 1;
    for (const mzq of list) {
      const target = isAtoms ? classifyAtoms(mzq) : r.chapter;
      const file = isAtoms ? `${slugify(r.subject)}-${slugify(target)}-pyq.json` : row.file;
      ensureBank(file, target);
      const { q, skip, sample } = await convertQuestion(mzq, { images, shape, targetChapter: target, mergedNames: merged });
      if (q) {
        bankQuestions.get(file).push(q); row.converted++; report.totals.converted++;
        if (isAtoms) { row.split ||= {}; row.split[target] = (row.split[target] || 0) + 1; }
      }
      else {
        row.skipped[skip] = (row.skipped[skip] || 0) + 1;
        report.totals.skipped++;
        report.skipReasons[skip] = (report.skipReasons[skip] || 0) + 1;
        (report.skipSamples[skip] ||= []).length < 3 && report.skipSamples[skip].push({ chapter: ch.id, ...sample });
      }
    }
  });

  for (const [file, list] of [...bankQuestions.entries()].sort()) {
    const meta = bankMeta.get(file);
    const bank = {
      sourceId: 'pyq',
      sourceLabel: 'PYQ',
      exercise: 'pyq',
      exerciseLabel: 'JEE Main PYQ (2002–2026)',
      chapter: meta.chapter,
      subject: meta.subject,
      importSource: `${SOURCE_BASE}/ (Team MEDZENITH JEE Main PYQ Portal), chapters: ${meta.sourceChapters.join(', ')}`,
      questions: list,
    };
    writeFileSync(path.join(ROOT, 'data', file), JSON.stringify(bank, null, 1) + '\n');
    if (meta.sourceChapters.length > 1) report.merged.push({ file, sourceChapters: meta.sourceChapters, questions: list.length });
  }

  report.shape = shape;
  report.images = { ...images.stats, failures: images.failures };
  writeFileSync(path.join(ROOT, REPORT_REL), renderReport(report));
  return report;
}

function renderReport(r) {
  const lines = [];
  lines.push('# MedZenith JEE Main PYQ import report', '');
  lines.push(`Generated: ${r.when} · Source: ${r.source} (Team MEDZENITH JEE Main PYQ Portal, JEE Main PYQs 2002–2026)`, '');
  lines.push('> Written by scripts/import-medzenith-pyq.mjs. Banks: data/<subject>-<chapter>-pyq.json (source `pyq`).', '');
  lines.push(`- Source questions seen: **${r.totals.sourceQuestions}**`);
  lines.push(`- Converted into PYQ sets: **${r.totals.converted}**`);
  lines.push(`- Skipped: **${r.totals.skipped}**`, '');
  if (Object.keys(r.skipReasons).length) {
    lines.push('## Skipped by reason', '', '| Reason | Count |', '|---|---:|');
    for (const [k, v] of Object.entries(r.skipReasons).sort((a, b) => b[1] - a[1])) lines.push(`| ${k} | ${v} |`);
    lines.push('');
    for (const [reason, samples] of Object.entries(r.skipSamples)) {
      lines.push(`### Samples: ${reason}`, '');
      for (const s of samples) lines.push(`- \`${s.chapter}\` id=${s.id} on=${s.on} s=${s.s} yr=${s.yr} ans=${JSON.stringify(s.ans)} t=${s.t} — ${String(s.stem).slice(0, 160)}${s.opts ? `\n  opts: ${String(s.opts).slice(0, 220)}` : ''}`);
      lines.push('');
    }
  }
  const sh = r.shape;
  lines.push('## Source shape statistics', '',
    `- Sections: ${JSON.stringify(sh.sections)}`,
    `- Stem kinds: ${JSON.stringify(sh.stemKinds)}`,
    `- Stem block types: ${JSON.stringify(sh.blockTypes)}`,
    `- Option counts: ${JSON.stringify(sh.optionCounts)}`,
    `- Answer forms: ${JSON.stringify(sh.ansForms)}`,
    `- multi flag: ${sh.multiFlag}; multi-letter answers: ${sh.multiLetter}`,
    `- Match tables: ${sh.matchTables}; stem images: ${sh.stemImages}; option images: ${sh.optionImages}`,
    `- Missing/empty solutions: ${sh.missingExp}`,
    `- HTML conversions: frac=${sh.html.frac} sub=${sh.html.sub} sup=${sh.html.sup} br=${sh.html.br} entities=${sh.html.entities} tagsStripped=${sh.html.tagsStripped} unknownEntities=${JSON.stringify(sh.html.unknownEntities)}`,
    `- Bonus-answer questions converted (any option accepted): ${sh.bonus}`, '');
  if (sh.tableBlockSamples?.length) lines.push(`Table-block samples:\n\n${sh.tableBlockSamples.map(s => `- \`${s}\``).join('\n')}\n`);
  if (sh.unknownBlockSamples?.length) lines.push(`Unknown-block samples:\n\n${sh.unknownBlockSamples.map(s => `- \`${s}\``).join('\n')}\n`);
  if (sh.missingOptSamples?.length) lines.push(`Missing-options question samples (full source shape, data URIs scrubbed):\n\n${sh.missingOptSamples.map(s => `- \`${s}\``).join('\n')}\n`);
  lines.push(`Inline-options recovery: tried ${sh.inlineOpts.tried}, recovered ${sh.inlineOpts.ok}.`, '');
  if (sh.inlineOptSamples?.length) lines.push(`Inline-options samples:\n\n${sh.inlineOptSamples.map(s => `- stem tail: \`${s.stemTail}\` | options: ${JSON.stringify(s.options)}`).join('\n')}\n`);
  lines.push('## Figures', '',
    `- data-URI images stored: ${r.images.dataUri}; downloaded: ${r.images.downloaded}; failed: ${r.images.failed}`,
    `- Unique files in images/medzenith-pyq/: ${r.images.uniqueFiles} (${(r.images.bytes / 1048576).toFixed(2)} MB)`, '');
  if (r.images.failures?.length) lines.push(`Figure failures (first ${r.images.failures.length}):\n\n${r.images.failures.map(f => `- ${f}`).join('\n')}\n`);
  if (r.merged.length) {
    lines.push('## Merged source chapters (one EduPulse file)', '');
    for (const m of r.merged) lines.push(`- \`${m.file}\` <- ${m.sourceChapters.join(', ')} (${m.questions} questions)`);
    lines.push('');
  }
  if (r.unmapped.length) {
    lines.push('## Unmapped / ambiguous source chapters (not imported)', '',
      'Add an entry to CHAPTER_OVERRIDES in scripts/import-medzenith-pyq.mjs, then re-run.', '');
    for (const u of r.unmapped) {
      lines.push(`- \`${u.id}\` ${u.name} (${u.subj}, class ${u.cls}) — ${u.status}${u.reason ? `: ${u.reason}` : ''}${u.candidates ? `; candidates: ${u.candidates.join(' | ')}` : ''}${u.suggestions?.length ? `; closest: ${u.suggestions.join(', ')}` : ''}`);
    }
    lines.push('');
  }
  lines.push('## Per-chapter results', '', '| Source id | Name | Target | Source n | Converted | Skipped |', '|---|---|---|---:|---:|---|');
  for (const c of [...r.chapters].sort((a, b) => a.subj.localeCompare(b.subj) || a.name.localeCompare(b.name))) {
    const skipTxt = Object.entries(c.skipped).map(([k, v]) => `${k}:${v}`).join(', ');
    lines.push(`| ${c.id} | ${c.name} | ${c.file || `**${c.status}**`} | ${c.sourceCount} | ${c.converted}${c.split ? ` (split: ${Object.entries(c.split).map(([k, v]) => `${k}=${v}`).join(', ')})` : ''} | ${skipTxt}${c.error ? ` error: ${c.error}` : ''} |`);
  }
  lines.push('');
  return lines.join('\n');
}

// ---------- Self-test with fixtures captured from the live source ----------
async function selfTest() {
  const registry = parseRegistry(readFileSync(path.join(ROOT, 'index.html'), 'utf8'));
  const assert = (cond, msg) => { if (!cond) throw new Error(`self-test failed: ${msg}`); };
  assert(registry.Physics.includes('Units and Measurements'), 'registry parse');
  const r1 = resolveChapter({ id: 'units', subj: 'phy', name: 'Units and Measurements' }, registry);
  assert(r1.status === 'mapped' && r1.chapter === 'Units and Measurements', 'units mapping');
  const r2 = resolveChapter({ id: 'vectors', subj: 'phy', name: 'Vector Algebra' }, registry);
  assert(r2.status === 'mapped' && r2.chapter === 'Basic Mathematics and Vectors', 'vectors override');

  const dir = path.join(tmpdir(), `mz-selftest-${Date.now()}`);
  const images = new ImageStore(dir);
  const shape = newShapeStats();
  const ctx = { images, shape, targetChapter: 'Units and Measurements', mergedNames: false };

  // Fixture 1: live units Q1 (Section A, letter answer, header boilerplate in exp)
  const q1 = await convertQuestion({
    id: 1, cid: 'units', cn: 'Units and Measurements', cs: 'U&M', on: 1, s: 'A',
    t: 'JEE Main 2026 (Online) 8th April Evening Shift', yr: 2026,
    stem: { blocks: [{ type: 'text', content: 'A new unit (α) of length is chosen such that it is equal to the speed of light in vacuum. What is the distance between Venus and Earth in terms of α units if light takes 6 min. 40 s to cover this distance?' }] },
    opts: { A: { text: '200α', imgs: [] }, B: { text: '400α', imgs: [] }, C: { text: '300α', imgs: [] }, D: { text: '500α', imgs: [] } },
    ans: 'B',
    exp: 'Q1. (JEE Main 2026 (Online) 8th April Evening Shift)\n⇒ Correct Answer: (B)\nStep 1: t = 400 s.',
    multi: false,
  }, ctx);
  assert(q1.q && q1.q.a === 2, 'Q1 answer B -> a=2 (1-based)');
  assert(q1.q.s.startsWith('Step 1'), 'Q1 exp header stripped');
  assert(q1.q.year === 2026 && q1.q.exam.includes('2026'), 'Q1 year/exam');

  // Fixture 2: live units Q4 (match table)
  const q4 = await convertQuestion({
    id: 4, cid: 'units', cn: 'Units and Measurements', on: 4, s: 'A', t: 'JEE Main 2026 (Online) 6th April Evening Shift', yr: 2026,
    stem: { intro: 'Match List - I with List - II.', match_table: { h1: 'List - I', h2: 'List - II', rows: [{ l_label: 'A.', l_text: 'Boltzmann constant', r_label: 'I.', r_text: '[M−1 L3 T−2]' }] }, outro: 'Choose the correct answer from the options given below :' },
    opts: { A: { text: 'A-I', imgs: [] }, B: { text: 'A-IV, B-III, C-II, D-I', imgs: [] }, C: { text: 'A-III, B-IV, C-II, D-I', imgs: [] }, D: { text: 'A-II, B-I, C-IV, D-III', imgs: [] } },
    ans: 'C', exp: 'Q4. (JEE Main 2026 (Online) 6th April Evening Shift)\n⇒ Correct Answer: (C)\nStep 1: ...', multi: false,
  }, ctx);
  assert(q4.q && q4.q.table?.headers[0] === 'List - I' && q4.q.table.rows[0][0].startsWith('A.'), 'Q4 match table');
  assert(q4.q.q.includes('Match List') && q4.q.q.includes('Choose the correct'), 'Q4 intro/outro');

  // Fixture 3: stem image (1x1 png data URI) + option image
  const png = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8Xw8AAwMCAO+ip1sAAAAASUVORK5CYII=';
  const q3 = await convertQuestion({
    id: 99, cid: 'units', cn: 'Units and Measurements', on: 99, s: 'A', t: 'JEE Main 2026', yr: 2026,
    stem: { blocks: [{ type: 'text', content: 'Consider the reaction.' }, { type: 'img', src: png }] },
    opts: { A: { text: '', imgs: [png] }, B: { text: 'B option', imgs: [] } },
    ans: 'B', exp: 'Step 1: done.', multi: false,
  }, ctx);
  assert(q3.q && typeof q3.q.img === 'string' && q3.q.img.startsWith('medzenith-pyq/'), 'Q3 stem image ref carries folder prefix');
  assert(q3.q.optionImages?.[0]?.length === 1 && q3.q.optionImages[0][0] === q3.q.img, 'Q3 option image deduped to same ref');
  assert(existsSync(path.join(dir, `${q3.q.img.split('/').pop()}.png`)), 'Q3 image file written');

  // Fixture 4: Section B integer answer without options -> skipped, not invented
  const q5 = await convertQuestion({
    id: 100, cid: 'units', cn: 'Units and Measurements', on: 100, s: 'B', t: 'JEE Main 2024', yr: 2024,
    stem: { blocks: [{ type: 'text', content: 'Find the value of x.' }] },
    opts: {}, ans: '7', exp: 'Q100. (JEE Main 2024)\n⇒ Correct Answer: (7)\nStep 1: x=7.', multi: false,
  }, ctx);
  assert(q5.skip === 'numerical-no-options', `Q5 numeric skipped (got ${q5.skip})`);

  // Fixture 6: frac spans + sup/sub + entity in solution header (&rArr;)
  const q6 = await convertQuestion({
    id: 2, cid: 'units', cn: 'Units and Measurements', on: 2, s: 'A', t: 'JEE Main 2026 (Online) 8th April Evening Shift', yr: 2026,
    stem: { blocks: [{ type: 'text', content: 'Consider H =<span class="frac"><span class="num">x<sup>p</sup> ε<sup>q</sup></span><span class="den">t<sup>s</sup></span></span> and k<sub>B</sub> &amp; m<sub>1</sub>.' }] },
    opts: { A: { text: '1', imgs: [] }, B: { text: '2', imgs: [] } },
    ans: 'A', exp: 'Q2. (JEE Main 2026 (Online) 8th April Evening Shift)\n&rArr; Correct Answer: (A)\nStep 1: done.', multi: false,
  }, ctx);
  assert(q6.q && q6.q.q.includes('$\\frac{x^{p} ε^{q}}{t^{s}}$'), `Q6 frac converted (got: ${q6.q?.q})`);
  assert(!q6.q.q.includes('<span') && q6.q.q.includes('k_{B}') && q6.q.q.includes('m₁') && q6.q.q.includes('&'), 'Q6 sub/entity cleaned');
  assert(q6.q.s.startsWith('Step 1'), 'Q6 entity-header stripped');

  // Fixture 7: stmt_box + bonus answer
  const q7 = await convertQuestion({
    id: 7, cid: 'units', cn: 'Units and Measurements', on: 7, s: 'A', t: 'JEE Main 2020', yr: 2020,
    stem: { blocks: [{ type: 'stmt_box', items: [{ type: 'text', content: 'Assertion : X is true.' }, { type: 'text', content: 'Reason : Y is true.' }] }, { type: 'text', content: 'Choose the correct option:' }] },
    opts: { A: { text: 'Both correct', imgs: [] }, B: { text: 'A correct', imgs: [] } },
    ans: 'Bonus', exp: 'Step 1: bonus question.', multi: false,
  }, ctx);
  assert(q7.q && q7.q.q.includes('Assertion : X is true.') && q7.q.q.includes('Reason : Y is true.'), 'Q7 stmt_box text kept');
  assert(q7.q.acceptedCorrect?.length === 2 && q7.q.a === 1, 'Q7 bonus accepts any option');

  // Fixture 8: options written inline in the stem (opts:{})
  const q8 = await convertQuestion({
    id: 8, cid: 'solids', cn: 'Mechanical Properties of Solids', on: 8, s: 'A', t: 'JEE Main 2025', yr: 2025,
    stem: { blocks: [{ type: 'text', content: 'The angular displacement would be : (A)<span class="frac"><span class="num">1</span><span class="den">1160π</span></span> (B) 2π (C) 3π (D) 4π' }] },
    opts: {}, ans: 'C', exp: 'Step 1: done.', multi: false,
  }, ctx);
  assert(q8.q && q8.q.a === 3 && q8.q.o.length === 4 && q8.q.o[0].includes('\\frac{1}{1160π}'), `Q8 inline options recovered (got: ${JSON.stringify(q8.q || q8.sample)})`);
  assert(!q8.q.q.includes('(A)'), 'Q8 stem no longer carries options');

  // Fixture 9: inline-looking markers but long prose tail -> must NOT extract
  const q9 = await convertQuestion({
    id: 9, cid: 'solids', cn: 'Mechanical Properties of Solids', on: 9, s: 'A', t: 'JEE Main 2025', yr: 2025,
    stem: { blocks: [{ type: 'text', content: 'A figure shows the setup with (A) block (B) wedge (C) pulley (D) and the attached string passes over it while some mass hangs freely at the end of the rope in the diagram. What is the acceleration of the system when released from rest?' }] },
    opts: {}, ans: 'B', exp: 'Step 1: done.', multi: false,
  }, ctx);
  assert(q9.skip === 'missing-options', `Q9 prose tail not extracted (got ${q9.skip || 'converted!'})`);

  console.log('PASS import-medzenith-pyq self-test');
}

const args = process.argv.slice(2);
if (args.includes('--self-test')) {
  await selfTest();
} else {
  const onlyArg = args.find(a => a.startsWith('--only='));
  const only = onlyArg ? onlyArg.slice('--only='.length).split(',').map(s => s.trim()).filter(Boolean) : null;
  const report = await importAll({ only });
  console.log(`Imported ${report.totals.converted} questions (${report.totals.skipped} skipped) from ${report.chapters.filter(c => c.status === 'mapped').length} mapped chapters; ${report.unmapped.length} unmapped/ambiguous.`);
  console.log(`Report: ${REPORT_REL}`);
}
