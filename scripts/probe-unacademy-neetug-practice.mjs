#!/usr/bin/env node
// Probe the public NEET-UG question-practice surface of Unacademy.
//
// What this does (anonymous, no credentials, no paywall/login bypass):
//   * fetches robots.txt and annotates every probed URL against its rules
//   * fetches the practice hub and enumerates topic codes from page anchors
//   * fetches topic (and optionally concept) pages and records only
//     structural facts: HTTP status, <title>, <h1>, the "Question 1 of N"
//     teaser size, concept anchors, the Next.js buildId, and a *key-path
//     summary* of __NEXT_DATA__ (paths/types/array-lengths/counts).
//   * NEVER writes question stems, option text or answer keys to the report.
//
// What this deliberately does NOT do by default:
//   * fetch /api/* or /_next/data/* — both are `Disallow` in robots.txt.
//     Their URL templates are recorded from the discovered buildId and are
//     only fetched when the operator explicitly passes --probe-api.
//   * send cookies/credentials, solve OTP/login, or bulk-copy a question bank.
//
// Usage:
//   node scripts/probe-unacademy-neetug-practice.mjs
//   node scripts/probe-unacademy-neetug-practice.mjs --topics=sample --concepts=none
//   node scripts/probe-unacademy-neetug-practice.mjs --probe-api
//   node scripts/probe-unacademy-neetug-practice.mjs --self-test
//
// Writes UNACADEMY-NEETUG-PRACTICE-PROBE.json/.md (repo root, or --out-dir=).
// Standard library only (Node >= 18 global fetch).

import { createServer } from 'node:http';
import { mkdirSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const UA = 'EduPulse-UnacademyProbe/1.0 (NEET-UG practice endpoint probe; public pages only)';
const GOAL = '/goal/neet-ug/YOTUH';
const CODE_RE = '[A-Z0-9]{5}';

const args = {};
const flags = new Set();
for (const a of process.argv.slice(2)) {
  if (a.startsWith('--')) {
    const eq = a.indexOf('=');
    if (eq > 2) args[a.slice(2, eq)] = a.slice(eq + 1);
    else flags.add(a.slice(2));
  }
}
const OPT = {
  base: (args.base || 'https://unacademy.com').replace(/\/$/, ''),
  outDir: args['out-dir'] ? path.resolve(args['out-dir']) : ROOT,
  topics: args.topics || 'all', // all | sample | none
  concepts: args.concepts || 'sample', // all | sample | none
  delayMs: Number(args['delay-ms'] || 400),
  timeoutMs: Number(args['timeout-ms'] || 20000),
  probeApi: flags.has('probe-api'),
  selfTest: flags.has('self-test'),
};

const sleep = ms => new Promise(r => setTimeout(r, ms));
const decodeEntities = s => s
  .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&nbsp;/g, ' ');
