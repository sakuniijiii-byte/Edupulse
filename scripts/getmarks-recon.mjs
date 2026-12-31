#!/usr/bin/env node
// Live recon of https://web.getmarks.app — downloads the JS chunks the site
// actually ships and extracts the API surface it calls.
//
// Why: the sandbox used for the original research could not reach the host, so
// every endpoint in docs/getmarks-books-questions-endpoints.md came from
// archived snapshots. This script runs anywhere with normal internet egress
// (your laptop, or the getmarks-probe GitHub Actions workflow) and answers the
// open questions directly from the live bundle: what base URL the axios
// instance uses, which /api/vN/... paths exist, and which chunk calls them.
//
//   node scripts/getmarks-recon.mjs --out docs/getmarks-probe
//   node scripts/getmarks-recon.mjs --base https://web.getmarks.app --max-chunks 150 --json
//
// Writes <out>/live-chunks.md (human report) and <out>/live-chunks.json (raw
// matches). Nothing is sent anywhere except GETs to the site itself; no token
// is needed or used.

import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : def; };
const BASE = (opt('base', 'https://web.getmarks.app')).replace(/\/+$/, '');
const OUT = opt('out', 'docs/getmarks-probe');
const MAX_CHUNKS = Number(opt('max-chunks', '150'));
const MAX_CHUNK_BYTES = 4 * 1024 * 1024;
const CONCURRENCY = 8;
const JSON_OUT = args.includes('--json');
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function get(url, { binaryOk = true } = {}) {
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const res = await fetch(url, { headers: { 'user-agent': UA, accept: '*/*' }, redirect: 'follow' });
      const text = await res.text();
      return { ok: res.ok, status: res.status, finalUrl: res.url, text: text.slice(0, MAX_CHUNK_BYTES), bytes: text.length };
    } catch (e) {
      if (attempt === 2) return { ok: false, status: 0, finalUrl: url, text: '', error: String(e && e.message || e) };
      await sleep(500 * (attempt + 1));
    }
  }
}

function scriptsFrom(html) {
  const out = new Set();
  for (const m of html.matchAll(/<script[^>]+src="([^"]+)"/gi)) out.add(m[1]);
  for (const m of html.matchAll(/<link[^>]+href="([^"]+\.js[^"]*)"/gi)) out.add(m[1]);
  return [...out];
}
const abs = (u) => { try { return new URL(u, BASE).href; } catch { return null; } };

