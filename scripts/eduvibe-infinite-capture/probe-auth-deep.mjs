#!/usr/bin/env node
// Deep auth probe: fetch the auth SDK remoteEntry.js and its chunks,
// then search for the actual token/login/auth API endpoints.

import { writeFileSync, mkdirSync } from 'node:fs';

const AUTH_ORIGIN = 'https://auth.pw.eduvibe.cc.cd';
const BASE_HEADERS = {
  'content-type': 'application/json',
  'accept': 'application/json, text/plain, */*',
  'origin': 'https://pw.eduvibe.cc.cd',
  'referer': 'https://pw.eduvibe.cc.cd/',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
};

async function fetchUrl(url, headers = {}) {
  try {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);
    const res = await fetch(url, { headers: { ...BASE_HEADERS, ...headers }, signal: controller.signal });
    clearTimeout(timeout);
    return { status: res.status, body: await res.text(), url };
  } catch (e) {
    return { status: 0, error: e.message, body: '', url };
  }
}

const results = { remoteEntry: null, chunks: [], findings: [] };
const log = (msg) => console.log(msg);

async function main() {
  mkdirSync('eduvibe-recon/auth-probe', { recursive: true });

  // 1. Fetch remoteEntry.js
  log('Fetching remoteEntry.js...');
  const re = await fetchUrl(`${AUTH_ORIGIN}/remoteEntry.js`);
  results.remoteEntry = { status: re.status, size: re.body.length, url: re.url };
  if (re.status !== 200) {
    log(`Failed to fetch remoteEntry.js: ${re.status} ${re.error}`);
    writeResults();
    return;
  }
  writeFileSync('eduvibe-recon/auth-probe/remoteEntry.js', re.body);
  log(`remoteEntry.js: ${re.body.length} bytes`);

  // 2. Extract chunk URLs from remoteEntry.js
  // Webpack module federation references chunks like: "https://.../chunk-xxx.js" or relative paths
  const chunkUrls = new Set();
  const patterns = [
    /["'](\w[\w-]*\.\w+[\w-]*\.js)["']/g,
    /url:\s*["']([^"']+\.js)["']/g,
    /["']([^"'/]+\.js)["']/g,
  ];
  for (const p of patterns) {
    let m;
    while ((m = p.exec(re.body)) !== null) {
      const chunk = m[1];
      if (!chunk.includes('http') && !chunk.includes('.css')) {
        chunkUrls.add(`${AUTH_ORIGIN}/${chunk}`);
      }
    }
  }
  // Also look for explicit URL patterns
  const urlPattern = /https?:\/\/[^\s"'\\]+\.js/g;
  let m;
  while ((m = urlPattern.exec(re.body)) !== null) {
    if (m[0].includes('auth.pw.eduvibe') || m[0].includes('auth.penpencil')) {
      chunkUrls.add(m[0]);
    }
  }
  log(`Found ${chunkUrls.size} potential chunk URLs`);

  // 3. Fetch each chunk
  const allCode = [re.body];
  for (const chunkUrl of chunkUrls) {
    log(`Fetching chunk: ${chunkUrl}`);
    const chunk = await fetchUrl(chunkUrl);
    if (chunk.status === 200 && chunk.body.length > 500) {
      writeFileSync('eduvibe-recon/auth-probe/' + chunkUrl.split('/').pop(), chunk.body);
      allCode.push(chunk.body);
      results.chunks.push({ url: chunkUrl, status: chunk.status, size: chunk.body.length });
      log(`  → ${chunk.body.length} bytes`);
    } else {
      results.chunks.push({ url: chunkUrl, status: chunk.status, error: chunk.error, size: 0 });
      log(`  → ${chunk.status} ${chunk.error || ''}`);
    }
  }

  // 4. Search all code for auth/token/login endpoints
  const combined = allCode.join('\n');
  log(`\nSearching ${combined.length} bytes of JS for auth endpoints...`);

  const endpointPatterns = [
    /["']([^"']*(?:login|signin|sign-in|auth|token|bypass|session|register|oauth)[^"']*)["']/gi,
    /["'](https?:\/\/[^"']*(?:auth|login|token|bypass)[^"']*)["']/gi,
    /\b(?:api|fetch|axios|http|post|get)\s*[(\.]\s*["']([^"']+)["']/gi,
    /url:\s*["']([^"']+)["']/gi,
    /endpoint:\s*["']([^"']+)["']/gi,
    /baseURL:\s*["']([^"']+)["']/gi,
  ];

  const found = new Map();
  for (const p of endpointPatterns) {
    let m;
    while ((m = p.exec(combined)) !== null) {
      const val = m[1].trim();
      if (val.length < 3 || val.length > 200) continue;
      if (val.includes('.js') || val.includes('.css') || val.includes('.png') || val.includes('.svg')) continue;
      if (!found.has(val)) found.set(val, 0);
      found.set(val, found.get(val) + 1);
    }
  }

  // Sort by frequency and filter
  const sorted = [...found.entries()].sort((a, b) => b[1] - a[1]);
  results.findings = sorted.map(([endpoint, count]) => ({ endpoint, count }));
  log(`\nFound ${sorted.length} unique endpoint strings:`);
  for (const [endpoint, count] of sorted.slice(0, 50)) {
    log(`  [${count}] ${endpoint}`);
  }

  // Also search for the authClient module specifically
  const authClientMatch = combined.match(/.{0,200}authClient.{0,200}/g);
  if (authClientMatch) {
    results.authClientCode = authClientMatch.slice(0, 5);
    log(`\nauthClient code found (${authClientMatch.length} matches):`);
    for (const m of authClientMatch.slice(0, 3)) log(`  ${m.slice(0, 200)}`);
  }

  writeResults();
}

function writeResults() {
  writeFileSync('eduvibe-recon/probe-auth-deep.json', JSON.stringify(results, null, 2));
  log(`\nResults → eduvibe-recon/probe-auth-deep.json`);
}

main().catch(e => {
  console.error('Unhandled:', e);
  writeFileSync('eduvibe-recon/probe-auth-deep.json', JSON.stringify({ error: e.message, at: new Date().toISOString() }, null, 2));
  process.exit(1);
});