const stripTags = s => decodeEntities(String(s || '').replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();
const escapeRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// ---------- robots.txt ----------
function parseRobots(text) {
  const disallows = [];
  let sitemap = null;
  let inStar = false;
  for (const raw of String(text || '').split(/\r?\n/)) {
    const line = raw.split('#')[0].trim();
    if (!line) continue;
    const m = line.match(/^([^:]+):\s*(.*)$/);
    if (!m) continue;
    const key = m[1].trim().toLowerCase();
    const val = m[2].trim();
    if (key === 'user-agent') inStar = val === '*';
    else if (key === 'disallow' && inStar && val) disallows.push(val);
    else if (key === 'sitemap') sitemap = val;
  }
  return { disallows, sitemap };
}
function robotsDisallows(urlPath, disallows) {
  for (const pat of disallows) {
    if (pat.includes('*')) {
      const re = new RegExp('^' + pat.split('*').map(escapeRe).join('.*') + '$');
      if (re.test(urlPath)) return pat;
      // robots patterns like "/*?practice_problem=true/" are prefix-ish in practice
      const prefix = pat.split('*')[0];
      if (prefix && urlPath.startsWith(prefix) && urlPath.includes(pat.split('*')[1]?.replace(/\/$/, '') || '\0')) return pat;
    } else if (urlPath.startsWith(pat)) return pat;
  }
  return null;
}

// ---------- HTML extraction (structural facts only) ----------
function extractTitle(html) {
  const m = String(html).match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  return m ? stripTags(m[1]) : null;
}
function extractH1(html) {
  const m = String(html).match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  return m ? stripTags(m[1]) : null;
}
function extractAnchors(html) {
  const out = [];
  const re = /<a\s[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi;
  let m;
  while ((m = re.exec(String(html)))) out.push({ href: m[1], text: stripTags(m[2]) });
  return out;
}
function extractHubTopics(html, base) {
  // Document-order scan: remember the last <h3> subject heading, then topic anchors.
  const topics = [];
  const seen = new Set();
  const tokenRe = new RegExp(
    `<h3[^>]*>([\\s\\S]*?)</h3>|<a\\s[^>]*href="([^"]*${escapeRe(GOAL)}/practice/topics/(${CODE_RE}))"[^>]*>([\\s\\S]*?)</a>`,
    'gi',
  );
  let subject = null;
  let m;
  const text = String(html);
  while ((m = tokenRe.exec(text))) {
    if (m[1] !== undefined) { subject = stripTags(m[1]) || subject; continue; }
    const code = m[3].toUpperCase();
    if (seen.has(code)) continue;
    seen.add(code);
    topics.push({ code, name: stripTags(m[4]) || null, subject, url: new URL(m[2], base).href });
  }
  return topics;
}
function extractConcepts(html, topicCode, base) {
  const out = [];
  const seen = new Set();
  const re = new RegExp(
    `<a\\s[^>]*href="([^"]*${escapeRe(GOAL)}/practice/topics/${topicCode}/concept/(${CODE_RE}))"[^>]*>([\\s\\S]*?)</a>`,
    'gi',
  );
  let m;
  const text = String(html);
  while ((m = re.exec(text))) {
    const code = m[2].toUpperCase();
    if (seen.has(code)) continue;
    seen.add(code);
    out.push({ code, name: stripTags(m[3]) || null, url: new URL(m[1], base).href });
  }
  return out;
}
const KEY_HINT = /question|topic|concept|practice|quiz|correct|answer|count|total|option/i;
function summarizeNextData(html) {
  const m = String(html).match(/<script[^>]*id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>/i);
  if (!m) return { present: false, buildId: null, page: null, keyPaths: [] };
  let data = null;
  try { data = JSON.parse(m[1]); } catch { return { present: true, buildId: null, page: null, keyPaths: [], parseError: true }; }
  const keyPaths = [];
  const walk = (node, p, depth) => {
    if (keyPaths.length >= 80 || depth > 6 || node === null || typeof node !== 'object') return;
    if (Array.isArray(node)) {
      // Do not descend into question arrays beyond recording their length.
      keyPaths.push({ path: p, type: 'array', length: node.length });
      return;
    }
    for (const [k, v] of Object.entries(node)) {
      const child = p ? `${p}.${k}` : k;
      if (KEY_HINT.test(k)) {
        if (typeof v === 'number') keyPaths.push({ path: child, type: 'number', value: v });
        else if (typeof v === 'string') keyPaths.push({ path: child, type: 'string', length: v.length });
        else if (Array.isArray(v)) keyPaths.push({ path: child, type: 'array', length: v.length });
        else if (v && typeof v === 'object') keyPaths.push({ path: child, type: 'object' });
      }
      if (v && typeof v === 'object' && !Array.isArray(v)) walk(v, child, depth + 1);
      else if (Array.isArray(v) && v.length && v[0] && typeof v[0] === 'object' && !/question/i.test(k)) walk(v[0], `${child}[0]`, depth + 1);
    }
  };
  walk(data.props || {}, 'props', 0);
  return { present: true, buildId: data.buildId || null, page: data.page || null, keyPaths };
}
function hostCounts(html) {
  const counts = {};
  const re = /https?:\/\/([a-z0-9.-]*unacademy[a-z0-9.-]*)\//gi;
  let m;
  const text = String(html);
  while ((m = re.exec(text))) counts[m[1].toLowerCase()] = (counts[m[1].toLowerCase()] || 0) + 1;
  return counts;
}
function scriptSrcs(html, base) {
  const out = [];
  const re = /<script[^>]*src="([^"]+)"/gi;
  let m;
  const text = String(html);
  while ((m = re.exec(text)) && out.length < 25) {
    try { out.push(new URL(m[1], base).href); } catch { /* ignore */ }
  }
  return out;
}

