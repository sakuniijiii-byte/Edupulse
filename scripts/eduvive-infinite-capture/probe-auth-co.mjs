/**
 * probe-auth-co.mjs — Test whether the PenPencil auth API (bypass/token) is
 * reachable on the UNBLOCKED .co domain instead of the IP-blocked
 * auth.penpencil.cc.cd.
 *
 * Runs as plain Node fetch from CI (no browser needed — .co is not
 * Cloudflare-blocked, unlike .cc.cd). Tests:
 *   1. Control: GET api.penpencil.co/v1/userLocation/getLocation (known 200)
 *   2. GET auth.penpencil.co/ — what does the auth host serve?
 *   3. POST auth.penpencil.co/bypass with several payload shapes
 *   4. POST auth.penpencil.co/token, /refresh
 *   5. POST api.penpencil.co/v1/auth/bypass and /auth/bypass variants
 *   6. POST auth.penpencil.cc.cd/bypass — confirm the IP block (expect 403)
 *   7. OPTIONS preflight on auth.penpencil.co/bypass for CORS headers
 *
 * Result → eduvive-recon/probe-auth-co.json
 */
import fs from 'node:fs';
import path from 'node:path';

const OUT = path.join(process.cwd(), 'eduvive-recon', 'probe-auth-co.json');
const results = { steps: [], endpoints: {}, errors: [] };
const log = (s) => { results.steps.push(s); console.log(s); };

async function tryFetch(label, url, opts = {}) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), 15000);
  try {
    const r = await fetch(url, { ...opts, signal: ctrl.signal, redirect: 'manual' });
    const text = await r.text().catch(() => '');
    const rec = { status: r.status, ct: r.headers.get('content-type') || '', text: text.slice(0, 600), location: r.headers.get('location') || null };
    results.endpoints[label] = rec;
    log(`  ${label}: ${r.status} ${rec.ct}`);
    if (rec.text) log(`    body: ${rec.text.replace(/\s+/g, ' ').slice(0, 250)}`);
    return rec;
  } catch (e) {
    results.endpoints[label] = { status: 0, error: String(e).slice(0, 200) };
    log(`  ${label}: FAILED ${String(e).slice(0, 150)}`);
    return null;
  } finally {
    clearTimeout(timer);
  }
}

log('=== probe-auth-co: auth API on unblocked .co domain ===');

// 1. Control — known-good unauthenticated endpoint on .co
log('\n=== STEP 1: control — api.penpencil.co/v1/userLocation/getLocation ===');
await tryFetch('control_getLocation', 'https://api.penpencil.co/v1/userLocation/getLocation', { method: 'GET' });

// 2. What does auth.penpencil.co serve?
log('\n=== STEP 2: GET auth.penpencil.co/ ===');
await tryFetch('get_auth_co', 'https://auth.penpencil.co/', { method: 'GET' });

// 3. Bypass on .co — multiple payload shapes
log('\n=== STEP 3: POST auth.penpencil.co/bypass (payload variants) ===');
const bypassPayloads = [
  ['empty', {}],
  ['clientId_system-admin', { clientId: 'system-admin' }],
  ['clientId_header', { clientId: 'system-admin', clientSecret: '' }],
];
for (const [name, body] of bypassPayloads) {
  await tryFetch(`bypass_co_${name}`, 'https://auth.penpencil.co/bypass', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
}

// 4. Token / refresh on .co
log('\n=== STEP 4: POST auth.penpencil.co/token and /refresh ===');
await tryFetch('token_co', 'https://auth.penpencil.co/token', {
  method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({}),
});
await tryFetch('refresh_co', 'https://auth.penpencil.co/refresh', {
  method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({}),
});

// 5. Auth paths on api.penpencil.co
log('\n=== STEP 5: auth paths on api.penpencil.co ===');
for (const p of ['/v1/auth/bypass', '/auth/bypass', '/v1/bypass']) {
  await tryFetch(`api_co_${p.replace(/[/]/g, '_')}`, `https://api.penpencil.co${p}`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({}),
  });
}

// 6. Confirm the .cc.cd IP block (baseline expectation: 403)
log('\n=== STEP 6: baseline — POST auth.penpencil.cc.cd/bypass (expect IP block) ===');
await tryFetch('bypass_cc_cd', 'https://auth.penpencil.cc.cd/bypass', {
  method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({}),
});

// 7. CORS preflight on .co bypass
log('\n=== STEP 7: OPTIONS preflight auth.penpencil.co/bypass ===');
await tryFetch('options_bypass_co', 'https://auth.penpencil.co/bypass', {
  method: 'OPTIONS',
  headers: {
    'Origin': 'https://pw.eduvibe.cc.cd',
    'Access-Control-Request-Method': 'POST',
    'Access-Control-Request-Headers': 'content-type',
  },
});

fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, JSON.stringify(results, null, 2));
log(`\nDONE → ${OUT}`);