// ---- patterns -------------------------------------------------------------
const API_PATH_RE = /["'`](\/api\/v\d\/[A-Za-z0-9_\-./${}:]+)["'`]/g;          // quoted string
const API_TPL_RE = /\/api\/v\d\/[A-Za-z0-9_\-./${}]+/g;                        // template literal / concatenation
const BASEURL_RE = /baseURL\s*[:=]\s*["'`]([^"'`]{1,200})["'`]/g;
const HOST_RE = /https?:\/\/[a-z0-9.-]*(?:getmarks|mathongo)[a-z0-9.-]*(?::\d+)?/gi;
const AXIOS_RE = /axios\.create\(([^)]{0,200})\)/g;
const ENDPOINT_WORDS = /(cpyqb|neet|tbs|ncert|marks-selected|allQsBank|medical-pyq|dpp|pyq-mock|custom-test|notebook|dashboard|points-leaderboard|learning-activity|targets|assignment|course|fc\/|vs\/)/i;

async function main() {
  await mkdir(OUT, { recursive: true });
  const pages = [];
  const chunks = new Map(); // url -> text

  // 1) entry pages
  for (const p of ['/login/', '/']) {
    const r = await get(BASE + p);
    pages.push({ path: p, status: r.status, finalUrl: r.finalUrl, bytes: r.bytes, title: (r.text.match(/<title[^>]*>([^<]{0,200})<\/title>/i) || [])[1] || null });
    for (const s of scriptsFrom(r.text)) {
      const a = abs(s);
      if (a && a.includes('/_next/static/') && a.endsWith('.js')) chunks.set(a, null);
    }
  }

  // 2) download chunks
  const urls = [...chunks.keys()].slice(0, MAX_CHUNKS);
  let done = 0;
  const queue = [...urls];
  await Promise.all(Array.from({ length: Math.min(CONCURRENCY, Math.max(1, queue.length)) }, async () => {
    while (queue.length) {
      const u = queue.shift();
      const r = await get(u);
      if (r.ok) chunks.set(u, r.text);
      done++;
      if (done % 25 === 0) console.error(`chunks ${done}/${urls.length}`);
    }
  }));

  // 3) scan
  const apiPaths = new Map();      // path -> Set(chunk file)
  const hosts = new Map();
  const baseUrls = new Map();
  const axios = [];
  for (const [url, text] of chunks) {
    if (!text) continue;
    const file = url.replace(/^https?:\/\/[^/]+\//, '');
    for (const m of text.matchAll(API_PATH_RE)) add(apiPaths, m[1], file);
    for (const m of text.matchAll(API_TPL_RE)) {
      const p = m[0];
      if (ENDPOINT_WORDS.test(p) || p.split('/').length > 4) add(apiPaths, p, file);
    }
    for (const m of text.matchAll(BASEURL_RE)) add(baseUrls, m[1], file);
    for (const m of text.matchAll(HOST_RE)) add(hosts, m[0].replace(/\/$/, ''), file);
    for (const m of text.matchAll(AXIOS_RE)) if (axios.length < 20) axios.push({ chunk: file, args: m[1].replace(/\s+/g, ' ').slice(0, 160) });
  }
  function add(map, key, file) {
    if (!map.has(key)) map.set(key, new Set());
    map.get(key).add(file);
  }

  // 4) report
  const clean = (p) => p.replace(/\$\{[^}]*\}/g, '{}').replace(/\/+$/, '');
  const byPrefix = new Map();
  for (const [p] of apiPaths) {
    const c = clean(p);
    const bucket = c.split('/').slice(0, 4).join('/');
    if (!byPrefix.has(bucket)) byPrefix.set(bucket, new Set());
    byPrefix.get(bucket).add(c);
  }

  const md = [];
  md.push(`# getmarks live chunk recon — ${new Date().toISOString()}`, '');
  md.push(`Base \`${BASE}\` · ${urls.length} chunks downloaded (${[...chunks.values()].filter(Boolean).length} ok) · ${apiPaths.size} distinct API path strings`, '');
  md.push('## Entry pages', '', '| path | status | final URL | title |', '|---|---|---|---|');
  for (const p of pages) md.push(`| \`${p.path}\` | ${p.status} | \`${p.finalUrl}\` | ${p.title || '—'} |`);
  md.push('', '## baseURL / hosts');
  if (baseUrls.size) { md.push('', '| value | found in |', '|---|---|'); for (const [k, v] of baseUrls) md.push(`| \`${k}\` | ${[...v].slice(0, 3).map((f) => '`' + f + '`').join(', ')} |`); }
  else md.push('', '_no `baseURL:` literal found_');
  if (hosts.size) { md.push('', '| host | found in |', '|---|---|'); for (const [k, v] of hosts) md.push(`| \`${k}\` | ${[...v].slice(0, 3).map((f) => '`' + f + '`').join(', ')} |`); }
  if (axios.length) { md.push('', '## axios.create() call sites', ''); for (const a of axios) md.push(`- \`${a.chunk}\` → \`${a.args}\``); }
  md.push('', '## API paths grouped by prefix', '');
  for (const [bucket, set] of [...byPrefix.entries()].sort()) {
    md.push(`### \`${bucket}\``, '');
    for (const p of [...set].sort()) md.push(`- \`${p}\``);
    md.push('');
  }
  md.push('## Raw matches (first 300)', '', '| path | chunks |', '|---|---|');
  for (const [p, files] of [...apiPaths.entries()].sort().slice(0, 300)) md.push(`| \`${p.replace(/\|/g, '\\|')}\` | ${[...files].slice(0, 2).map((f) => '`' + f + '`').join(', ')} |`);

  const report = md.join('\n') + '\n';
  await writeFile(path.join(OUT, 'live-chunks.md'), report);
  await writeFile(path.join(OUT, 'live-chunks.json'), JSON.stringify({
    generatedAt: new Date().toISOString(), base: BASE, pages,
    chunks: { total: urls.length, ok: [...chunks.values()].filter(Boolean).length },
    baseUrls: Object.fromEntries([...baseUrls].map(([k, v]) => [k, [...v]])),
    hosts: Object.fromEntries([...hosts].map(([k, v]) => [k, [...v]])),
    apiPaths: Object.fromEntries([...apiPaths].map(([k, v]) => [k, [...v]])),
    axios,
  }, null, 2));

  if (JSON_OUT) console.log(JSON.stringify({ base: BASE, pages, chunks: urls.length, ok: [...chunks.values()].filter(Boolean).length, apiPaths: apiPaths.size, hosts: [...hosts.keys()], baseUrls: [...baseUrls.keys()] }, null, 2));
  else {
    console.log(`pages: ${pages.map((p) => `${p.path}→${p.status}`).join(' ')}`);
    console.log(`chunks: ${urls.length} (${[...chunks.values()].filter(Boolean).length} ok) · api path strings: ${apiPaths.size} · hosts: ${[...hosts.keys()].join(', ') || '—'}`);
    console.log(`wrote ${path.join(OUT, 'live-chunks.md')} and live-chunks.json`);
    if (baseUrls.size) for (const [k] of baseUrls) console.log('baseURL:', k);
  }
}

main().catch((e) => { console.error(e); process.exitCode = 1; });