// ---------- HTTP ----------
async function fetchText(url, opt) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), opt.timeoutMs);
  try {
    const res = await fetch(url, {
      method: 'GET',
      redirect: 'follow',
      signal: controller.signal,
      headers: { 'User-Agent': UA, Accept: 'text/html,application/json,text/plain,*/*' },
    });
    const body = await res.text();
    return { url, status: res.status, finalUrl: res.url, contentType: res.headers.get('content-type') || null, body };
  } catch (err) {
    return { url, status: null, finalUrl: url, contentType: null, body: '', error: String(err && err.message || err) };
  } finally {
    clearTimeout(timer);
  }
}
const classify = (r, html) => {
  if (r.error || r.status === null) return 'unreachable';
  if (r.status === 404) return 'not-found';
  if (r.status >= 400) return `http-${r.status}`;
  const finalPath = (() => { try { return new URL(r.finalUrl).pathname; } catch { return ''; } })();
  if (/login|signin/i.test(finalPath) || /\/login\b/i.test(html.slice(0, 200000))) {
    // Only call it auth-gated when the body itself is a login wall (no practice content).
    if (!/Question 1 of|practice\/topics/i.test(html)) return 'auth-gated';
  }
  return 'ok';
};
function pageRecord(label, urlPath, r, base, disallows) {
  const html = r.body || '';
  const isHtml = /text\/html/i.test(r.contentType || '') || /^\s*<!doctype|<html/i.test(html.slice(0, 512));
  const next = isHtml ? summarizeNextData(html) : { present: false, buildId: null, page: null, keyPaths: [] };
  const qp = html.match(/Question\s+1\s+of\s+(\d+)/i);
  return {
    label,
    url: r.url,
    path: urlPath,
    robotsDisallowedBy: robotsDisallows(urlPath, disallows),
    status: r.status,
    finalUrl: r.finalUrl,
    contentType: r.contentType,
    classification: classify(r, html),
    error: r.error || null,
    title: isHtml ? extractTitle(html) : null,
    h1: isHtml ? extractH1(html) : null,
    quickPracticeOf: qp ? Number(qp[1]) : null,
    hasLoginWallText: /create your account|Continue with email/i.test(html),
    nextData: { present: next.present, buildId: next.buildId, page: next.page },
    keyPathSample: next.keyPaths,
    hostsSeen: isHtml ? hostCounts(html) : {},
    scriptCount: isHtml ? scriptSrcs(html, base).length : 0,
    bodyBytes: Buffer.byteLength(html, 'utf8'),
  };
}

