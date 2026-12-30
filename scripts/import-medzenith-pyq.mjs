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
};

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
      const ref = ext === 'svg' ? `${hash}.svg` : hash;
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

const newShapeStats = () => ({
  stemKinds: {}, blockTypes: {}, optionCounts: {}, ansForms: {}, sections: {},
  multiFlag: 0, multiLetter: 0, missingExp: 0, stemImages: 0, optionImages: 0, matchTables: 0,
});
function bump(obj, k) { obj[k] = (obj[k] || 0) + 1; }

async function convertQuestion(mzq, ctx) {
  const { images, shape, mergedNames } = ctx;
  const skip = reason => ({ skip: reason, sample: { id: mzq.id, cid: mzq.cid, on: mzq.on, s: mzq.s, yr: mzq.yr, ans: mzq.ans, t: mzq.t, stem: JSON.stringify(mzq.stem || '').slice(0, 200) } });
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
    if (hasBlocks) {
      for (const b of stem.blocks) {
        const type = String(b?.type || 'text');
        bump(shape.blockTypes, type);
        if (type === 'img') { shape.stemImages++; await handleImg(b.src || b.url || b.image || ''); }
        else textParts.push(String(b?.content ?? b?.text ?? b?.html ?? ''));
      }
    }
    const mt = stem.match_table || stem.matchTable;
    if (mt) {
      shape.matchTables++;
      const rows = Array.isArray(mt.rows) ? mt.rows : [];
      table = {
        headers: [String(mt.h1 ?? 'List I'), String(mt.h2 ?? 'List II')],
        rows: rows.map(r => {
          if (Array.isArray(r)) return r.map(x => String(x ?? '').trim());
          return [
            `${r?.l_label ?? ''} ${r?.l_text ?? ''}`.trim(),
            `${r?.r_label ?? ''} ${r?.r_text ?? ''}`.trim(),
          ];
        }),
      };
      if (stem.intro) textParts.unshift(String(stem.intro));
      if (stem.outro) textParts.push(String(stem.outro));
    }
    if (stem.intro && !hasMatch) textParts.unshift(String(stem.intro));
    if (stem.outro && !hasMatch) textParts.push(String(stem.outro));
  }
  const stemText = textParts.map(x => String(x || '').trim()).filter(Boolean).join('\n').trim();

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
    const text = typeof v === 'string' ? v.trim() : String(v?.text ?? '').trim();
    const imgs = (v && typeof v === 'object' && Array.isArray(v.imgs)) ? v.imgs : [];
    const refs = [];
    for (const src of imgs) { shape.optionImages++; const r = await images.store(src); if (r) refs.push(r); }
    if (refs.length) anyOptImg = true;
    options.push(text);
    optionImages.push(refs);
  }
  bump(shape.optionCounts, String(options.length));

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
    if (letters.length && optKeys.length) {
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
  if (options.length < 2) return skip(options.length < 2 ? 'missing-options' : 'missing-options');
  if (options.some((o, j) => !o && !optionImages[j].length)) return skip('empty-option-no-image');
  if (options.length > 8) return skip('too-many-options');
  if (!indices) {
    if (ansForm === 'numeric' && !options.length) return skip('numerical-answer-no-options');
    if (ansForm === 'numeric') return skip('numerical-answer-out-of-range');
    if (ansForm === 'missing' || ansForm === 'other') return skip('answer-missing');
    return skip('answer-not-in-options');
  }

  const exp = stripSolutionHeader(mzq.exp || mzq.explanation || '');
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
    if (r.status === 'mapped') { row.subject = r.subject; row.chapter = r.chapter; row.file = `${slugify(r.subject)}-${slugify(r.chapter)}-pyq.json`; }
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
    const file = row.file;
    if (!bankQuestions.has(file)) { bankQuestions.set(file, []); bankMeta.set(file, { subject: r.subject, chapter: r.chapter, sourceChapters: [] }); }
    bankMeta.get(file).sourceChapters.push(ch.id);
    const merged = byFile.get(file).length > 1;
    for (const mzq of list) {
      const { q, skip, sample } = await convertQuestion(mzq, { images, shape, targetChapter: r.chapter, mergedNames: merged });
      if (q) { bankQuestions.get(file).push(q); row.converted++; report.totals.converted++; }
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
      for (const s of samples) lines.push(`- \`${s.chapter}\` id=${s.id} on=${s.on} s=${s.s} yr=${s.yr} ans=${JSON.stringify(s.ans)} t=${s.t} — ${String(s.stem).slice(0, 160)}`);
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
    `- Missing/empty solutions: ${sh.missingExp}`, '');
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
    lines.push(`| ${c.id} | ${c.name} | ${c.file || `**${c.status}**`} | ${c.sourceCount} | ${c.converted} | ${skipTxt}${c.error ? ` error: ${c.error}` : ''} |`);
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
  assert(q3.q && typeof q3.q.img === 'string' && q3.q.img.length === 20, 'Q3 stem image ref');
  assert(q3.q.optionImages?.[0]?.length === 1 && q3.q.optionImages[0][0] === q3.q.img, 'Q3 option image deduped to same ref');
  assert(existsSync(path.join(dir, `${q3.q.img}.png`)), 'Q3 image file written');

  // Fixture 4: Section B integer answer without options -> skipped, not invented
  const q5 = await convertQuestion({
    id: 100, cid: 'units', cn: 'Units and Measurements', on: 100, s: 'B', t: 'JEE Main 2024', yr: 2024,
    stem: { blocks: [{ type: 'text', content: 'Find the value of x.' }] },
    opts: {}, ans: '7', exp: 'Q100. (JEE Main 2024)\n⇒ Correct Answer: (7)\nStep 1: x=7.', multi: false,
  }, ctx);
  assert(q5.skip === 'missing-options', `Q5 numeric skipped (got ${q5.skip})`);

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
