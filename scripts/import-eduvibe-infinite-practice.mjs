#!/usr/bin/env node
// Import "Infinite Practice" question captures from pw.eduvibe.cc.cd into
// EduPulse Practice banks.
//
// WHY A CAPTURE IS NEEDED
//   The EduVibe infinite-practice page loads its questions from an
//   authenticated API (v3/batches/{batchId}/infinitePractice/*) that is not
//   reachable from this repo's build environment, so the payloads are captured
//   in the user's own signed-in browser session (DevTools console recorder,
//   bookmarklets, Tampermonkey userscript, or a plain DevTools HAR export)
//   and imported here. See scripts/eduvibe-infinite-capture/README.md.
//
// WHAT IT DOES
//   1. Reads a capture file (recorder JSON or HAR) and pulls out the
//      infinitePractice subjects / chapters / start-test / submit-question /
//      submit-test / test-solution payloads.
//   2. Deduplicates questions by questionId across sessions and merges
//      correct-answer + solution data from the solution payloads.
//   3. Converts PW content (HTML + MathML + delimited LaTeX) into the
//      EduPulse bank format ($...$ KaTeX segments + plain text), extracting
//      figures (downloaded to images/eduvibe/<sha1>.<ext>, remote URL kept
//      when a download fails).
//   4. Maps the EduVibe subject/chapter names onto the EduPulse catalog
//      (parsed live from index.html) and writes
//      data/<subject>-<chapter>-eduvibe.json + EDUVIBE-INFINITE-IMPORT-REPORT.md
//   5. --write-index regenerates data/practice-bank-index.json afterwards.
//
// Usage:
//   node scripts/import-eduvibe-infinite-practice.mjs --from=capture.json
//        [--batch=<batchId>] [--subject=Botany] [--chapter="Plant Kingdom"]
//        [--chapter-index=3] [--keep-remote] [--write-index]
//        [--out-dir=data] [--img-dir=images/eduvibe] [--report=FILE]
//   node scripts/import-eduvibe-infinite-practice.mjs --self-test

import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync, cpSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SOURCE_ID = 'eduvibe';
const SOURCE_LABEL = 'EduVibe Practice';
const EXERCISE_LABEL = 'EduVibe Infinite Practice';
const IMG_DIR_REL = 'images/eduvibe';
const DEFAULT_CAPTURE = 'scripts/eduvibe-infinite-capture/eduvibe-infinite-capture.json';
const REPORT_FILE = 'EDUVIBE-INFINITE-IMPORT-REPORT.md';
const STEM_CAP = 3800; // app rejects stems > 4000 chars; leave headroom
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';

// ----------------------------- CLI -----------------------------------------

const argv = process.argv.slice(2);
const flag = name => {
  const a = argv.find(x => x === `--${name}` || x.startsWith(`--${name}=`));
  if (!a) return null;
  const eq = a.indexOf('=');
  return eq < 0 ? true : a.slice(eq + 1);
};
const SELF_TEST = flag('self-test') !== null;
const OUT_DIR = flag('out-dir') || 'data';
const IMG_DIR = flag('img-dir') || IMG_DIR_REL;
const KEEP_REMOTE = flag('keep-remote') !== null;
const WRITE_INDEX = flag('write-index') !== null;
const REPORT = flag('report') || REPORT_FILE;
const FROM = flag('from') || DEFAULT_CAPTURE;
const BATCH_FILTER = flag('batch');
const SUBJECT_FILTER = flag('subject');
const CHAPTER_FILTER = flag('chapter');
const EDU_CHAPTER = flag('edu-chapter');
const CHAPTER_INDEX = flag('chapter-index') ? Number(flag('chapter-index')) : null;

// ----------------------------- helpers -------------------------------------

const slugify = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
const warnings = [];
const warn = msg => { warnings.push(String(msg)); };
const safeJson = text => {
  if (typeof text !== 'string' || !text.trim()) return null;
  try { return JSON.parse(text); } catch (e) { return null; }
};
const uniquePush = (arr, v) => { if (!arr.includes(v)) arr.push(v); };

// ----------------------------- content conversion --------------------------
// EduPulse renders stems/options/explanations with epRichText(): plain text is
// HTML-escaped (so raw tags would show literally), and $...$ / $$...$$ segments
// go through KaTeX. PW payloads mix HTML, MathML and delimited (sometimes
// double-escaped) LaTeX, so we normalize everything into that shape.