// ---------- Core probe ----------
async function probeAll(opt) {
  const base = opt.base;
  const startedAt = new Date().toISOString();
  const hits = [];

  const robotsRes = await fetchText(`${base}/robots.txt`, opt);
  hits.push(robotsRes.url);
  const robots = parseRobots(robotsRes.body || '');
  const disallows = robots.disallows;

  const seeds = [];
  const seedDefs = [
    ['home', '/'],
    ['goal-practice.parent', `${GOAL}/practice`],
    ['goal-practice.hub', `${GOAL}/practice/topics`],
    ['bogus-topic.ZZZZZ', `${GOAL}/practice/topics/ZZZZZ`],
    ['bogus-concept.EXLON-ZZZZZ', `${GOAL}/practice/topics/EXLON/concept/ZZZZZ`],
  ];
  const seedBodies = {};
  let hubHtml = '';
  for (const [label, p] of seedDefs) {
    if (opt.delayMs) await sleep(opt.delayMs);
    const r = await fetchText(new URL(p, base).href, opt);
    hits.push(r.url);
    seedBodies[label] = r.body || '';
    if (label === 'goal-practice.hub') hubHtml = r.body || '';
    const rec = pageRecord(label, p, r, base, disallows);
    // Soft-fallback signal: a bogus concept URL that returns the parent topic page.
    if (label.startsWith('bogus-concept')) {
      rec.softFallbackSuspected = rec.status === 200 && rec.h1 !== null && !String(r.body).includes('/concept/ZZZZZ');
    }
    seeds.push(rec);
    if (opt.delayMs) await sleep(0);
  }

  const hubTopics = extractHubTopics(hubHtml, base);
  let topicsToProbe = hubTopics;
  if (opt.topics === 'sample') topicsToProbe = hubTopics.filter(t => ['EXLON', 'MKWST', 'UGZKV', 'RPBED'].includes(t.code));
  if (opt.topics === 'none') topicsToProbe = [];

  const topics = [];
  const conceptsProbed = [];
  let discoveredBuildId = seeds.find(s => s.nextData.buildId)?.nextData.buildId || null;

  for (const topic of topicsToProbe) {
    if (opt.delayMs) await sleep(opt.delayMs);
    const p = new URL(topic.url).pathname;
    const r = await fetchText(topic.url, opt);
    hits.push(r.url);
    const rec = pageRecord(`topic.${topic.code}`, p, r, base, disallows);
    if (rec.nextData.buildId && !discoveredBuildId) discoveredBuildId = rec.nextData.buildId;
    const concepts = extractConcepts(r.body || '', topic.code, base);
    topics.push({
      code: topic.code,
      name: topic.name,
      subject: topic.subject,
      url: topic.url,
      status: rec.status,
      classification: rec.classification,
      robotsDisallowedBy: rec.robotsDisallowedBy,
      title: rec.title,
      h1: rec.h1,
      quickPracticeOf: rec.quickPracticeOf,
      buildId: rec.nextData.buildId,
      keyPathSample: rec.keyPathSample,
      hostsSeen: rec.hostsSeen,
      conceptCount: concepts.length,
      concepts,
    });

    const toProbe = opt.concepts === 'all' ? concepts : opt.concepts === 'sample' ? concepts.slice(0, 1) : [];
    for (const concept of toProbe) {
      if (opt.delayMs) await sleep(opt.delayMs);
      const cp = new URL(concept.url).pathname;
      const cr = await fetchText(concept.url, opt);
      hits.push(cr.url);
      const crec = pageRecord(`concept.${topic.code}.${concept.code}`, cp, cr, base, disallows);
      conceptsProbed.push({
        topicCode: topic.code,
        code: concept.code,
        name: concept.name,
        url: concept.url,
        status: crec.status,
        classification: crec.classification,
        title: crec.title,
        h1: crec.h1,
        quickPracticeOf: crec.quickPracticeOf,
        buildId: crec.nextData.buildId,
      });
    }
  }

  // Candidate API/Next-data endpoints: templates only, unless --probe-api.
  const apiCandidates = [];
  if (discoveredBuildId) {
    const templates = [
      `/_next/data/${discoveredBuildId}${GOAL}/practice/topics.json`,
      `/_next/data/${discoveredBuildId}${GOAL}/practice/topics/EXLON.json`,
      `/_next/data/${discoveredBuildId}${GOAL}/practice/topics/EXLON/concept/BMHHP.json`,
    ];
    for (const t of templates) {
      const cand = {
        pathTemplate: t,
        robotsDisallowedBy: robotsDisallows(t, disallows),
        probed: false,
        note: 'Next.js data route derived from the __NEXT_DATA__ buildId found in public HTML.',
      };
      if (opt.probeApi) {
        if (opt.delayMs) await sleep(opt.delayMs);
        const r = await fetchText(new URL(t, base).href, opt);
        hits.push(r.url);
        cand.probed = true;
        cand.status = r.status;
        cand.contentType = r.contentType;
        cand.classification = classify(r, r.body || '');
        cand.bodyBytes = Buffer.byteLength(r.body || '', 'utf8');
        cand.error = r.error || null;
      }
      apiCandidates.push(cand);
    }
  }

  const summary = {
    topicsEnumerated: hubTopics.length,
    topicsProbed: topics.length,
    topicsOk: topics.filter(t => t.classification === 'ok').length,
    conceptsEnumerated: topics.reduce((n, t) => n + t.conceptCount, 0),
    conceptsProbed: conceptsProbed.length,
    buildId: discoveredBuildId,
    seeds: Object.fromEntries(seeds.map(s => [s.label, s.classification])),
  };

  return {
    generatedAt: startedAt,
    base,
    userAgent: UA,
    options: { topics: opt.topics, concepts: opt.concepts, probeApi: opt.probeApi, delayMs: opt.delayMs },
    robots: { status: robotsRes.status, disallows, sitemap: robots.sitemap },
    seeds,
    hubTopics,
    topics,
    conceptsProbed,
    apiCandidates,
    summary,
    _hits: hits, // stripped before writing in self-test assertions on request log (server-side)
  };
}

