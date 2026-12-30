#!/usr/bin/env node
// Import Dr NK Sharma Masterclass (NCERT Biology) chapter quizzes into
// EduPulse Practice banks.
//
// Source: https://masterclassdrnksharmamedzenith.netlify.app/
//   - Chapter list + titles are hard-coded in the site's index.html.
//   - Quizzes live in the public Firestore collection `chapters`
//     (project dr-nk-sharma-masterclass-d9ae4), readable via the Firestore
//     REST API with the site's public web apiKey (firebase-config.js).
//   - Each published doc carries either:
//       a) questionsJson — a JSON array of {n,q,o,a,e,st,tb,tail,img,note}
//          plus sectionsJson [[startNo, title, colour], ...], or
//       b) htmlContent — a self-contained quiz HTML whose inline script
//          builds the same question objects (RAW/RAWn arrays via Qn(...)
//          calls + KEYn answer maps, IMGS figure table, SECTIONSn).
//     The htmlContent variant is executed in a stubbed Node vm (data segment
//     only, no network/fs) so its own assembly mapping (e.g. {{IMG:key|alt}}
//     option-image substitution) is applied faithfully.
//
// Output: one bank per mapped chapter under data/biology-<chapter>-nksharma.json,
// figures extracted to images/nksharma/<sha1-20>[.svg], plus
// NKSHARMA-IMPORT-REPORT.md. Regenerate data/practice-bank-index.json afterwards
// with scripts/generate-practice-bank-index.mjs --write.
//
// Usage:
//   node scripts/import-nksharma-masterclass.mjs [--only=11_2,12_6]
//        [--from=path/to/firestore-chapters.json] [--self-test]

import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = 'https://masterclassdrnksharmamedzenith.netlify.app';
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';
const IMG_DIR_REL = 'images/nksharma';
const SOURCE_ID = 'nksharma';
const SOURCE_LABEL = 'NK Sharma Masterclass';
const EXERCISE = 'nksharma';
const EXERCISE_LABEL = 'Dr NK Sharma Masterclass';
const REPORT_FILE = 'NKSHARMA-IMPORT-REPORT.md';

// Source chapter key `${class}_${chNum}` -> EduPulse chapter + bank file slug.
const CHAPTER_MAP = {
  '11_1': { chapter: 'Diversity in the Living World', file: 'biology-diversity-in-the-living-world-nksharma.json' },
  '11_2': { chapter: 'Biological Classification', file: 'biology-biological-classification-nksharma.json' },
  '11_3': { chapter: 'Plant Kingdom', file: 'biology-plant-kingdom-nksharma.json' },
  '11_4': { chapter: 'Animal Kingdom', file: 'biology-animal-kingdom-nksharma.json' },
  '11_5': { chapter: 'Morphology and Anatomy of Flowering Plants', file: 'biology-morphology-and-anatomy-of-flowering-plants-nksharma.json' },
  '11_6': { chapter: 'Morphology and Anatomy of Flowering Plants', file: 'biology-morphology-and-anatomy-of-flowering-plants-nksharma.json' },
  '11_7': { chapter: 'Structural Organisation in Animals', file: 'biology-structural-organisation-in-animals-nksharma.json' },
  '11_8': { chapter: 'Cell: The Unit of Life', file: 'biology-cell-the-unit-of-life-nksharma.json' },
  '11_9': { chapter: 'Biomolecules', file: 'biology-biomolecules-nksharma.json' },
  '11_10': { chapter: 'Cell Cycle and Cell Division', file: 'biology-cell-cycle-and-cell-division-nksharma.json' },
  '11_11': { chapter: 'Photosynthesis in Plants', file: 'biology-photosynthesis-in-plants-nksharma.json' },
  '11_12': { chapter: 'Respiration in Plants', file: 'biology-respiration-in-plants-nksharma.json' },
  '11_13': { chapter: 'Plant Growth and Development', file: 'biology-plant-growth-and-development-nksharma.json' },
  '11_14': { chapter: 'Breathing and Exchange of Gases', file: 'biology-breathing-and-exchange-of-gases-nksharma.json' },
  '11_15': { chapter: 'Body Fluids and Circulation', file: 'biology-body-fluids-and-circulation-nksharma.json' },
  '11_16': { chapter: 'Excretory Products and their Elimination', file: 'biology-excretory-products-and-their-elimination-nksharma.json' },
  '11_17': { chapter: 'Locomotion and Movement', file: 'biology-locomotion-and-movement-nksharma.json' },
  '11_18': { chapter: 'Neural Control and Coordination', file: 'biology-neural-control-and-coordination-nksharma.json' },
  '11_19': { chapter: 'Chemical Coordination and Integration', file: 'biology-chemical-coordination-and-integration-nksharma.json' },
  '12_1': { chapter: 'Sexual Reproduction in Flowering Plants', file: 'biology-sexual-reproduction-in-flowering-plants-nksharma.json' },
  '12_2': { chapter: 'Human Reproduction', file: 'biology-human-reproduction-nksharma.json' },
  '12_3': { chapter: 'Reproductive Health', file: 'biology-reproductive-health-nksharma.json' },
  '12_4': { chapter: 'Principles of Inheritance and Variation', file: 'biology-principles-of-inheritance-and-variation-nksharma.json' },
  '12_5': { chapter: 'Molecular Basis of Inheritance', file: 'biology-molecular-basis-of-inheritance-nksharma.json' },
  '12_6': { chapter: 'Evolution', file: 'biology-evolution-nksharma.json' },
  '12_7': { chapter: 'Human Health and Disease', file: 'biology-human-health-and-disease-nksharma.json' },
  '12_8': { chapter: 'Microbes in Human Welfare', file: 'biology-microbes-in-human-welfare-nksharma.json' },
  '12_9': { chapter: 'Biotechnology: Principles and Processes', file: 'biology-biotechnology-principles-and-processes-nksharma.json' },
  '12_10': { chapter: 'Biotechnology and its Applications', file: 'biology-biotechnology-and-its-applications-nksharma.json' },
  '12_11': { chapter: 'Organisms and Populations', file: 'biology-organisms-and-populations-nksharma.json' },
  '12_12': { chapter: 'Ecosystem', file: 'biology-ecosystem-nksharma.json' },
  '12_13': { chapter: 'Biodiversity and Conservation', file: 'biology-biodiversity-and-conservation-nksharma.json' },
};

