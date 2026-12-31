#!/usr/bin/env node
// Live recon of https://web.getmarks.app — downloads the JS chunks the site
// actually ships and extracts the API surface it calls.
//
// Why: the sandbox used for the original research could not reach the host, so
// every endpoint in docs/getmarks-books-questions-endpoints.md came from
// archived snapshots. This script runs anywhere with normal internet egress
// (your laptop, or the getmarks-probe GitHub Actions workflow) and answers the
// open questions from the live bundle instead: which host the API lives on,
// what base URL the axios instance uses, and which versioned paths the route
// chunks call.
//
//   node scripts/getmarks-recon.mjs --out docs/getmarks-probe
//   node scripts/getmarks-recon.mjs --base https://web.getmarks.app --max-chunks 400 --json
//
// Writes <out>/live-chunks.md (human report) and <out>/live-chunks.json (raw
// matches). Only GETs to the site itself; no token is needed or used.

import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : def; };
const BASE = (opt('base', 'https://web.getmarks.app')).replace(/\/+$/, '');
const OUT = opt('out', 'docs/getmarks-probe');
const MAX_CHUNKS = Number(opt('max-chunks', '400'));
const MAX_CHUNK_BYTES = 4 * 1024 * 1024;
const CONCURRENCY = 8;
const JSON_OUT = args.includes('--json');
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function get(url) {
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const res = await fetch(url, { headers: { 'user-agent': UA, accept: '*/*' }, redirect: 'follow' });
      const text = await res.text();
      return { ok: res.ok, status: res.status, finalUrl: res.url, text: text.slice(0, MAX_CHUNK_BYTES), bytes: text.length };
    } catch (e) {
      if (attempt === 2) return { ok: false, status: 0, finalUrl: url, text: '', bytes: 0, error: String((e && e.message) || e) };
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
const abs = (u, base = BASE) => { try { return new URL(u, base).href; } catch { return null; } };

// ---- patterns -------------------------------------------------------------
// "/api/v4/..." quoted strings, template literals and concatenations
const API_PATH_RE = /["'`](\/api\/v\d\/[A-Za-z0-9_\-./${}:?=&]+)["'`]/g;
// "/v4/..." style paths (the axios baseURL may already include /api)
const VER_PATH_RE = /["'`](\/v[1-4]\/[A-Za-z0-9_\-./${}:?=&]+)["'`]/g;
// any string that looks like a resource path, e.g. "neet/books", "cpyqb/chapters/"
const RES_PATH_RE = /["'`]([A-Za-z0-9_\-/]*(?:cpyqb|neet|tbs|ncert|marks-selected|allQsBank|medical-pyq|dpp|pyq-mock|custom-test|notebook|dashboard|points-leaderboard|learning-activity|targets|assignment|question-set|video-solution)[A-Za-z0-9_\-./${}:?=&]*)["'`]/g;
// call sites: .get("/v4/...") / .post(`/v3/...`)
const CALL_RE = /\.(get|post|put|patch|delete)\(\s*[`"']([^`"']{1,140})[`"']/g;
const BASEURL_RE = /baseURL\s*[:=]\s*["'`]([^"'`]{1,200})["'`]/g;
const HOST_RE = /https?:\/\/[a-z0-9.-]*(?:getmarks|mathongo)[a-z0-9.-]*(?::\d+)?/gi;
const AXIOS_RE = /axios\.create\(([^)]{0,200})\)/g;
const API_ENV_RE = /(?:NEXT_PUBLIC|PUBLIC|REACT_APP)_[A-Z0-9_]*(?:API|BASE|HOST|URL)[A-Z0-9_]*["'`]?\s*[:=]\s*["'`]([^"'`]{1,160})["'`]/g;

async function main() {
  await mkdir(OUT, { recursive: true });
  const pages = [];
  const chunkUrls = new Set();

  // 1) entry pages
  let buildId = null;
  for (const p of ['/login/', '/']) {
    const r = await get(BASE + p);
    const title = (r.text.match(/<title[^>]*>([^<]{0,200})<\/title>/i) || [])[1] || null;
    pages.push({ path: p, status: r.status, finalUrl: r.finalUrl, bytes: r.bytes, title });
    const b = r.text.match(/"buildId":"([^"]+)"/);
    if (b) buildId = b[1];
    for (const s of scriptsFrom(r.text)) {
      const a = abs(s);
      if (a && a.includes('/_next/static/') && a.endsWith('.js')) chunkUrls.add(a);
    }
  }

  // 2) the build manifest lists every page chunk
  let manifestNote = 'no __NEXT_DATA__ buildId found';
  if (buildId) {
    const mf = await get(`${BASE}/_next/static/${buildId}/_buildManifest.js`);
    if (mf.ok) {
      let n = 0;
      for (const m of mf.text.matchAll(/"([^"]+)":\[([^\]]*)\]/g)) {
        for (const c of m[2].matchAll(/"([^"]+)"/g)) {
          const a = abs(`${BASE}/_next/static/${buildId}/${c[1]}`);
          if (a && a.endsWith('.js') && chunkUrls.size < MAX_CHUNKS) { chunkUrls.add(a); n++; }
        }
      }
      manifestNote = `${n} chunk entries from _buildManifest.js`;
    } else manifestNote = `_buildManifest.js → HTTP ${mf.status}`;
  }

  // 3) download chunks
  const chunks = new Map(); // url -> text
  const queue = [...chunkUrls].slice(0, MAX_CHUNKS);
  const total = queue.length;
  let done = 0, okCount = 0;
  await Promise.all(Array.from({ length: Math.min(CONCURRENCY, Math.max(1, queue.length)) }, async () => {
    while (queue.length) {
      const u = queue.shift();
      const r = await get(u);
      if (r.ok) { chunks.set(u, r.text); okCount++; }
      done++;
      if (done % 50 === 0) console.error(`chunks ${done}/${total}`);
    }
  }));

  // 4) scan
  const apiPaths = new Map(), hosts = new Map(), baseUrls = new Map(), envUrls = new Map();
  const calls = [], axios = [], hostCtx = [];
  const add = (map, key, file) => { if (!map.has(key)) map.set(key, new Set()); map.get(key).add(file); };
  for (const [url, text] of chunks) {
    if (!text) continue;
    const file = url.replace(/^https?:\/\/[^/]+\//, '');
    for (const re of [API_PATH_RE, VER_PATH_RE, RES_PATH_RE]) {
      for (const m of text.matchAll(re)) {
        const p = m[1];
        if (p.length > 4 && (re === RES_PATH_RE ? /[/-]/.test(p) : true)) add(apiPaths, p, file);
      }
    }
    for (const m of text.matchAll(BASEURL_RE)) add(baseUrls, m[1], file);
    for (const m of text.matchAll(API_ENV_RE)) add(envUrls, m[1], file);
    for (const m of text.matchAll(HOST_RE)) {
      add(hosts, m[0].replace(/\/$/, ''), file);
      if (hostCtx.length < 40) {
        const i = m.index;
        hostCtx.push({ chunk: file, host: m[0], ctx: text.slice(Math.max(0, i - 90), i + 90).replace(/\s+/g, ' ') });
      }
    }
    for (const m of text.matchAll(CALL_RE)) if (calls.length < 400) calls.push({ method: m[1].toUpperCase(), path: m[2], chunk: file });
    for (const m of text.matchAll(AXIOS_RE)) if (axios.length < 20) axios.push({ chunk: file, args: m[1].replace(/\s+/g, ' ').slice(0, 160) });
  }

  // 5) report
  const clean = (p) => p.replace(/\$\{[^}]*\}/g, '{}').replace(/\/+$/, '');
  const byPrefix = new Map();
  for (const [p] of apiPaths) {
    const c = clean(p);
    const bucket = c.split('/').slice(0, 4).join('/') || c;
    if (!byPrefix.has(bucket)) byPrefix.set(bucket, new Set());
    byPrefix.get(bucket).add(c);
  }

  const md = [];
  md.push(`# getmarks live chunk recon — ${new Date().toISOString()}`, '');
  md.push(`Base \`${BASE}\` · buildId \`${buildId || '—'}\` · ${manifestNote}`, '');
  md.push(`Chunks: ${total} queued, ${okCount} downloaded · ${apiPaths.size} distinct path strings · ${calls.length} call sites`, '');
  md.push('## Entry pages', '', '| path | status | final URL | title |', '|---|---|---|---|');
  for (const p of pages) md.push(`| \`${p.path}\` | ${p.status} | \`${p.finalUrl}\` | ${p.title || '—'} |`);
  md.push('', '## API host / base URL', '');
  if (hosts.size) {
    md.push('| host | found in |', '|---|---|');
    for (const [k, v] of hosts) md.push(`| \`${k}\` | ${[...v].slice(0, 4).map((f) => '`' + f + '`').join(', ')} |`);
  } else md.push('_no getmarks host literal found_');
  if (baseUrls.size || envUrls.size) {
    md.push('', '| baseURL / env value | found in |', '|---|---|');
    for (const [k, v] of baseUrls) md.push(`| \`${k}\` | ${[...v].slice(0, 3).map((f) => '`' + f + '`').join(', ')} |`);
    for (const [k, v] of envUrls) md.push(`| \`${k}\` | ${[...v].slice(0, 3).map((f) => '`' + f + '`').join(', ')} |`);
  }
  if (hostCtx.length) {
    md.push('', '### Host context (90 chars each side)', '');
    for (const h of hostCtx.slice(0, 25)) md.push(`- \`${h.chunk}\` … \`${h.ctx.replace(/`/g, "'")}\` …`);
  }
  if (axios.length) { md.push('', '## axios.create() call sites', ''); for (const a of axios) md.push(`- \`${a.chunk}\` → \`${a.args}\``); }
  md.push('', '## Versioned / resource paths by prefix', '');
  for (const [bucket, set] of [...byPrefix.entries()].sort()) {
    md.push(`### \`${bucket}\``, '');
    for (const p of [...set].sort()) md.push(`- \`${p}\``);
    md.push('');
  }
  if (calls.length) {
    md.push('## Call sites (method + path)', '', '| method | path | chunk |', '|---|---|---|');
    for (const c of calls.slice(0, 300)) md.push(`| ${c.method} | \`${c.path.replace(/\|/g, '\\|')}\` | \`${c.chunk}\` |`);
  }

  const report = md.join('\n') + '\n';
  await writeFile(path.join(OUT, 'live-chunks.md'), report);
  await writeFile(path.join(OUT, 'live-chunks.json'), JSON.stringify({
    generatedAt: new Date().toISOString(), base: BASE, buildId, manifestNote, pages,
    chunks: { queued: total, ok: okCount },
    hosts: Object.fromEntries([...hosts].map(([k, v]) => [k, [...v]])),
    baseUrls: Object.fromEntries([...baseUrls].map(([k, v]) => [k, [...v]])),
    envUrls: Object.fromEntries([...envUrls].map(([k, v]) => [k, [...v]])),
    apiPaths: Object.fromEntries([...apiPaths].map(([k, v]) => [k, [...v]])),
    calls: calls.slice(0, 400), axios, hostCtx,
  }, null, 2));

  const summary = {
    base: BASE, buildId, chunks: total, ok: okCount, pages: pages.map((p) => `${p.path}→${p.status}`),
    hosts: [...hosts.keys()], baseUrls: [...baseUrls.keys()], envUrls: [...envUrls.keys()],
    apiPaths: apiPaths.size, calls: calls.length,
  };
  if (JSON_OUT) console.log(JSON.stringify(summary, null, 2));
  else {
    console.log(JSON.stringify(summary));
    console.log(`wrote ${path.join(OUT, 'live-chunks.md')} and live-chunks.json`);
  }
}

main().catch((e) => { console.error(e); process.exitCode = 1; });