// ---------- Markdown report ----------
function mdReport(doc) {
  const L = [];
  L.push('# Unacademy NEET-UG practice endpoints — probe report');
  L.push('');
  L.push(`- Generated: ${doc.generatedAt}`);
  L.push(`- Base: ${doc.base}`);
  L.push(`- Probe script: \`scripts/probe-unacademy-neetug-practice.mjs\` (anonymous; no credentials, no login/paywall bypass)`);
  L.push(`- Topics enumerated from hub: ${doc.summary.topicsEnumerated}; probed: ${doc.summary.topicsProbed} (ok: ${doc.summary.topicsOk}); concepts enumerated on probed topics: ${doc.summary.conceptsEnumerated}; concepts probed: ${doc.summary.conceptsProbed}`);
  L.push(`- Next.js buildId discovered in public HTML: \`${doc.summary.buildId || 'none'}\``);
  L.push('');
  L.push('## robots.txt (relevant rules)');
  L.push('');
  L.push(`- Status: ${doc.robots.status}; Sitemap: ${doc.robots.sitemap || '—'}`);
  for (const d of doc.robots.disallows) L.push(`- \`Disallow: ${d}\``);
  L.push('');
  L.push('## Seed routes');
  L.push('');
  L.push('| Route | Status | Classification | Title | Quick practice |');
  L.push('|---|---:|---|---|---|');
  for (const s of doc.seeds) {
    L.push(`| \`${s.path}\` | ${s.status ?? '—'} | ${s.classification}${s.softFallbackSuspected ? ' (soft-fallback suspected)' : ''} | ${String(s.title || '').replace(/\|/g, '/')} | ${s.quickPracticeOf ? `1 of ${s.quickPracticeOf}` : '—'} |`);
  }
  L.push('');
  L.push('## Topics enumerated from the hub');
  L.push('');
  L.push('| Subject | Topic | Code | Status | Page title | Concepts linked |');
  L.push('|---|---|---|---:|---|---:|');
  const byCode = new Map(doc.topics.map(t => [t.code, t]));
  for (const t of doc.hubTopics) {
    const p = byCode.get(t.code);
    L.push(`| ${t.subject || '—'} | ${String(t.name || '').replace(/\|/g, '/')} | \`${t.code}\` | ${p ? (p.status ?? '—') : 'not probed'} | ${String(p?.title || '').replace(/\|/g, '/')} | ${p ? p.conceptCount : '—'} |`);
  }
  L.push('');
  L.push('## Candidate API / Next-data endpoints');
  L.push('');
  if (!doc.apiCandidates.length) L.push('No buildId discovered (hub unreachable or no `__NEXT_DATA__`), so no Next-data templates could be derived.');
  for (const c of doc.apiCandidates) {
    L.push(`- \`${c.pathTemplate}\` — robotsDisallowedBy: \`${c.robotsDisallowedBy || 'none'}\`; probed: ${c.probed}${c.probed ? `; status: ${c.status}; classification: ${c.classification}` : ' (template only; pass --probe-api to fetch once)'}`);
  }
  L.push('');
  L.push('## Notes');
  L.push('');
  L.push('- Question stems/options/answers are intentionally not copied into this report; only structural facts (status, title, teaser size, anchor codes, `__NEXT_DATA__` key paths) are recorded.');
  L.push('- Re-run: `node scripts/probe-unacademy-neetug-practice.mjs --topics=all --concepts=sample`');
  L.push('');
  return L.join('\n');
}