const ENTITIES = {
  amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', times: '×', divide: '÷',
  minus: '−', plusmn: '±', deg: '°', infin: '∞', pi: 'π', theta: 'θ', alpha: 'α', beta: 'β',
  gamma: 'γ', delta: 'δ', Delta: 'Δ', epsilon: 'ε', lambda: 'λ', mu: 'μ', sigma: 'σ', Omega: 'Ω',
  sum: '∑', prod: '∏', int: '∫', isin: '∈', notin: '∉', sub: '⊂', cup: '∪', cap: '∩',
  therefore: '∴', le: '≤', ge: '≥', ne: '≠', approx: '≈', asymp: '≈', cong: '≅', prop: '∝',
  rarr: '→', larr: '←', harr: '↔', Rarr: '⇒', middot: '·', bull: '•', perp: '⊥', angle: '∠',
  sup2: '²', sup3: '³', frac12: '½', frac14: '¼', frac34: '¾', ndash: '–', mdash: '—',
};
const decodeEntities = s => String(s)
  .replace(/&#x([0-9a-f]+);/gi, (_, h) => { try { return String.fromCodePoint(parseInt(h, 16)); } catch (e) { return ''; } })
  .replace(/&#(\d+);/g, (_, d) => { try { return String.fromCodePoint(Number(d)); } catch (e) { return ''; } })
  .replace(/&([a-zA-Z][a-zA-Z0-9]*);/g, (m, name) => Object.prototype.hasOwnProperty.call(ENTITIES, name) ? ENTITIES[name] : m);

const TEX_CHARS = [
  [/−/g, '-'], [/×/g, '\\times '], [/⋅|·/g, '\\cdot '], [/÷/g, '\\div '], [/±/g, '\\pm '],
  [/≤/g, '\\le '], [/≥/g, '\\ge '], [/≠/g, '\\ne '], [/≈/g, '\\approx '], [/∞/g, '\\infty '],
  [/π/g, '\\pi '], [/θ/g, '\\theta '], [/α/g, '\\alpha '], [/β/g, '\\beta '], [/γ/g, '\\gamma '],
  [/λ/g, '\\lambda '], [/μ/g, '\\mu '], [/σ/g, '\\sigma '], [/Δ/g, '\\Delta '], [/Ω/g, '\\Omega '],
  [/∑/g, '\\sum '], [/∏/g, '\\prod '], [/∫/g, '\\int '], [/∈/g, '\\in '], [/∉/g, '\\notin '],
  [/⊂/g, '\\subset '], [/∪/g, '\\cup '], [/∩/g, '\\cap '], [/∴/g, '\\therefore '], [/°/g, '^\\circ '],
  [/→/g, '\\to '], [/⇒/g, '\\Rightarrow '], [/∝/g, '\\propto '], [/∠/g, '\\angle '], [/⊥/g, '\\perp '],
];

// Minimal XML parser (no deps) good enough for PW MathML payloads.
function parseXml(xml) {
  let s = String(xml).replace(/<!--[\s\S]*?-->/g, '').replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1');
  const root = { tag: '#root', attrs: {}, children: [] };
  const stack = [root];
  const pushText = t => { if (t) stack[stack.length - 1].children.push({ tag: '#text', text: t, children: [] }); };
  const findTagEnd = (str, from) => {
    let q = null;
    for (let j = from + 1; j < str.length; j++) {
      const c = str[j];
      if (q) { if (c === q) q = null; continue; }
      if (c === '"' || c === "'") q = c;
      else if (c === '>') return j;
    }
    return -1;
  };
  let i = 0;
  while (i < s.length) {
    const lt = s.indexOf('<', i);
    if (lt < 0) { pushText(s.slice(i)); break; }
    if (lt > i) pushText(s.slice(i, lt));
    if (s.startsWith('</', lt)) {
      const gt = s.indexOf('>', lt);
      if (gt < 0) break;
      if (stack.length > 1) stack.pop();
      i = gt + 1;
      continue;
    }
    const gt = findTagEnd(s, lt);
    if (gt < 0) break;
    const raw = s.slice(lt + 1, gt);
    const selfClose = raw.endsWith('/');
    const head = (selfClose ? raw.slice(0, -1) : raw).trim();
    const m = /^([^\s/>]+)((?:\s+[\w:-]+\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))*)\s*$/.exec(head);
    const tag = String(m ? m[1] : head).replace(/^[a-zA-Z]+:/, '');
    const node = { tag, attrs: {}, children: [] };
    if (m && m[2]) {
      const re = /([\w:-]+)\s*=\s*("([^"]*)"|'([^']*)'|([^\s>]+))/g;
      let a;
      while ((a = re.exec(m[2]))) node.attrs[a[1]] = a[3] ?? a[4] ?? a[5] ?? '';
    }
    stack[stack.length - 1].children.push(node);
    if (!selfClose && !/^(img|br|hr|input|meta|link|none|mprescripts)$/i.test(tag)) stack.push(node);
    i = gt + 1;
  }
  return root;
}

const EMPTY = { tag: '#text', text: '', children: [] };
const realChildren = n => n.children.filter(c => c.tag !== '#text' || String(c.text).trim());

function texOf(node) {
  switch (String(node.tag).toLowerCase()) {
    case '#text': {
      let t = decodeEntities(node.text);
      TEX_CHARS.forEach(([re, v]) => { t = t.replace(re, v); });
      return t;
    }
    case 'annotation': case 'annotation-xml': case 'none': case 'mprescripts': case 'mphantom':
      return '';
    case 'math': case 'mrow': case 'mstyle': case 'semantics': case 'menclose': case 'mpadded':
    case 'merror': case 'mtd': case 'mtr': case 'mtable': case 'mmultiscripts': case 'maction':
      return node.children.map(texOf).join('');
    case 'mi': case 'mn': case 'mo': case 'mtext': case 'ms': {
      const inner = node.children.map(texOf).join('');
      return String(node.tag).toLowerCase() === 'ms' ? `\\text{${inner}}` : inner;
    }
    case 'mspace':
      return ' ';
    case 'mfrac': {
      const kids = realChildren(node);
      return `\\frac{${texOf(kids[0] || EMPTY)}}{${texOf(kids[1] || EMPTY)}}`;
    }
    case 'msqrt':
      return `\\sqrt{${node.children.map(texOf).join('')}}`;
    case 'mroot': {
      const kids = realChildren(node);
      return `\\sqrt[${texOf(kids[1] || EMPTY)}]{${texOf(kids[0] || EMPTY)}}`;
    }
    case 'msup': case 'msub': case 'msubsup': case 'munder': case 'mover': case 'munderover': {
      const kids = realChildren(node);
      const base = texOf(kids[0] || EMPTY);
      const a = texOf(kids[1] || EMPTY);
      const b = texOf(kids[2] || EMPTY);
      const tag = String(node.tag).toLowerCase();
      let out = base;
      if (tag === 'msub' || tag === 'msubsup' || tag === 'munder' || tag === 'munderover') { if (a && a.trim()) out += `_{${a}}`; }
      if (tag === 'msup' || tag === 'msubsup' || tag === 'mover' || tag === 'munderover') { const sup = tag === 'msup' || tag === 'msubsup' ? a : b; if (sup && sup.trim()) out += `^{${sup}}`; }
      return out;
    }
    case 'mfenced': {
      const open = node.attrs.open || '(';
      const close = node.attrs.close || ')';
      return `\\left${open}${node.children.map(texOf).join('')}\\right${close}`;
    }
    default:
      return node.children.map(texOf).join('');
  }
}

function convertMathml(html) {
  return String(html).replace(/<math[\s>][\s\S]*?<\/math\s*>/gi, m => {
    try {
      const tex = texOf(parseXml(m)).replace(/\s+/g, ' ').trim();
      return tex ? ` $${tex}$ ` : ' ';
    } catch (e) {
      warn(`MathML conversion failed for one element: ${e.message}`);
      return ' ';
    }
  });
}

// Un-double-escape when the payload clearly carries double-escaped LaTeX, then
// normalize the \(..\) / \[..\] delimiters to $..$ / $$..$$ and wrap any bare
// \frac/\sqrt tokens so KaTeX renders them.
function normalizeDelimitedLatex(s) {
  let t = String(s);
  if (/\\\\(\(|\[|frac|sqrt|left|right|times|cdot|pi|theta|le|ge|ne|text|Rightarrow|to)/.test(t)) t = t.replace(/\\\\/g, '\\');
  t = t.replace(/\\\(([\s\S]+?)\\\)/g, (_, tex) => ` $${tex.trim()}$ `);
  t = t.replace(/\\\[(\s*[\s\S]+?)\\\]/g, (_, tex) => ` $$${tex.trim()}$$ `);
  // Wrap bare \frac{..}{..} / \sqrt{..} tokens (two-argument fracs first) so
  // KaTeX renders them instead of the app showing raw "\frac" text.
  t = t.replace(/(^|[^$\\])(\\(?:d?frac|t?frac)\s*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}\s*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|\\(?:d?frac|t?frac|sqrt)\s*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})(?!\$)/g, (_, p, tex) => `${p}$${tex}$`);
  return t;
}