// ---------- HTTP helpers ----------
async function fetchText(url, tries = 3) {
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

// ---------- Firestore REST ----------
function undecorate(v) {
  if (!v || typeof v !== 'object') return v;
  if ('stringValue' in v) return v.stringValue;
  if ('integerValue' in v) return Number(v.integerValue);
  if ('booleanValue' in v) return v.booleanValue;
  if ('doubleValue' in v) return v.doubleValue;
  if ('timestampValue' in v) return v.timestampValue;
  if ('arrayValue' in v) return (v.arrayValue.values || []).map(undecorate);
  if ('mapValue' in v) {
    const o = {};
    for (const [k, val] of Object.entries(v.mapValue.fields || {})) o[k] = undecorate(val);
    return o;
  }
  return v;
}
function undecorateDoc(doc) {
  const f = {};
  for (const [k, v] of Object.entries(doc.fields || {})) f[k] = undecorate(v);
  return f;
}

async function fetchFirestoreChapters() {
  const cfgText = await fetchText(`${SITE}/firebase-config.js`);
  const apiKey = /apiKey:\s*"([^"]+)"/.exec(cfgText)?.[1];
  const projectId = /projectId:\s*"([^"]+)"/.exec(cfgText)?.[1] || 'dr-nk-sharma-masterclass-d9ae4';
  if (!apiKey) throw new Error('could not read apiKey from firebase-config.js');
  const url = `https://firestore.googleapis.com/v1/projects/${projectId}/databases/(default)/documents/chapters?key=${apiKey}`;
  const raw = JSON.parse(await fetchText(url));
  return { projectId, docs: (raw.documents || []).map(d => ({ id: (d.name || '').split('/').pop(), fields: undecorateDoc(d) })) };
}