// ---------- Self-test (local fixture server; no external network) ----------
function fixtureNextData(page, pageProps) {
  return `<script id="__NEXT_DATA__" type="application/json">${JSON.stringify({ props: { pageProps }, page, buildId: 'TESTBUILD123' })}</script>`;
}
async function selfTest() {
  const hits = [];
  const hubHtml = `<!doctype html><html><head><title>NEET UG Practice Topics and Questions Online</title></head><body>
    <h3>Chemistry</h3>
    <a href="/goal/neet-ug/YOTUH/practice/topics/EXLON">Physical Chemistry</a>
    <a href="/goal/neet-ug/YOTUH/practice/topics/MKWST">Organic Chemistry</a>
    <h3>Physics</h3>
    <a href="/goal/neet-ug/YOTUH/practice/topics/UGZKV">Kinematics</a>
    ${fixtureNextData('/goal/neet-ug/YOTUH/practice/topics', { topics: [{ code: 'EXLON', questionCount: 4200 }] })}
    </body></html>`;
  const topicHtml = `<!doctype html><html><head><title>NEET UG Physical Chemistry Practice Questions</title></head><body>
    <h1>Physical Chemistry</h1><h4>Question 1 of 5</h4><p>selftest-stem-do-not-leak</p>
    <a href="/goal/neet-ug/YOTUH/practice/topics/EXLON/concept/BMHHP">General Topics &amp; Mole Concept</a>
    <a href="/goal/neet-ug/YOTUH/practice/topics/EXLON/concept/LQAJP">Atomic Structure</a>
    ${fixtureNextData('/goal/neet-ug/YOTUH/practice/topics/[topicId]', { questions: [{ stem: 'selftest-stem-do-not-leak' }, { stem: 'x' }], totalCount: 4200 })}
    </body></html>`;
  const conceptHtml = `<!doctype html><html><head><title>Practice General Topics &amp; Mole Concept - NEET UG Offered by Unacademy</title></head><body>
    <h1>General Topics &amp; Mole Concept</h1><h4>Question 1 of 5</h4>
    ${fixtureNextData('/goal/neet-ug/YOTUH/practice/topics/[topicId]/concept/[conceptId]', { questions: [{ stem: 'selftest-stem-do-not-leak' }] })}
    </body></html>`;
  const server = createServer((req, res) => {
    hits.push(req.url);
    const send = (code, body, type = 'text/html; charset=utf-8') => { res.writeHead(code, { 'Content-Type': type }); res.end(body); };
    const u = req.url.split('?')[0];
    if (u === '/robots.txt') return send(200, 'User-Agent: *\nDisallow: /api/\nDisallow: /_next/data/\nSitemap: https://example.invalid/sitemap.xml\n', 'text/plain');
    if (u === '/') return send(200, '<html><head><title>Home</title></head><body>home</body></html>');
    if (u === `${GOAL}/practice`) return send(200, '<html><head><title>My Practice | NEET UG | Unacademy</title></head><body>create your account Continue with email</body></html>');
    if (u === `${GOAL}/practice/topics`) return send(200, hubHtml);
    if (u === `${GOAL}/practice/topics/EXLON`) return send(200, topicHtml);
    if (u === `${GOAL}/practice/topics/MKWST`) return send(200, topicHtml.replaceAll('Physical Chemistry', 'Organic Chemistry').replaceAll('EXLON', 'MKWST'));
    if (u === `${GOAL}/practice/topics/UGZKV`) return send(200, topicHtml.replaceAll('Physical Chemistry', 'Kinematics').replaceAll('EXLON', 'UGZKV'));
    if (u === `${GOAL}/practice/topics/EXLON/concept/BMHHP`) return send(200, conceptHtml);
    if (u === `${GOAL}/practice/topics/EXLON/concept/ZZZZZ`) return send(200, topicHtml); // soft fallback, like the live site
    return send(404, '<html><head><title>404</title></head><body>not found</body></html>');
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const port = server.address().port;
  const checks = [];
  const check = (name, ok, detail = '') => checks.push({ name, ok: !!ok, detail });
  try {
    const doc = await probeAll({ base: `http://127.0.0.1:${port}`, topics: 'all', concepts: 'sample', delayMs: 0, timeoutMs: 5000, probeApi: false });
    check('robots /api/ disallow parsed', doc.robots.disallows.includes('/api/'));
    check('hub topics enumerated = 3', doc.summary.topicsEnumerated === 3, String(doc.summary.topicsEnumerated));
    check('hub subjects tracked', doc.hubTopics.map(t => t.subject).join(',') === 'Chemistry,Chemistry,Physics', doc.hubTopics.map(t => t.subject).join(','));
    const exlon = doc.topics.find(t => t.code === 'EXLON');
    check('EXLON status 200', exlon && exlon.status === 200);
    check('EXLON quickPracticeOf = 5', exlon && exlon.quickPracticeOf === 5);
    check('EXLON concepts enumerated = 2', exlon && exlon.conceptCount === 2, String(exlon?.conceptCount));
    check('EXLON concept codes', exlon && exlon.concepts.map(c => c.code).join(',') === 'BMHHP,LQAJP');
    check('buildId discovered', doc.summary.buildId === 'TESTBUILD123');
    check('sample concept probed (BMHHP)', doc.conceptsProbed.some(c => c.code === 'BMHHP' && c.status === 200));
    const bogusTopic = doc.seeds.find(s => s.label === 'bogus-topic.ZZZZZ');
    check('bogus topic classified not-found', bogusTopic && bogusTopic.classification === 'not-found', bogusTopic?.classification);
    const bogusConcept = doc.seeds.find(s => s.label.startsWith('bogus-concept'));
    check('bogus concept soft-fallback flagged', bogusConcept && bogusConcept.softFallbackSuspected === true);
    check('question stems never leak into.__NEXT_DATA__ summary', !JSON.stringify(doc.topics).includes('selftest-stem-do-not-leak'));
    check('api candidate templates derived + robots-flagged', doc.apiCandidates.length === 3 && doc.apiCandidates.every(c => c.robotsDisallowedBy === '/_next/data/' && !c.probed));
    check('/_next/data/ was NOT fetched by default', !hits.some(h => h.startsWith('/_next/data/')));
    check('robots annotation flags /api/', robotsDisallows('/api/practice', doc.robots.disallows) === '/api/');
  } catch (err) {
    check('probeAll completed', false, String(err && err.stack || err));
  } finally {
    server.close();
  }
  let failed = 0;
  for (const c of checks) {
    console.log(`${c.ok ? 'PASS' : 'FAIL'}  ${c.name}${c.detail ? ` — ${c.detail}` : ''}`);
    if (!c.ok) failed++;
  }
  console.log(`\nself-test: ${checks.length - failed}/${checks.length} passed`);
  return failed === 0 ? 0 : 1;
}

// ---------- Main ----------
if (OPT.selfTest) {
  process.exitCode = await selfTest();
} else {
  const doc = await probeAll(OPT);
  const { _hits, ...out } = doc;
  mkdirSync(OPT.outDir, { recursive: true });
  const jsonPath = path.join(OPT.outDir, 'UNACADEMY-NEETUG-PRACTICE-PROBE.json');
  const mdPath = path.join(OPT.outDir, 'UNACADEMY-NEETUG-PRACTICE-PROBE.md');
  writeFileSync(jsonPath, JSON.stringify(out, null, 2) + '\n');
  writeFileSync(mdPath, mdReport(out));
  console.log(`Topics enumerated: ${out.summary.topicsEnumerated}; probed: ${out.summary.topicsProbed} (ok ${out.summary.topicsOk}); concepts probed: ${out.summary.conceptsProbed}`);
  console.log(`BuildId: ${out.summary.buildId || 'none discovered'}`);
  console.log(`Wrote ${jsonPath}`);
  console.log(`Wrote ${mdPath}`);
  if (out.summary.topicsEnumerated === 0) {
    console.log('WARNING: hub returned no topics — host may be unreachable from this network (see seeds[].error/classification in the JSON). Re-run on an unrestricted network.');
  }
}