function htmlToText(html, imgs) {
  let s = String(html)
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ');
  s = s.replace(/<img\b[^>]*>/gi, tag => {
    const m = /(?:src|data-src)\s*=\s*("([^"]+)"|'([^']+)'|([^\s>]+))/i.exec(tag);
    const url = m && (m[2] || m[3] || m[4]);
    if (url) uniquePush(imgs, url.trim());
    return ' ';
  });
  s = s
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/(p|div|li|tr|h[1-6]|table|ul|ol|blockquote)>/gi, '\n')
    .replace(/<[^>]+>/g, '');
  s = decodeEntities(s)
    .replace(/[ \t\u00a0]+/g, ' ')
    .replace(/ ?\n ?/g, '\n')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
  return s;
}

// Full pipeline: PW content -> EduPulse text (+ collects image URLs).
function pwToText(raw, imgs, label) {
  if (raw == null) return '';
  let s = convertMathml(raw);
  s = normalizeDelimitedLatex(s);
  s = htmlToText(s, imgs);
  if (s.length > STEM_CAP) {
    warn(`${label}: content truncated from ${s.length} to ${STEM_CAP} chars`);
    s = s.slice(0, STEM_CAP).replace(/\s+\S*$/, '') + ' …[truncated]';
  }
  return s.trim();
}

// ----------------------------- capture parsing -----------------------------

const RE = {
  // Path shapes: legacy PW API /v3/batches|test-service/{id}/infinitePractice/*
  // and the EduVibe infinite-practice MFE /infinite-practice/* (query-string ids).
  subjects: /infinite-?practice\/(?:v\d+\/)?subjects/i,
  chapters: /infinite-?practice\/(?:v\d+\/)?chapters/i,
  startTest: /infinite-?practice\/(?:v\d+\/)?start-test/i,
  submitTest: /infinite-?practice\/(?:v\d+\/)?submit-test/i,
  submitQ: /infinite-?practice\/(?:v\d+\/)?submit-question/i,
  solution: /infinitePractice\/test-solution/i,
  batchId: /\/v3\/(?:batches|test-service)\/([0-9a-zA-Z]{8,40})\//i,
  batchIdQ: /[?&]batchId=([0-9a-zA-Z]{8,40})/,
  pageBatch: /[?&]batchId=([0-9a-zA-Z]+)/,
  pageSubject: /[?&]epsubj=([^&]+)/,
  pageChapter: /[?&]epch=(\d+)/,
};
const batchOf = url => {
  const m = RE.batchId.exec(url || '');
  if (m) return m[1];
  const q = RE.batchIdQ.exec(url || '');
  return q ? q[1] : '';
};

function loadCapture(file) {
  const raw = readFileSync(file, 'utf8');
  let parsed;
  try { parsed = JSON.parse(raw); } catch (e) { throw Error(`${file} is not valid JSON (${e.message})`); }
  const calls = [];
  const pageUrl = parsed && parsed.pageUrl ? String(parsed.pageUrl) : '';
  if (parsed && parsed.log && Array.isArray(parsed.log.entries)) {
    for (const e of parsed.log.entries) {
      if (!e || !e.request) continue;
      calls.push({
        via: 'har',
        url: e.request.url || '',
        method: (e.request.method || 'GET').toUpperCase(),
        status: e.response ? e.response.status : 0,
        reqBody: e.request.postData ? e.request.postData.text : null,
        body: e.response && e.response.content ? e.response.content.text : null,
      });
    }
  } else if (parsed && Array.isArray(parsed.calls)) {
    for (const c of parsed.calls) {
      calls.push({ via: c.via || 'rec', url: String(c.url || ''), method: String(c.method || 'GET').toUpperCase(), status: c.status || 0, reqBody: c.reqBody ?? null, body: c.body ?? null });
    }
  } else if (Array.isArray(parsed)) {
    for (const c of parsed) calls.push({ via: c.via || 'rec', url: String(c.url || ''), method: String(c.method || 'GET').toUpperCase(), status: c.status || 0, reqBody: c.reqBody ?? null, body: c.body ?? null });
  } else {
    throw Error(`${file} is neither a recorder capture ({"calls":[...]}) nor a HAR export ({"log":{"entries":[...]}})`);
  }
  return { calls, pageUrl, startedAt: parsed && parsed.startedAt, stoppedAt: parsed && parsed.stoppedAt };
}

function findCalls(calls, re, method) {
  return calls
    .filter(c => re.test(c.url) && (!method || c.method === method))
    .map(c => ({ call: c, json: safeJson(c.body) }))
    .filter(x => x.json);
}

// ----------------------------- EduPulse catalog -----------------------------

function loadCatalog() {
  const html = readFileSync(path.join(ROOT, 'index.html'), 'utf8');
  const start = html.indexOf('const data = {');
  const stopMark = html.indexOf('const TOTAL_CHAPTERS', start);
  if (start < 0 || stopMark < 0) throw Error('Could not locate the subject/chapter catalog in index.html');
  const segEnd = html.lastIndexOf('};', stopMark);
  const seg = html.slice(start, segEnd + 2);
  const data = vm.runInNewContext(`${seg}\ndata`, {}, { timeout: 2000 });
  if (!data || !data.Biology) throw Error('Catalog extraction from index.html produced no data');
  return data;
}

function mapSubject(pwSubjectName) {
  const s = String(pwSubjectName || '').toLowerCase();
  if (/botany|zoology|biolog/.test(s)) return 'Biology';
  if (/chem/.test(s)) return 'Chemistry';
  if (/physic/.test(s)) return 'Physics';
  return null; // EduPulse catalog has no Mathematics chapters yet
}

// PW chapter wordings that differ from the EduPulse catalog.
const CHAPTER_ALIASES = new Map(Object.entries({
  'morphology of flowering plants': 'Morphology and Anatomy of Flowering Plants',
  'anatomy of flowering plants': 'Morphology and Anatomy of Flowering Plants',
  'photosynthesis in higher plants': 'Photosynthesis in Plants',
  'the living world': 'Diversity in the Living World',
  // Chemistry: EduVibe chapter names → EduPulse catalog chapters
  'equilibrium': 'Chemical and Ionic Equilibrium',
  'aldehydes, ketones and carboxylic acids': 'Oxygen-Containing Compounds',
  'alcohols, phenols and ethers': 'Oxygen-Containing Compounds',
  'general principles and processes of isolation of elements': 'Purification and Characterisation',
  'thermodynamics': 'Chemical Thermodynamics',
  'electrochemistry': 'Electrochemistry and Redox Reactions',
  'redox reactions': 'Electrochemistry and Redox Reactions',
  'the p-block elements': 'p-Block Elements',
  'the p-block elements (xii)': 'p-Block Elements',
  'the d and f-block elements': 'd- and f-Block Elements',
  'classification of elements and periodicity in properties': 'Classification of Elements and Periodicity',
  'chemical bonding and molecular structure': 'Chemical Bonding',
  'amines': 'Nitrogen-Containing Compounds',
  'organic chemistry: some basic principles and techniques': 'General Organic Chemistry',
}));
function mapChapter(pwChapterName, eduSubject, catalog) {
  const alias = CHAPTER_ALIASES.get(String(pwChapterName || '').toLowerCase().trim());
  if (alias && (catalog[eduSubject] || []).includes(alias)) return alias;
  const norm = x => String(x || '').toLowerCase().replace(/^the\s+/, '').replace(/[^a-z0-9]+/g, '');
  const chapters = catalog[eduSubject] || [];
  const target = String(pwChapterName || '');
  return chapters.find(c => norm(c) === norm(target))
    || chapters.find(c => norm(c).includes(norm(target)) || norm(target).includes(norm(c)))
    || null;
}