// ---------- Figure store (content-addressed) ----------
const MIME_EXT = { 'image/webp': 'webp', 'image/png': 'png', 'image/jpeg': 'jpg', 'image/jpg': 'jpg', 'image/gif': 'gif', 'image/svg+xml': 'svg', 'image/avif': 'avif', 'image/bmp': 'bmp' };
class ImageStore {
  constructor(dirAbs) {
    this.dir = dirAbs;
    this.byHash = new Map();
    this.stats = { dataUri: 0, downloaded: 0, failed: 0, uniqueFiles: 0, bytes: 0 };
    this.failures = [];
    mkdirSync(dirAbs, { recursive: true });
  }
  async store(src) {
    try {
      let buf, ext;
      const dataUri = /^data:([^;,]+)((?:;[^,]*)?),([\s\S]*)$/.exec(String(src || '').trim());
      if (dataUri) {
        this.stats.dataUri++;
        ext = MIME_EXT[dataUri[1].toLowerCase()] || 'png';
        if (dataUri[2] && dataUri[2].includes('base64')) buf = Buffer.from(dataUri[3], 'base64');
        else { try { buf = Buffer.from(decodeURIComponent(dataUri[3]), 'utf8'); } catch { buf = Buffer.from(dataUri[3], 'utf8'); } }
      } else if (/^https?:\/\//i.test(String(src || ''))) {
        const r = await fetch(src, { headers: { 'user-agent': UA }, signal: AbortSignal.timeout(60000) });
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        this.stats.downloaded++;
        buf = Buffer.from(await r.arrayBuffer());
        ext = MIME_EXT[(r.headers.get('content-type') || '').split(';')[0].trim()] || (String(src).match(/\.([a-z0-9]+)(?:\?|$)/i)?.[1] || 'png').toLowerCase();
        if (ext === 'jpeg') ext = 'jpg';
      } else {
        throw new Error(`unsupported image src shape: ${String(src).slice(0, 60)}`);
      }
      if (!buf?.length) throw new Error('empty image payload');
      const hash = createHash('sha1').update(buf).digest('hex').slice(0, 20);
      const ref = ext === 'svg' ? `nksharma/${hash}.svg` : `nksharma/${hash}`;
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

// ---------- Source HTML -> EduPulse text conventions ----------
// EduPulse practice rendering escapes raw HTML in plain segments and renders
// $...$ via KaTeX, so source markup must be converted, not passed through:
//   <sub>x</sub>/<sup>x</sup> -> Unicode sub/superscripts when mappable, else _{x}/^{x}
//   entities (&deg; &rsquo; &#945; ...) -> decoded characters
//   <br> -> newline; any other tag -> stripped (inner text kept)
const SUB_MAP = { '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄', '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉', 'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ', 'k': 'ₖ', 'l': 'ₗ', 'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ', 'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ', 'u': 'ᵤ', 'v': 'ᵥ', 'x': 'ₓ', '+': '₊', '-': '₋', '−': '₋', '=': '₌', '(': '₍', ')': '₎' };
const SUP_MAP = { '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '+': '⁺', '-': '⁻', '−': '⁻', '=': '⁼', '(': '⁽', ')': '⁾', 'n': 'ⁿ', 'i': 'ⁱ', 'x': 'ˣ', 'p': 'ᵖ', 'b': 'ᵇ', 'd': 'ᵈ', 'e': 'ᵉ', 'g': 'ᵍ', 'h': 'ʰ', 'j': 'ʲ', 'k': 'ᵏ', 'l': 'ˡ', 'm': 'ᵐ', 'o': 'ᵒ', 'r': 'ʳ', 's': 'ˢ', 't': 'ᵗ', 'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ', 'y': 'ʸ', 'z': 'ᶻ', 'c': 'ᶜ', 'f': 'ᶠ' };
const NAMED_ENTITIES = {
  amp: '&', lt: '__LT__', gt: '__GT__', quot: '"', apos: "'", nbsp: ' ',
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', zeta: 'ζ', eta: 'η', theta: 'θ', iota: 'ι', kappa: 'κ', lambda: 'λ', mu: 'μ', nu: 'ν', xi: 'ξ', omicron: 'ο', pi: 'π', rho: 'ρ', sigmaf: 'ς', sigma: 'σ', tau: 'τ', upsilon: 'υ', phi: 'φ', chi: 'χ', psi: 'ψ', omega: 'ω',
  Alpha: 'Α', Beta: 'Β', Gamma: 'Γ', Delta: 'Δ', Epsilon: 'Ε', Zeta: 'Ζ', Eta: 'Η', Theta: 'Θ', Iota: 'Ι', Kappa: 'Κ', Lambda: 'Λ', Mu: 'Μ', Nu: 'Ν', Xi: 'Ξ', Omicron: 'Ο', Pi: 'Π', Rho: 'Ρ', Sigma: 'Σ', Tau: 'Τ', Upsilon: 'Υ', Phi: 'Φ', Chi: 'Χ', Psi: 'Ψ', Omega: 'Ω',
  lsquo: '‘', rsquo: '’', ldquo: '“', rdquo: '”', sbquo: '‚', bdquo: '„', ndash: '–', mdash: '—',
  rArr: '⇒', lArr: '⇐', hArr: '⇔', uarr: '↑', darr: '↓', rarr: '→', larr: '←', harr: '↔', hellip: '…', middot: '·', deg: '°', plusmn: '±', times: '×', divide: '÷', minus: '−', infin: '∞', ne: '≠', le: '≤', ge: '≥', asymp: '≈', prop: '∝', radic: '√', cap: '∩', cup: '∪', sub: '⊂', sup: '⊃', oplus: '⊕', otimes: '⊗', perp: '⊥', prime: '′', Prime: '″', ohm: 'Ω', micro: 'µ', ang: '∠', triangle: '△', therefore: '∴', because: '∵', sim: '∼', cong: '≅', sum: '∑', prod: '∏', int: '∫', part: '∂', nabla: '∇', euro: '€', pound: '£', yen: '¥', cent: '¢', copy: '©', reg: '®', trade: '™',
  agrave: 'à', aacute: 'á', acirc: 'â', atilde: 'ã', auml: 'ä', aring: 'å', aelig: 'æ', ccedil: 'ç',
  egrave: 'è', eacute: 'é', ecirc: 'ê', euml: 'ë', igrave: 'ì', iacute: 'í', icirc: 'î', iuml: 'ï',
  ntilde: 'ñ', ograve: 'ò', oacute: 'ó', ocirc: 'ô', otilde: 'õ', ouml: 'ö', oslash: 'ø',
  ugrave: 'ù', uacute: 'ú', ucirc: 'û', uuml: 'ü', yacute: 'ý', yuml: 'ÿ', szlig: 'ß',
  Agrave: 'À', Aacute: 'Á', Acirc: 'Â', Atilde: 'Ã', Auml: 'Ä', Aring: 'Å', AElig: 'Æ', Ccedil: 'Ç',
  Egrave: 'È', Eacute: 'É', Ecirc: 'Ê', Euml: 'Ë', Igrave: 'Ì', Iacute: 'Í', Icirc: 'Î', Iuml: 'Ï',
  Ntilde: 'Ñ', Ograve: 'Ò', Oacute: 'Ó', Ocirc: 'Ô', Otilde: 'Õ', Ouml: 'Ö', Oslash: 'Ø',
  Ugrave: 'Ù', Uacute: 'Ú', Ucirc: 'Û', Uuml: 'Ü', Yacute: 'Ý', sect: '§', para: '¶', dagger: '†', Dagger: '‡', permil: '‰', lsaquo: '‹', rsaquo: '›', bull: '•', dagger: '†',
};
function decodeEntities(s, stats) {
  return String(s ?? '')
    .replace(/&#(\d+);/g, (m, n) => { stats && stats.entities++; try { return String.fromCodePoint(Number(n)); } catch { return m; } })
    .replace(/&#x([0-9a-fA-F]+);/g, (m, n) => { stats && stats.entities++; try { return String.fromCodePoint(parseInt(n, 16)); } catch { return m; } })
    .replace(/&([A-Za-z][A-Za-z0-9]+);/g, (m, name) => {
      if (stats) stats.entities++;
      if (Object.prototype.hasOwnProperty.call(NAMED_ENTITIES, name)) return NAMED_ENTITIES[name];
      if (stats) stats.unknownEntities[name] = (stats.unknownEntities[name] || 0) + 1;
      return '';
    });
}
function cleanText(s, stats) {
  let t = String(s ?? '');
  t = t.replace(/<br\s*\/?>/gi, () => { if (stats) stats.br++; return '\n'; });
  const conv = (kind, map) => (m, inner) => {
    if (stats) stats[kind]++;
    const content = decodeEntities(inner, stats).trim();
    if (content && [...content].every(ch => Object.prototype.hasOwnProperty.call(map, ch))) return [...content].map(ch => map[ch]).join('');
    return kind === 'sub' ? `_{${content}}` : `^{${content}}`;
  };
  t = t.replace(/<sub[^>]*>([^<]*)<\/sub>/gi, conv('sub', SUB_MAP));
  t = t.replace(/<sup[^>]*>([^<]*)<\/sup>/gi, conv('sup', SUP_MAP));
  t = t.replace(/<[^>]+>/g, () => { if (stats) stats.tagsStripped++; return ''; });
  t = decodeEntities(t, stats);
  t = t.replace(/[ \t]{2,}/g, ' ').replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
  return t.replace(/__LT__/g, '<').replace(/__GT__/g, '>');
}

// ---------- htmlContent extraction (stubbed vm) ----------
function extractHtmlQuestions(html) {
  // Script layouts vary by chapter: data (RAW/Qn/IMGS/SECTIONS) and the
  // CHAPTERS array may live in one <script> block (with Qn defined before
  // IMGS) or split across two blocks (data block, then a UI block that
  // starts with CHAPTERS). Concatenate every block up to and including
  // the CHAPTERS block — starting each at its earliest data marker and
  // truncating the CHAPTERS block right after the array — then execute
  // the data segment in the stubbed vm.
  const blocks = [...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/gi)].map(m => m[1]);
  const chBlockIdx = blocks.findIndex(b => b.includes('const CHAPTERS='));
  if (chBlockIdx < 0) throw new Error('htmlContent markers (const CHAPTERS) not found');
  const DATA_MARKERS = ['const IMGS=', 'const BOOKKEY', 'const RAW', 'function Q', 'const KEY', 'const SS=', 'const SC='];
  const segStart = (b, chPos) => {
    let m = -1;
    for (const mk of DATA_MARKERS) { const p = b.indexOf(mk); if (p >= 0 && (m < 0 || p < m)) m = p; }
    if (m < 0 || (chPos >= 0 && chPos < m)) m = chPos;
    return Math.max(0, m);
  };
  const parts = [];
  for (let i = 0; i <= chBlockIdx; i++) {
    const b = blocks[i];
    const chPos = b.indexOf('const CHAPTERS=');
    if (i < chBlockIdx) { parts.push(b.slice(segStart(b, -1))); continue; }
    let end = b.indexOf('/* Test duration', chPos);
    if (end < 0) { const nl = b.indexOf('\n];', chPos); end = nl >= 0 ? nl + 3 : b.length; }
    parts.push(b.slice(segStart(b, chPos), end));
  }
  const seg = parts.join('\n;\n');
  const anyEl = new Proxy(function () {}, {
    get(t, p) {
      if (p === Symbol.toPrimitive) return () => '';
      if (p === 'style') return {};
      if (p === 'dataset') return {};
      if (p === 'classList') return { add() {}, remove() {}, toggle() {}, contains: () => false };
      return anyEl;
    },
    set() { return true; },
    apply() { return anyEl; },
    construct() { return anyEl; },
  });
  const stub = () => anyEl;
  const ctx = {
    console,
    document: { getElementById: stub, querySelectorAll: () => [], querySelector: stub, createElement: stub, addEventListener: () => {}, removeEventListener: () => {}, hidden: false, body: anyEl, documentElement: anyEl },
    localStorage: { getItem: () => null, setItem: () => {}, removeItem: () => {} },
    location: { hash: '', href: '' },
    navigator: {},
    Blob: function () {},
    URL: { createObjectURL: () => '', revokeObjectURL: () => {} },
    setTimeout, clearTimeout, setInterval, clearInterval,
    requestAnimationFrame: () => 0,
    alert: () => {},
    fetch: () => Promise.reject(new Error('network disabled in vm extraction')),
  };
  ctx.window = ctx;
  ctx.globalThis = ctx;
  vm.createContext(ctx);
  vm.runInContext(seg + '\n;globalThis.__CH=CHAPTERS;globalThis.__IMGS=IMGS;', ctx, { timeout: 30000 });
  const chapters = ctx.__CH || [];
  if (!chapters.length) throw new Error('htmlContent yielded no CHAPTERS');
  const ch = chapters[0];
  return { questions: ch.questions || [], sections: normalizeSections(ch.sections), imgs: ctx.__IMGS || {}, name: ch.name || '' };
}
function normalizeSections(raw) {
  if (!Array.isArray(raw)) return [];
  const out = [];
  for (const s of raw) {
    if (Array.isArray(s)) {
      const start = Number(s[0]);
      const title = String(s[1] ?? '').trim();
      if (Number.isFinite(start) && title) out.push({ start, title });
    } else if (s && typeof s === 'object') {
      const start = Number(s.start ?? s.from ?? s.n);
      const title = String(s.title ?? s.name ?? '').trim();
      if (Number.isFinite(start) && title) out.push({ start, title });
    }
  }
  return out.sort((a, b) => a.start - b.start);
}
function topicFor(sections, n) {
  let topic = '';
  for (const s of sections) if (n >= s.start) topic = s.title;
  return topic;
}

// Extract {{IMG:key|alt}} tokens and <img src="..."> tags from a text fragment.
// Returns { text (tokens removed), srcs: [resolved sources] } — resolution of
// IMGS keys is the caller's job via resolveImgSrc.
function extractInlineImages(text, imgs) {
  const srcs = [];
  let t = String(text ?? '');
  const resolve = (raw) => {
    const v = String(raw || '').trim();
    if (!v) return null;
    if (v.startsWith('data:') || /^https?:\/\//i.test(v)) return v;
    if (imgs && Object.prototype.hasOwnProperty.call(imgs, v)) return imgs[v];
    return v; // unresolved shape; ImageStore will reject + count it
  };
  t = t.replace(/\{\{IMG:([^|}]+)(?:\|[^}]*)?\}\}/g, (m, k) => { const r = resolve(k); if (r) srcs.push(r); return ' '; });
  t = t.replace(/<img[^>]*\bsrc\s*=\s*"([^"]+)"[^>]*>/gi, (m, s) => { const r = resolve(s); if (r) srcs.push(r); return ' '; });
  t = t.replace(/<img[^>]*\bsrc\s*=\s*'([^']+)'[^>]*>/gi, (m, s) => { const r = resolve(s); if (r) srcs.push(r); return ' '; });
  return { text: t, srcs };
}

// ---------- Conversion ----------
const newStats = () => ({
  seen: 0, converted: 0, skipped: 0,
  skipReasons: {}, skipSamples: [],
  fields: { st: 0, tb: 0, tail: 0, stemImg: 0, optionImg: 0, note: 0 },
  html: { sub: 0, sup: 0, br: 0, entities: 0, tagsStripped: 0, unknownEntities: {} },
});
const bump = (o, k) => { o[k] = (o[k] || 0) + 1; };

async function convertQuestion(srcQ, ctx) {
  const { images, stats, chapterEntry, chapterKey, sections, imgs, seq } = ctx;
  const skip = (reason) => ({
    skip: reason,
    sample: { key: chapterKey, n: srcQ?.n, q: String(srcQ?.q ?? '').slice(0, 160), o: JSON.stringify(srcQ?.o ?? null).slice(0, 200), a: srcQ?.a, st: Array.isArray(srcQ?.st) ? srcQ.st.length : srcQ?.st, tb: !!srcQ?.tb, img: srcQ?.img ? String(srcQ.img).slice(0, 60) : null },
  });
  stats.seen++;
  if (!srcQ || typeof srcQ !== 'object') return skip('not-an-object');

  const srcN = Number(srcQ.n);
  const topic = topicFor(sections, Number.isFinite(srcN) ? srcN : seq) || SOURCE_LABEL;

  // --- options first (image extraction affects text) ---
  const rawOpts = Array.isArray(srcQ.o) ? srcQ.o : null;
  if (!rawOpts || rawOpts.length < 2 || rawOpts.length > 8) return skip('bad-options-count');
  const options = [];
  const optionImages = [];
  let anyOptionImg = false;
  for (const rawOpt of rawOpts) {
    const { text, srcs } = extractInlineImages(String(rawOpt ?? ''), imgs);
    const refs = [];
    for (const s of srcs) { const ref = await images.store(s); if (ref) refs.push(ref); }
    if (refs.length) { anyOptionImg = true; stats.fields.optionImg++; }
    optionImages.push(refs);
    options.push(cleanText(text, stats.html));
  }

  // --- stem ---
  const stemImgExtract = extractInlineImages(String(srcQ.q ?? ''), imgs);
  const stemParts = [];
  const qHead = cleanText(stemImgExtract.text, stats.html);
  if (qHead) stemParts.push(qHead);
  const stRows = Array.isArray(srcQ.st) ? srcQ.st : [];
  if (stRows.length) stats.fields.st++;
  for (const row of stRows) {
    let line = '';
    if (Array.isArray(row)) line = [cleanText(row[0] ?? '', stats.html), cleanText(row.slice(1).map(x => String(x ?? '')).join(' '), stats.html)].filter(Boolean).join(' ');
    else line = cleanText(row, stats.html);
    if (line) stemParts.push(line);
  }
  if (srcQ.tail && String(srcQ.tail).trim()) {
    stats.fields.tail++;
    const tail = cleanText(srcQ.tail, stats.html);
    if (tail) stemParts.push(tail);
  }
  const stem = stemParts.join('\n');
  if (!stem) return skip('empty-stem');
  if (stem.length > 4000) return skip('stem-too-long');

  // --- answer ---
  const a = Number(srcQ.a);
  if (!Number.isInteger(a) || a < 1 || a > options.length) return skip('answer-out-of-range');

  // empty option without image is fatal for the EduPulse loader
  for (let i = 0; i < options.length; i++) {
    if (!options[i] && !optionImages[i].length) return skip('empty-option-no-image');
  }

  // --- stem figure ---
  const imgRefs = [];
  for (const s of stemImgExtract.srcs) { const ref = await images.store(s); if (ref) imgRefs.push(ref); }
  if (srcQ.img) {
    const resolved = (typeof srcQ.img === 'string' && imgs && Object.prototype.hasOwnProperty.call(imgs, srcQ.img)) ? imgs[srcQ.img] : srcQ.img;
    const ref = await images.store(resolved);
    if (ref) imgRefs.push(ref);
  }
  if (imgRefs.length) stats.fields.stemImg++;

  // --- table ---
  let table;
  if (srcQ.tb && typeof srcQ.tb === 'object') {
    stats.fields.tb++;
    const headers = (Array.isArray(srcQ.tb.h) ? srcQ.tb.h : []).map(c => cleanText(c, stats.html));
    const rows = (Array.isArray(srcQ.tb.r) ? srcQ.tb.r : []).map(r => (Array.isArray(r) ? r : [r]).map(c => cleanText(c, stats.html)));
    if (headers.length || rows.length) table = { headers, rows };
  }

  // --- explanation (+ note) ---
  let sol = cleanText(srcQ.e ?? '', stats.html);
  if (srcQ.note && String(srcQ.note).trim()) {
    stats.fields.note++;
    sol = (sol ? sol + '\n' : '') + 'Note: ' + cleanText(srcQ.note, stats.html);
  }

  const question = {
    id: `nks-${chapterKey.replace('_', '')}-${Number.isFinite(srcN) ? srcN : seq}`,
    no: seq,
    q: stem,
    o: options,
    a,
  };
  if (sol) question.s = sol;
  question.c = chapterEntry.chapter;
  question.topic = topic;
  question.section = EXERCISE;
  question.source = SOURCE_ID;
  if (imgRefs.length) question.img = imgRefs;
  if (table) question.table = table;
  if (anyOptionImg) question.optionImages = optionImages;
  stats.converted++;
  return { question };
}

// ---------- Per-chapter import ----------
async function importChapter(doc, images, stats, only) {
  const f = doc.fields;
  const cls = Number(f.class);
  const chNum = Number(f.chNum);
  const key = `${cls}_${chNum}`;
  const entry = CHAPTER_MAP[key];
  const label = `${key} (${f.title || doc.id})`;
  if (f.isPublished !== true) {
    console.log(`skip ${label}: not published`);
    return { file: null, seen: 0, converted: 0, note: 'not published' };
  }
  if (!entry) {
    console.log(`skip ${label}: no EduPulse chapter mapping`);
    return { file: null, seen: 0, converted: 0, note: 'no chapter mapping' };
  }
  if (only && !only.has(key)) {
    console.log(`skip ${label}: --only filter`);
    return { file: null, seen: 0, converted: 0, note: '--only filter' };
  }

  let questions, sections, imgs = {}, format;
  if (f.questionsJson) {
    format = 'questionsJson';
    questions = JSON.parse(String(f.questionsJson));
    sections = normalizeSections(JSON.parse(String(f.sectionsJson || '[]')));
  } else if (f.htmlContent) {
    format = 'htmlContent';
    const ex = extractHtmlQuestions(String(f.htmlContent));
    questions = ex.questions;
    sections = ex.sections;
    imgs = ex.imgs;
  } else {
    console.log(`skip ${label}: no questionsJson/htmlContent`);
    return { file: null, seen: 0, converted: 0, note: 'no question payload' };
  }
  if (!Array.isArray(questions)) questions = [];

  const chapterStats = { seen: 0, converted: 0 };
  const out = [];
  let seq = 0;
  for (const srcQ of questions) {
    seq++;
    const res = await convertQuestion(srcQ, { images, stats, chapterEntry: entry, chapterKey: key, sections, imgs, seq });
    if (res.skip) {
      stats.skipped++;
      bump(stats.skipReasons, res.skip);
      if (stats.skipSamples.length < 25) stats.skipSamples.push({ reason: res.skip, ...res.sample });
    } else {
      out.push(res.question);
    }
  }
  chapterStats.seen = questions.length;
  chapterStats.converted = out.length;

  const bank = {
    sourceId: SOURCE_ID,
    sourceLabel: SOURCE_LABEL,
    exercise: EXERCISE,
    exerciseLabel: EXERCISE_LABEL,
    chapter: entry.chapter,
    subject: 'Biology',
    importSource: `${SITE} (Dr NK Sharma Masterclass; Firestore project ${doc.projectId || ''} doc ${doc.id}, ${format})`,
    questions: out,
  };
  const filePath = path.join(ROOT, 'data', entry.file);
  stats._written = stats._written || new Set();
  if (stats._written.has(entry.file) && existsSync(filePath)) {
    // A second source doc maps to the same Edupulse chapter (e.g. 11_5
    // Morphology + 11_6 Anatomy): merge, deduping by stem + answer.
    const stemKey = q => String(q.q || '').toLowerCase().replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 160) + '|' + q.a;
    const prev = JSON.parse(readFileSync(filePath, 'utf8'));
    const seenKeys = new Set((prev.questions || []).map(stemKey));
    let added = 0;
    for (const q of out) { const k = stemKey(q); if (!seenKeys.has(k)) { seenKeys.add(k); prev.questions.push(q); added++; } }
    stats.converted -= (out.length - added);
    writeFileSync(filePath, JSON.stringify(prev, null, 1) + '\n');
    console.log(`${label} -> ${entry.file}: merged +${added} new (${out.length}/${questions.length} converted, ${out.length - added} duplicates skipped)`);
    return { file: entry.file, entry, key, title: f.title || entry.chapter, format, seen: questions.length, converted: added, merged: true };
  }
  stats._written.add(entry.file);
  writeFileSync(filePath, JSON.stringify(bank, null, 1) + '\n');
  console.log(`${label} -> ${entry.file}: ${out.length}/${questions.length} questions (${format})`);
  return { file: entry.file, entry, key, title: f.title || entry.chapter, format, ...chapterStats };
}

// ---------- Self-test ----------
function selfTest() {
  const stats = { sub: 0, sup: 0, br: 0, entities: 0, tagsStripped: 0, unknownEntities: {} };
  const cases = [
    ['CO<sub>2</sub>', 'CO₂'],
    ['H<sub>2</sub>O &amp; O<sub>2</sub>', 'H₂O & O₂'],
    ['<i>Streptococcus pneumoniae</i> at 37&deg;C', 'Streptococcus pneumoniae at 37°C'],
    ['x<sup>2</sup> + y<sup>n</sup>', 'x² + yⁿ'],
    ['&lsquo;test&rsquo; &mdash; ok', '‘test’ — ok'],
    ['line<br>next', 'line\nnext'],
    ['C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>', 'C₆H₁₂O₆'],
    ['a &lt;b&gt; c', 'a <b> c'],
    ['&#945; &#x3b2;', 'α β'],
  ];
  let fails = 0;
  for (const [input, want] of cases) {
    const got = cleanText(input, stats);
    if (got !== want) { console.log(`FAIL cleanText(${JSON.stringify(input)}) = ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); fails++; }
  }
  // inline image token extraction
  const tiny = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8Xw8AAwMCAO+ip1sAAAAASUVORK5CYII=';
  const ext = extractInlineImages('{{IMG:q1_a|Cell 1}} and {{IMG:q1_b}}', { q1_a: tiny, q1_b: tiny });
  if (ext.srcs.length !== 2 || ext.srcs[0] !== tiny) { console.log('FAIL extractInlineImages token resolution'); fails++; }
  const ext2 = extractInlineImages('<img class="oimg" src="' + tiny + '" alt="x">', {});
  if (ext2.srcs.length !== 1) { console.log('FAIL extractInlineImages <img> resolution'); fails++; }
  // vm extraction on synthetic htmlContent
  const miniHtml = `<script>const IMGS={k1:"${tiny}"};const KEY1={1:2,2:1};const RAW1=[];
    function Q1(n,q,o,e,x){RAW1.push(Object.assign({n:n,q:q,o:o,a:KEY1[n],e:e},x||{}));}
    const SECTIONS1=[[1,"Intro","#111"],[2,"Next","#222"]];
    Q1(1,"CO<sub>2</sub> is?",["A","B","C","D"],"expl one",{img:"k1"});
    Q1(2,"Pick:",["{{IMG:k1|one}}","b","c","d"],"expl two",{st:[["I:","first"],["II:","second"]],tail:"Select:"});
    const CHAPTERS=[{id:1,name:"Mini",sections:SECTIONS1,questions:RAW1.map(function(q){return Object.assign({},q,{img:q.img?IMGS[q.img]:undefined});})}];
    /* Test duration derived */</script>`;
  try {
    const ex = extractHtmlQuestions(miniHtml);
    if (ex.questions.length !== 2 || ex.questions[0].a !== 2 || ex.questions[1].st.length !== 2 || !String(ex.questions[0].img).startsWith('data:')) {
      console.log('FAIL vm extraction synthetic:', JSON.stringify(ex.questions).slice(0, 400)); fails++;
    }
    if (topicFor(ex.sections, 2) !== 'Next' || topicFor(ex.sections, 1) !== 'Intro') { console.log('FAIL topicFor'); fails++; }
  } catch (e) {
    console.log('FAIL vm extraction threw:', e.message); fails++;
  }
  // undecorate
  const u = undecorate({ mapValue: { fields: { a: { stringValue: 'x' }, b: { integerValue: '7' }, c: { arrayValue: { values: [{ booleanValue: true }] } } } } });
  if (u.a !== 'x' || u.b !== 7 || u.c[0] !== true) { console.log('FAIL undecorate'); fails++; }
  console.log(fails === 0 ? 'SELF-TEST PASS' : `SELF-TEST FAIL (${fails})`);
  process.exit(fails === 0 ? 0 : 1);
}

// ---------- Main ----------
async function main() {
  const args = process.argv.slice(2);
  if (args.includes('--self-test')) return selfTest();
  const onlyArg = args.find(a => a.startsWith('--only='));
  const only = onlyArg ? new Set(onlyArg.slice('--only='.length).split(',').map(s => s.trim()).filter(Boolean)) : null;
  const fromArg = args.find(a => a.startsWith('--from='));

  let projectId = 'dr-nk-sharma-masterclass-d9ae4';
  let docs;
  if (fromArg) {
    const raw = JSON.parse(readFileSync(fromArg.slice('--from='.length), 'utf8'));
    const list = raw.documents || raw;
    docs = list.map(d => {
      const vals = d.fields ? Object.values(d.fields) : [];
      const looksDecorated = vals.some(v => v && typeof v === 'object' && !Array.isArray(v) && Object.keys(v).some(k => k.endsWith('Value')));
      return {
        id: (d.name || d.id || '').split('/').pop(),
        fields: looksDecorated ? undecorateDoc(d) : (d.fields || d),
      };
    });
    projectId = raw.projectId || projectId;
  } else {
    const r = await fetchFirestoreChapters();
    projectId = r.projectId;
    docs = r.docs;
  }
  for (const d of docs) d.projectId = projectId;

  const images = new ImageStore(path.join(ROOT, IMG_DIR_REL));
  const stats = newStats();
  const chapters = [];
  for (const doc of docs) {
    try {
      const res = await importChapter(doc, images, stats, only);
      if (res) chapters.push(res);
    } catch (e) {
      console.error(`chapter ${doc.id} failed:`, e.message);
      chapters.push({ file: null, key: `${doc.fields?.class}_${doc.fields?.chNum}`, title: doc.fields?.title, error: e.message, seen: 0, converted: 0 });
    }
  }
  stats.skipped = stats.seen - stats.converted;

  const lines = [];
  lines.push('# Dr NK Sharma Masterclass — Import Report', '');
  lines.push(`Run (UTC): ${new Date().toISOString()}`);
  lines.push(`Source: ${SITE} (Firestore project \`${projectId}\`, collection \`chapters\`)`);
  lines.push(`Banks written: data/biology-<chapter>-${EXERCISE}.json · Figures: ${IMG_DIR_REL}/`, '');
  lines.push('## Totals', '');
  lines.push(`- Questions seen: ${stats.seen}`);
  lines.push(`- Converted: ${stats.converted}`);
  lines.push(`- Skipped: ${stats.skipped}`, '');
  lines.push('## Skips by reason', '');
  if (Object.keys(stats.skipReasons).length) {
    for (const [k, v] of Object.entries(stats.skipReasons).sort((a, b) => b[1] - a[1])) lines.push(`- \`${k}\`: ${v}`);
  } else lines.push('- none');
  lines.push('', '## Field coverage (converted questions)', '');
  lines.push(`- With statements (st): ${stats.fields.st}`);
  lines.push(`- With table (tb): ${stats.fields.tb}`);
  lines.push(`- With tail text: ${stats.fields.tail}`);
  lines.push(`- With stem figure: ${stats.fields.stemImg}`);
  lines.push(`- With option figures: ${stats.fields.optionImg}`);
  lines.push(`- With source note: ${stats.fields.note}`, '');
  lines.push('## HTML conversion', '');
  lines.push(`- <sub>: ${stats.html.sub} · <sup>: ${stats.html.sup} · <br>: ${stats.html.br}`);
  lines.push(`- Entities decoded: ${stats.html.entities} (unknown: ${JSON.stringify(stats.html.unknownEntities)})`);
  lines.push(`- Tags stripped: ${stats.html.tagsStripped}`, '');
  lines.push('## Figures', '');
  lines.push(`- Unique files in ${IMG_DIR_REL}/: ${images.stats.uniqueFiles} (${(images.stats.bytes / 1048576).toFixed(2)} MB)`);
  lines.push(`- From data URIs: ${images.stats.dataUri} · downloaded: ${images.stats.downloaded} · failed: ${images.stats.failed}`);
  if (images.failures.length) { lines.push('- Failure samples:'); for (const f of images.failures.slice(0, 10)) lines.push(`  - ${f}`); }
  lines.push('', '## Chapters', '');
  lines.push('| Source key | Source title | Format | Seen | Converted | Bank file |');
  lines.push('|---|---|---|---|---|---|');
  for (const c of chapters) {
    lines.push(`| ${c.key || '—'} | ${c.title || '—'} | ${c.format || (c.error ? 'ERROR: ' + c.error : c.note || '—')} | ${c.seen} | ${c.converted} | ${c.file ? 'data/' + c.file : '—'} |`);
  }
  if (stats.skipSamples.length) {
    lines.push('', '## Skip samples (first 25)', '');
    for (const s of stats.skipSamples) lines.push(`- \`${s.reason}\` ${JSON.stringify(s)}`);
  }
  lines.push('');
  writeFileSync(path.join(ROOT, REPORT_FILE), lines.join('\n'));
  console.log(`\nSeen ${stats.seen} · converted ${stats.converted} · skipped ${stats.skipped}`);
  console.log(`Figures: ${images.stats.uniqueFiles} unique (${(images.stats.bytes / 1048576).toFixed(2)} MB), ${images.stats.failed} failed`);
  console.log(`Report: ${REPORT_FILE}`);
}

main().catch(e => { console.error(e); process.exit(1); });