// ----------------------------- images ---------------------------------------

function saveImageBytes(url, imgDirAbs, imgDirRel) {
  const sha = createHash('sha1').update(url).digest('hex').slice(0, 20);
  const dec = url.startsWith('data:') ? decodeDataUrl(url) : null;
  if (!dec) return null;
  const name = `${sha}.${dec.ext}`;
  writeFileSync(path.join(imgDirAbs, name), dec.buf);
  return `${path.basename(imgDirRel)}/${name}`;
}

function decodeDataUrl(url) {
  const m = /^data:([^;,]+)?(;base64)?,([\s\S]*)$/.exec(url);
  if (!m) return null;
  const mime = m[1] || 'image/png';
  const extMap = { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/webp': 'webp', 'image/gif': 'gif', 'image/svg+xml': 'svg' };
  let ext = extMap[mime] || 'png';
  let buf;
  if (m[2]) { try { buf = Buffer.from(m[3], 'base64'); } catch (e) { return null; } }
  else { try { buf = Buffer.from(decodeURIComponent(m[3]), 'utf8'); ext = 'svg'; } catch (e) { return null; } }
  if (!buf || !buf.length) return null;
  return { buf, ext };
}

async function downloadImage(url, imgDirAbs, imgDirRel) {
  try {
    let ext = '';
    try {
      const urlExt = /\.([a-z0-9]{2,5})$/i.exec(new URL(url).pathname || '');
      if (urlExt) ext = urlExt[1].toLowerCase();
    } catch (e) { /* keep remote on malformed URL */ }
    const res = await fetch(url, { headers: { 'User-Agent': UA, Accept: 'image/*,*/*' }, signal: AbortSignal.timeout(20000) });
    if (!res.ok) throw Error(`HTTP ${res.status}`);
    const type = (res.headers.get('content-type') || '').toLowerCase();
    const typeExt = /image\/(png|jpe?g|webp|gif|svg\+xml)/.exec(type);
    if (typeExt) ext = typeExt[1] === 'svg+xml' ? 'svg' : typeExt[1] === 'jpeg' ? 'jpg' : typeExt[1];
    const buf = Buffer.from(await res.arrayBuffer());
    if (!buf.length) throw Error('empty body');
    if (!ext) ext = 'png';
    const sha = createHash('sha1').update(url).digest('hex').slice(0, 20);
    const name = `${sha}.${ext}`;
    writeFileSync(path.join(imgDirAbs, name), buf);
    return `${path.basename(imgDirRel)}/${name}`;
  } catch (e) {
    return null; // caller keeps the remote URL
  }
}

// Resolve one image reference to a bank-local ref (or fall back to the URL).
async function resolveImage(url, imgDirAbs, imgDirRel, keepRemote, label) {
  if (!url) return url;
  if (url.startsWith('data:')) {
    const ref = saveImageBytes(url, imgDirAbs, imgDirRel);
    if (ref) return ref;
    warn(`${label}: could not decode inline image`);
    return url;
  }
  if (keepRemote) return url;
  const ref = await downloadImage(url, imgDirAbs, imgDirRel);
  if (!ref) warn(`${label}: figure download failed (kept remote URL): ${url}`);
  return ref || url;
}

// ----------------------------- question model ------------------------------

const pwOptCorrect = o => !!(o && (o.isCorrect === true || o.isCorrect === 1 || o.isCorrect === 'true' || o.isCorrect === 'True' || o.correct === true || o.correct === 1));
const DIFF_NAMES = { 1: 'Easy', 2: 'Medium', 3: 'Hard' };

function pwQuestionRecord(q) {
  if (!q || typeof q !== 'object') return null;
  const qid = q.questionId || q._id || q.id;
  if (!qid) return null;
  const imgIdUrl = im => (im && typeof im === 'object' && im.baseUrl) ? String(im.baseUrl) + String(im.key || '') : (typeof im === 'string' ? im : '');
  const options = Array.isArray(q.options) ? q.options.map(o => ({
    text: (o && typeof o === 'object') ? (o.text ?? o.content ?? o.value ?? o.title ?? '') : String(o ?? ''),
    img: (o && typeof o === 'object') ? (o.imageUrl || o.image || o.img || imgIdUrl(o.imageId) || '') : '',
  })) : [];
  const stemImgs = [
    imgIdUrl(q.imageId),
    ...(Array.isArray(q.imageIds) ? q.imageIds.map(imgIdUrl) : []),
  ].filter(Boolean);
  const passage = q.passageText || q.passage || (q.comprehension && (q.comprehension.text || q.comprehension.content)) || q.comprehensionText || '';
  return {
    qid: String(qid),
    content: q.content ?? q.question ?? q.questionText ?? '',
    plain: q.plainQuestionText ?? q.plainText ?? '',
    stemImgs,
    passage: String(passage || ''),
    type: q.type,
    typeTitle: q.typeTitle || '',
    difficulty: q.difficulty,
    options,
    chapterId: q.chapterId || '',
    chapterName: q.chapterName || '',
    subjectId: q.subjectId || '',
    subjectName: q.subjectName || '',
    topic: q.topic || '',
  };
}

function collectSolutionEntry(q, bucket) {
  if (!q || typeof q !== 'object') return;
  const qid = String(q.questionId || q._id || q.id || '');
  if (!qid) return;
  const entry = bucket.get(qid) || { correct: null, solutions: [], video: '', content: '', plain: '', chapterId: '' };
  if (Array.isArray(q.options) && q.options.some(o => o && typeof o === 'object' && ('isCorrect' in o || 'correct' in o))) {
    const idx = q.options.map((o, i) => (pwOptCorrect(o) ? i : -1)).filter(i => i >= 0);
    if (idx.length) entry.correct = idx;
  }
  if (Array.isArray(q.solutions)) {
    for (const sol of q.solutions) {
      if (!sol) continue;
      const txt = typeof sol === 'string' ? sol : (sol.text || sol.otherSolution || '');
      const bare = String(txt).replace(/<[^>]*>/g, '').trim();
      if (txt && bare && !/^(?:not\s*available|na)$/i.test(bare.replace(/^[-–—\s]+|[-–—\s]+$/g, ''))) uniquePush(entry.solutions, String(txt));
      const vid = sol.videoSolution && sol.videoSolution.url;
      if (vid && !entry.video) entry.video = String(vid);
    }
  }
  // EduVibe MFE submit-question rows carry `solution` (string | [{text, otherSolution, videoUrl, videoSolution}])
  if (typeof q.solution === 'string' && q.solution) uniquePush(entry.solutions, q.solution);
  if (Array.isArray(q.solution)) {
    for (const sol of q.solution) {
      if (!sol) continue;
      const txt = typeof sol === 'string' ? sol : (sol.text || sol.otherSolution || '');
      const bare = String(txt).replace(/<[^>]*>/g, '').trim();
      if (txt && bare && !/^(?:not\s*available|na)$/i.test(bare.replace(/^[-–—\s]+|[-–—\s]+$/g, ''))) uniquePush(entry.solutions, String(txt));
      const vid = sol.videoSolution && sol.videoSolution.url;
      if (vid && !entry.video) entry.video = String(vid);
    }
  }
  if (!entry.content && (q.content ?? q.question)) entry.content = q.content ?? q.question;
  if (!entry.plain && q.plainQuestionText) entry.plain = q.plainQuestionText;
  if (!entry.chapterId && q.chapterId) entry.chapterId = q.chapterId;
  bucket.set(qid, entry);
}

// ----------------------------- main ----------------------------------------

async function runImport(opts) {
  const { captureFile, outDir, imgDirRel, keepRemote, batchFilter, subjectFilter, chapterFilter, chapterIndex, reportFile } = opts;
  const { calls, pageUrl } = loadCapture(captureFile);
  if (!calls.length) throw Error('Capture contains no recorded calls');

  const startTests = findCalls(calls, RE.startTest, 'POST');
  const solutionCalls = findCalls(calls, RE.solution, 'GET');
  const submitTests = findCalls(calls, RE.submitTest, 'POST');
  const submitQs = findCalls(calls, RE.submitQ, 'POST');
  const subjectCalls = findCalls(calls, RE.subjects, 'GET');
  const chapterCalls = findCalls(calls, RE.chapters, 'GET');
  if (!startTests.length) throw Error('No start-test payloads found in the capture. Start a practice set on the EduVibe page while the recorder is on, then re-run.');

  // batch selection
  const batchFromBody = x => { const b = safeJson(x.reqBody); return b && typeof b.batchId === 'string' ? b.batchId : ''; };
  const batches = [...new Set(startTests.map(x => batchOf(x.call.url) || batchFromBody(x.call)).filter(Boolean))];
  const pageBatch = (RE.pageBatch.exec(pageUrl) || [])[1] || '';
  let batchId = batchFilter || (pageBatch && batches.includes(pageBatch) ? pageBatch : batches.length === 1 ? batches[0] : batches[0]);
  if (!batchId) throw Error(`Could not determine the batchId (found: ${batches.join(', ') || 'none'}). Pass --batch=<id>.`);
  if (batches.length > 1 && !batchFilter) warn(`Multiple batchIds in capture (${batches.join(', ')}); using ${batchId}. Pass --batch=<id> to pick another.`);

  // subject/chapter metadata
  const subjectsMap = new Map(); // subjectId -> name
  for (const { json } of subjectCalls) {
    const subs = json?.data && Array.isArray(json.data.subjects) ? json.data.subjects : (Array.isArray(json?.data) ? json.data : []);
    for (const s of subs) {
      if (!s || !s.subjectId) continue;
      subjectsMap.set(String(s.subjectId), String(s.englishName || s.name || s.subjectName || ''));
    }
  }
  const chapterMeta = new Map(); // chapterId -> meta (for the chosen batch)
  for (const { call, json } of chapterCalls) {
    const bid = batchOf(call.url);
    if (bid && bid !== batchId) continue;
    const rows = Array.isArray(json?.data) ? json.data : [];
    for (const ch of rows) {
      if (!ch || !ch.chapterId) continue;
      if (!chapterMeta.has(String(ch.chapterId))) chapterMeta.set(String(ch.chapterId), ch);
    }
  }

  // Gather questions across sessions (dedupe by questionId, keep first-seen).
  const questions = new Map(); // qid -> pwQuestionRecord
  const sessions = [];
  for (const { call, json } of startTests) {
    const bid = batchOf(call.url) || batchFromBody(call);
    if (bid && bid !== batchId) continue;
    const data = json && json.data;
    if (!data || !Array.isArray(data.questions) || !data.questions.length) { warn(`start-test ${call.url} returned no questions (status ${call.status})`); continue; }
    const req = safeJson(call.reqBody) || {};
    sessions.push({ testId: data._id || '(unknown)', requested: req.questionsCount, got: data.questions.length, subject: req.subject || '', chapters: (req.chapters || []).map(c => c.chapterId).join(',') || '', difficulty: (req.difficultyLevel || []).join('/'), testMode: req.testMode || '' });
    for (const q of data.questions) {
      const rec = pwQuestionRecord(q);
      if (rec && !questions.has(rec.qid)) questions.set(rec.qid, rec);
    }
  }
  if (!questions.size) throw Error('start-test payloads found but contained no usable questions');

  // Answers + solutions.
  const solBucket = new Map();
  for (const { json } of solutionCalls) {
    const rows = json?.data?.questionsResponses || (Array.isArray(json?.data) ? json.data : []);
    for (const r of rows) collectSolutionEntry(r, solBucket);
  }
  for (const { json } of submitTests) {
    const rows = json?.data?.questionsResponses || (Array.isArray(json?.data) ? json.data : []);
    for (const r of rows) collectSolutionEntry(r, solBucket);
  }
  for (const { call, json } of submitQs) {
    const req = safeJson(call.reqBody) || {};
    if (json?.data) collectSolutionEntry({ ...json.data, questionId: json.data.questionId || req.questionId, chapterId: json.data.chapterId || req.chapterId }, solBucket);
  }

  // Which PW subject are we importing?
  const pageSubject = (() => { const m = RE.pageSubject.exec(pageUrl); return m ? decodeURIComponent(m[1]) : ''; })();
  const firstQ = questions.values().next().value;
  const pwSubjectName = subjectFilter
    || pageSubject
    || (subjectsMap.size === 1 ? [...subjectsMap.values()][0] : '')
    || firstQ.subjectName || '';
  const eduSubject = mapSubject(pwSubjectName);
  if (!eduSubject) {
    throw Error(`Cannot map PW subject "${pwSubjectName || '(unknown)'}" to an EduPulse subject. EduPulse currently ships Biology, Chemistry and Physics chapters.`);
  }

  // Group captured questions by PW chapter.
  const byChapter = new Map(); // chapterId -> {name, qids: []}
  for (const [qid, rec] of questions) {
    const key = rec.chapterId || rec.chapterName || '(unknown)';
    if (!byChapter.has(key)) {
      const meta = chapterMeta.get(key);
      byChapter.set(key, { name: rec.chapterName || (meta && meta.englishName) || key, qids: [] });
    }
    byChapter.get(key).qids.push(qid);
  }

  // Optionally restrict to the requested chapter (flag or epch URL param).
  let targets = [...byChapter.entries()];
  const idx = chapterIndex != null ? chapterIndex : (() => { const m = RE.pageChapter.exec(pageUrl); return m ? Number(m[1]) : null; })();
  const wantedName = chapterFilter || (() => {
    if (idx == null) return null;
    const subjectChapters = [...chapterMeta.values()].filter(ch => {
      const name = subjectsMap.get(String(ch.subjectId || '')) || '';
      return !pwSubjectName || name.toLowerCase() === String(pwSubjectName).toLowerCase() || !ch.subjectId;
    });
    const ordered = subjectChapters.length ? subjectChapters : [...chapterMeta.values()];
    const pick = ordered[idx - 1];
    return pick ? (pick.englishName || pick.name) : null;
  })();
  if (wantedName) {
    targets = targets.filter(([cid, info]) => {
      const meta = chapterMeta.get(cid) || {};
      const name = info.name || meta.englishName || '';
      return name.toLowerCase() === String(wantedName).toLowerCase() || slugify(name) === slugify(wantedName);
    });
    if (!targets.length) throw Error(`No captured questions match the selected chapter ("${wantedName}"). Captured chapters: ${[...byChapter.values()].map(c => c.name).join(', ') || 'none'}.`);
  }

  // Prepare image dirs.
  const imgDirAbs = path.isAbsolute(imgDirRel) ? imgDirRel : path.join(ROOT, imgDirRel);
  mkdirSync(imgDirAbs, { recursive: true });

  // Build banks per chapter.
  const catalog = loadCatalog();
  const results = [];
  for (const [cid, info] of targets) {
    const pwChapterName = info.name;
    // --edu-chapter=<exact catalog name> overrides fuzzy mapping (PW and
    // EduPulse catalog wordings differ, e.g. "Morphology of Flowering plants"
    // vs the combined "Morphology and Anatomy of Flowering Plants").
    const eduChapter = (EDU_CHAPTER && targets.length === 1 && (catalog[eduSubject] || []).includes(EDU_CHAPTER))
      ? EDU_CHAPTER
      : mapChapter(pwChapterName, eduSubject, catalog);
    const items = [];
    const skipped = [];
    if (!eduChapter) {
      results.push({ pwChapterName, eduChapter: null, chapterId: cid, chapterMeta: chapterMeta.get(cid) || null, items, skipped, note: `No EduPulse "${eduSubject}" chapter matches "${pwChapterName}". Pass --chapter="<exact catalog name>" if the wording differs.` });
      continue;
    }
    const bank = { sourceId: SOURCE_ID, sourceLabel: SOURCE_LABEL, exercise: SOURCE_ID, exerciseLabel: EXERCISE_LABEL, chapter: eduChapter, subject: eduSubject, importSource: `https://pw.eduvibe.cc.cd/infinite-practice (browser capture ${path.basename(captureFile)})`, questions: [] };
    let no = 0;
    for (const qid of info.qids) {
      const rec = questions.get(qid);
      const sol = solBucket.get(qid) || {};
      const stemImgs = Array.isArray(rec.stemImgs) ? rec.stemImgs.slice() : [];
      const stem = pwToText(rec.content || rec.plain, stemImgs, `${pwChapterName} #${qid}`);
      const passageText = rec.passage ? pwToText(rec.passage, stemImgs, `${pwChapterName} #${qid} passage`) : '';
      const fullStem = passageText && !stem.includes(passageText.slice(0, 60)) ? `${passageText}\n${stem}`.trim() : stem;
      const optTexts = [];
      const optInlineImgs = [];
      rec.options.forEach(o => {
        const arr = [];
        optTexts.push(pwToText(o.text, arr, `${pwChapterName} #${qid} option`));
        optInlineImgs.push(arr);
      });
      const usable = rec.options.map((o, i) => i).filter(i => optTexts[i] || rec.options[i].img || optInlineImgs[i].length);
      if (!fullStem && !stemImgs.length) { skipped.push({ qid, reason: 'empty question text' }); continue; }
      if (usable.length < 2) { skipped.push({ qid, reason: `only ${usable.length} usable option(s)` }); continue; }
      if (usable.length > 8) { skipped.push({ qid, reason: `${usable.length} options (app supports up to 8)` }); continue; }
      const correct = Array.isArray(sol.correct) ? sol.correct.slice() : null;
      if (!correct) { skipped.push({ qid, reason: 'no confirmed correct answer in the capture (open the solutions screen for this set while capturing, then re-run)' }); continue; }
      if (correct.some(i => i >= usable.length)) { skipped.push({ qid, reason: 'correct option index out of range' }); continue; }
      no += 1;
      const explanationParts = [];
      for (const s of sol.solutions) {
        const conv = pwToText(s, [], `${pwChapterName} #${qid} solution`);
        if (conv) explanationParts.push(conv);
      }
      if (sol.video) explanationParts.push(`Video solution: ${sol.video}`);
      const row = {
        id: `ev-${String(qid).toLowerCase()}`,
        no,
        q: fullStem,
        o: usable.map(i => optTexts[i] || `Option ${String.fromCharCode(65 + i)}`),
        a: correct[0] + 1,
        s: explanationParts.join('\n\n'),
        c: eduChapter,
        topic: rec.topic || rec.chapterName || eduChapter,
        section: SOURCE_ID,
        source: SOURCE_ID,
        difficulty: DIFF_NAMES[rec.difficulty] || '',
        exam: '',
      };
      if (correct.length > 1) row.acceptedCorrect = correct.slice();
      const optImgUrls = usable.map(i => rec.options[i].img || optInlineImgs[i][0] || '');
      if (stemImgs.length) row.img = stemImgs;
      if (optImgUrls.some(Boolean)) row.optionImages = optImgUrls;
      bank.questions.push(row);
      items.push({ row, qid, stemImgs: stemImgs.slice(), optImgUrls, chapterLabel: `${pwChapterName} #${no}` });
    }
    results.push({ pwChapterName, eduChapter, chapterId: cid, chapterMeta: chapterMeta.get(cid) || null, bank, items, skipped, note: '' });
  }

  // Download images, rewriting references to bank-local paths.
  for (const r of results) {
    for (const item of r.items) {
      const { row, stemImgs, optImgUrls, chapterLabel } = item;
      if (stemImgs.length) {
        const resolved = [];
        for (const url of stemImgs) resolved.push(await resolveImage(url, imgDirAbs, imgDirRel, keepRemote, `${chapterLabel} figure`));
        row.img = resolved.length === 1 ? resolved[0] : resolved;
      }
      if (optImgUrls.some(Boolean)) {
        row.optionImages = await Promise.all(optImgUrls.map((url, i) => resolveImage(url, imgDirAbs, imgDirRel, keepRemote, `${chapterLabel} option ${String.fromCharCode(65 + i)}`)));
      }
    }
  }

  // Write banks + report.
  const outDirAbs = path.isAbsolute(outDir) ? outDir : path.join(ROOT, outDir);
  mkdirSync(outDirAbs, { recursive: true });
  const written = [];
  for (const r of results) {
    if (!r.eduChapter || !r.bank.questions.length) continue;
    const file = path.join(outDirAbs, `${eduSubject.toLowerCase()}-${slugify(r.eduChapter)}-${SOURCE_ID}.json`);
    // Merge with an existing bank from earlier captures (union by question id;
    // fresh rows win on conflicts). Keeps previous imports intact when a new
    // capture covers a different random slice of the chapter's pool.
    const merged = r.bank;
    try {
      const prev = JSON.parse(readFileSync(file, 'utf8'));
      if (prev && Array.isArray(prev.questions)) {
        const byId = new Map(merged.questions.map(q => [q.id, q]));
        let kept = 0;
        for (const q of prev.questions) {
          if (!q || !q.id || byId.has(q.id)) continue;
          byId.set(q.id, q);
          kept++;
        }
        merged.questions = [...byId.values()].sort((a, b) => (a.no || 0) - (b.no || 0));
        if (kept) warn(`merged ${kept} existing questions into ${path.basename(file)}`);
      }
    } catch (_) { /* no previous bank */ }
    writeFileSync(file, JSON.stringify(merged, null, 2) + '\n');
    written.push({ file: path.relative(ROOT, file), chapter: r.eduChapter, count: merged.questions.length, skipped: r.skipped });
  }
  if (!written.length) throw Error('Nothing was imported — every captured question was skipped (see the report/warnings).');

  const totalCaptured = questions.size;
  const totalImported = written.reduce((n, w) => n + w.count, 0);
  const totalSkipped = results.reduce((n, r) => n + (r.skipped ? r.skipped.length : 0), 0);
  const report = buildReport({ pageUrl, captureFile, batchId, sessions, subjectsMap, chapterMeta, pwSubjectName, eduSubject, results, written, totalCaptured, totalImported, totalSkipped, warnings });
  const reportPath = path.isAbsolute(reportFile) ? reportFile : path.join(ROOT, reportFile);
  writeFileSync(reportPath, report);

  return { written, reportPath, totalCaptured, totalImported, totalSkipped, batchId, eduSubject, results };
}

function buildReport(ctx) {
  const { pageUrl, captureFile, batchId, sessions, pwSubjectName, eduSubject, results, written, totalCaptured, totalImported, totalSkipped, warnings } = ctx;
  const L = [];
  L.push('# EduVibe Infinite Practice import report');
  L.push('');
  L.push(`- Capture: \`${captureFile}\``);
  if (pageUrl) L.push(`- Page URL: ${pageUrl}`);
  L.push(`- Batch: \`${batchId}\``);
  L.push(`- PW subject: **${pwSubjectName || '(unknown)'}** → EduPulse subject: **${eduSubject}**`);
  L.push(`- Questions captured (unique): ${totalCaptured}`);
  L.push(`- Questions imported: ${totalImported}`);
  L.push(`- Questions skipped: ${totalSkipped}`);
  L.push('');
  L.push('## Practice sessions seen in the capture');
  L.push('');
  if (sessions.length) {
    L.push('| testId | requested | received | subject | chapters | difficulty | mode |');
    L.push('|---|---|---|---|---|---|---|');
    for (const s of sessions) L.push(`| ${s.testId} | ${s.requested ?? '?'} | ${s.got} | ${s.subject} | ${s.chapters} | ${s.difficulty} | ${s.testMode} |`);
  } else L.push('_none_');
  L.push('');
  L.push('## Chapters');
  L.push('');
  for (const r of results) {
    const meta = r.chapterMeta || {};
    const total = meta.questionCount != null ? meta.questionCount : '?';
    const diff = meta.questionCountEasy != null ? `; easy ${meta.questionCountEasy}/medium ${meta.questionCountMedium}/hard ${meta.questionCountHard}` : '';
    const line = r.eduChapter
      ? `- **${r.pwChapterName}** → EduPulse chapter **${r.eduChapter}** — imported ${r.items.length}/${total} EduVibe questions${diff}`
      : `- **${r.pwChapterName}** → ⚠️ ${r.note || 'unmapped'}`;
    L.push(line);
  }
  L.push('');
  L.push('## Skipped questions');
  L.push('');
  const skips = results.flatMap(r => (r.skipped || []).map(s => ({ ...s, chapter: r.pwChapterName })));
  if (!skips.length) L.push('_none_');
  else for (const s of skips) L.push(`- ${s.chapter} \`${s.qid}\`: ${s.reason}`);
  L.push('');
  if (warnings.length) {
    L.push('## Warnings');
    L.push('');
    for (const w of warnings) L.push(`- ${w}`);
    L.push('');
  }
  L.push('## Next step');
  L.push('');
  L.push('Regenerate the Practice catalog so the new bank is discovered:');
  L.push('');
  L.push('```');
  L.push('node scripts/generate-practice-bank-index.mjs --write');
  L.push('```');
  L.push('');
  return L.join('\n');
}

// ----------------------------- self-test -----------------------------------

async function selfTest() {
  const fixture = path.join(ROOT, 'scripts/eduvibe-infinite-capture/fixture-capture.json');
  const tmp = mkdtempSync(path.join(tmpdir(), 'eduvibe-ip-'));
  const outDir = path.join(tmp, 'data');
  const imgDir = path.join(tmp, 'images', 'eduvibe');
  const res = await runImport({
    captureFile: fixture,
    outDir,
    imgDirRel: imgDir,
    keepRemote: false,
    batchFilter: '678b4cf5a3a368218a2b16e7',
    subjectFilter: 'Botany',
    chapterFilter: null,
    chapterIndex: 3,
    reportFile: path.join(tmp, 'report.md'),
  });
  const failures = [];
  const assert = (cond, msg) => { if (!cond) { failures.push(msg); console.error('FAIL:', msg); } else console.log('ok  :', msg); };

  assert(res.written.length === 1, `one bank written (${res.written.map(w => w.file).join(', ')})`);
  const bankFile = path.join(outDir, 'biology-plant-kingdom-eduvibe.json');
  assert(existsSync(bankFile), 'bank file name follows <subject>-<chapter>-eduvibe.json');
  const bank = JSON.parse(readFileSync(bankFile, 'utf8'));
  assert(bank.chapter === 'Plant Kingdom' && bank.subject === 'Biology', 'bank chapter/subject mapping');
  assert(bank.questions.length === 4, `4 questions imported (got ${bank.questions.length})`);

  const q1 = bank.questions.find(q => q.no === 1);
  const q2 = bank.questions.find(q => q.no === 2);
  const q3 = bank.questions.find(q => q.no === 3);
  const q4 = bank.questions.find(q => q.no === 4);
  assert(q1 && q1.q.includes('$\\frac{a}{b}$'), 'MathML converted to $...$ KaTeX segment');
  assert(q1 && q1.a === 3, `single-correct answer is 1-based (a=${q1 && q1.a})`);
  assert(q2 && q2.q.includes('$\\frac{1}{2}$'), 'delimited LaTeX normalized to $...$');
  assert(q2 && Array.isArray(q2.optionImages) && /^eduvibe\//.test(q2.optionImages[1]), 'option image saved locally (data: URL decoded)');
  assert(q2 && existsSync(path.join(imgDir, path.basename(q2.optionImages[1]))), 'option image file exists');
  assert(q3 && Array.isArray(q3.acceptedCorrect) && q3.acceptedCorrect.length === 2, 'multi-correct produces acceptedCorrect');
  assert(q4 && q4.img && String(q4.img).includes('fixture.invalid'), 'image-only question keeps remote URL when download fails');
  assert(q1 && q1.s.includes('$\\frac{p}{q}$'), 'double-escaped bare \\frac fully wrapped (both arguments)');
  assert(q1 && /video/i.test(q1.s), 'video solution URL carried into explanation');
  assert(bank.questions.every(q => q.id && q.id.startsWith('ev-')), 'ids are ev-<questionId>');
  assert(bank.questions.every(q => q.source === 'eduvibe' && q.section === 'eduvibe'), 'source/section stamped');

  // The real app normalizer must accept every imported question.
  const html = readFileSync(path.join(ROOT, 'index.html'), 'utf8');
  const between = (text, begin, end) => {
    const start = text.indexOf(begin);
    if (start < 0) throw Error(`marker missing: ${begin}`);
    const stop = text.indexOf(end, start + begin.length);
    if (stop < 0) throw Error(`marker missing: ${end}`);
    return text.slice(start, stop); // end marker excluded, like generate-practice-bank-index.mjs
  };
  const loader = between(html, 'const FILE_OVERRIDES = {};', 'async function fetchDataFile(');
  const normalizer = between(html, 'const EP_BANK_ISSUES = [];', '// ---- Figure images');
  const ctx = vm.createContext({
    window: {}, URL, AbortController, setTimeout, clearTimeout,
    location: { href: 'https://example.test/index.html' },
    localStorage: { getItem: () => null, setItem() {} },
    simpleHash: text => { let h = 0; for (const c of String(text)) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h).toString(36); },
    showToast() {}, console: { warn() {}, log() {} },
    fetch: async () => ({ ok: false, status: 404 }),
  });
  vm.runInContext(loader + '\n' + normalizer, ctx);
  const issues = vm.runInContext('EP_BANK_ISSUES', ctx);
  const normalized = vm.runInContext('normalizeQuestions', ctx)(JSON.parse(JSON.stringify(bank.questions)), 'Biology', 'Plant Kingdom');
  assert(normalized.length === bank.questions.length, `app normalizer accepts all imported questions (${normalized.length}/${bank.questions.length})`);
  assert(issues.length === 0, `no normalizer issues (${issues.join(' | ') || 'none'})`);

  // The deployed Practice catalog must discover the bank for the chapter.
  cpSync(path.join(ROOT, 'data', 'pdf-site-manifest.json'), path.join(outDir, 'pdf-site-manifest.json'));
  const { practiceBankIndex } = await import('./generate-practice-bank-index.mjs');
  const catalogIdx = await practiceBankIndex(outDir);
  const count = catalogIdx.chapterCounts['Biology|Plant Kingdom'];
  assert(count === bank.questions.length, `practice-bank-index discovers the bank (chapter count ${count})`);
  const reportText = readFileSync(res.reportPath, 'utf8');
  assert(/Questions skipped: 1/.test(reportText), 'unanswered question is reported as skipped');
  assert(res.totalCaptured === 5 && res.totalImported === 4, `totals captured=${res.totalCaptured} imported=${res.totalImported}`);
  if (failures.length) { console.error(`\nSELF-TEST FAILED (${failures.length} assertions)`); process.exit(1); }
  console.log(`\nPASS import self-test (${res.totalImported} questions, report: ${res.reportPath})`);
}

// ----------------------------- entry ---------------------------------------

if (SELF_TEST) {
  selfTest();
} else {
  const captureFile = path.isAbsolute(FROM) ? FROM : path.join(ROOT, FROM);
  if (!existsSync(captureFile)) {
    console.error(`Capture file not found: ${captureFile}\n\nCapture the Infinite Practice traffic first — see scripts/eduvibe-infinite-capture/README.md\n(either paste scripts/eduvibe-infinite-capture/eduvibe-infinite-recorder.js in the DevTools\nconsole on the EduVibe page, or export a HAR from the Network tab), then re-run\nthis script with --from=<file>.`);
    process.exit(2);
  }
  runImport({
    captureFile,
    outDir: OUT_DIR,
    imgDirRel: IMG_DIR,
    keepRemote: KEEP_REMOTE,
    batchFilter: BATCH_FILTER,
    subjectFilter: SUBJECT_FILTER,
    chapterFilter: CHAPTER_FILTER,
    chapterIndex: CHAPTER_INDEX,
    reportFile: REPORT,
  }).then(res => {
    console.log(`Imported ${res.totalImported}/${res.totalCaptured} captured questions into ${res.written.length} bank(s):`);
    for (const w of res.written) console.log(`  ${w.file} — ${w.count} questions (${w.skipped.length} skipped)`);
    console.log(`Report: ${res.reportPath}`);
    if (res.totalSkipped > 0) console.log(`${res.totalSkipped} question(s) were skipped — see the report for reasons (most often: solutions not captured; open the solutions screen in the capture session).`);
    if (WRITE_INDEX) {
      const r = spawnSync('node', [path.join(ROOT, 'scripts/generate-practice-bank-index.mjs'), '--write'], { stdio: 'inherit', cwd: ROOT });
      if (r.status !== 0) { console.error('practice-bank-index regeneration FAILED'); process.exitCode = 1; }
    } else {
      console.log('Next: node scripts/generate-practice-bank-index.mjs --write');
    }
  }).catch(e => { console.error('IMPORT FAILED:', e.message); process.exit(1); });
}
