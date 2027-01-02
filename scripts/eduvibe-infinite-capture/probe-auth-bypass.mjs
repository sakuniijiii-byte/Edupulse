#!/usr/bin/env node
// Bypass probe: try to get past Cloudflare on auth.penpencil.cc.cd/bypass
// by mimicking browser behavior: page visit → cookies → bypass POST.

import { writeFileSync, mkdirSync } from 'node:fs';

const AUTH_API = 'https://auth.penpencil.cc.cd';
const SITE = 'https://pw.eduvibe.cc.cd';
const AUTH_PW = 'https://auth.pw.eduvibe.cc.cd';

const BASE_HEADERS = {
  'accept': 'application/json, text/plain, */*',
  'accept-language': 'en-US,en;q=0.9',
  'accept-encoding': 'gzip, deflate, br',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
};

const results = [];
const log = (label, r) => {
  results.push({ label, ...r });
  const err = r.error ? ' err=' + r.error : '';
  const body = r.body ? ' ' + (r.body || '').slice(0, 200) : '';
  console.log(`[${label}] status=${r.status}${err}${body}`);
};

async function fetchWithCookies(url, headers = {}, cookieJar = null) {
  try {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);
    const h = { ...BASE_HEADERS, ...headers };
    if (cookieJar) h['cookie'] = cookieJar;
    const res = await fetch(url, { headers: h, signal: controller.signal, redirect: 'follow' });
    clearTimeout(timeout);
    const text = await res.text();
    // Extract cookies from response
    const setCookie = res.headers.get('set-cookie');
    return { status: res.status, body: text.slice(0, 500), setCookie, url };
  } catch (e) {
    return { status: 0, error: e.message, body: '', url };
  }
}

async function main() {
  mkdirSync('eduvibe-recon', { recursive: true });

  // 1. Visit the site first to get Cloudflare cookies
  log('GET site (get CF cookies)', await fetchWithCookies(`${SITE}/infinite-practice?batchId=678b4cf5a3a368218a2b16e7`));

  // 2. Try bypass with browser headers (no cookies)
  log('POST bypass browser-headers', await fetchWithCookies(
    `${AUTH_API}/bypass`,
    { 'content-type': 'application/json', 'origin': SITE, 'referer': `${SITE}/` },
  ));

  // 3. Try bypass with full browser headers + CF-specific headers
  log('POST bypass +cf-headers', await fetchWithCookies(
    `${AUTH_API}/bypass`,
    {
      'content-type': 'application/json',
      'origin': SITE,
      'referer': `${SITE}/`,
      'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
      'sec-ch-ua-mobile': '?0',
      'sec-ch-ua-platform': '"Windows"',
      'sec-fetch-dest': 'empty',
      'sec-fetch-mode': 'cors',
      'sec-fetch-site': 'cross-site',
    },
  ));

  // 4. Try GET on auth.penpencil.cc.cd/bypass
  log('GET auth.penpencil /bypass', await fetchWithCookies(`${AUTH_API}/bypass`, { 'origin': SITE, 'referer': `${SITE}/` }));

  // 5. Try the auth.pw.eduvibe.cc.cd bypass with different methods
  log('POST auth.pw.eduvibe /bypass +headers', await fetchWithCookies(
    `${AUTH_PW}/bypass`,
    {
      'content-type': 'application/json',
      'origin': SITE,
      'referer': `${SITE}/`,
      'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
      'sec-ch-ua-mobile': '?0',
      'sec-ch-ua-platform': '"Windows"',
      'sec-fetch-dest': 'empty',
      'sec-fetch-mode': 'cors',
      'sec-fetch-site': 'cross-site',
    },
    {},
  ));

  // 6. Try with body variations on auth.penpencil
  log('POST bypass body {}', await fetchWithCookies(
    `${AUTH_API}/bypass`,
    { 'content-type': 'application/json', 'origin': SITE, 'referer': `${SITE}/` },
    {},
  ));

  // 7. Try OPTIONS preflight
  log('OPTIONS bypass', await fetchWithCookies(`${AUTH_API}/bypass`, {
    'origin': SITE,
    'access-control-request-method': 'POST',
    'access-control-request-headers': 'content-type',
  }));

  // 8. Try the /kms/v3/quorum/derive-session-ticket endpoint
  log('POST /kms/v3/quorum/derive-session-ticket', await fetchWithCookies(
    `${AUTH_API}/kms/v3/quorum/derive-session-ticket`,
    { 'content-type': 'application/json', 'origin': SITE, 'referer': `${SITE}/` },
    {},
  ));

  // 9. Try auth.pw.eduvibe.cc.cd/kms/v3/quorum/derive-session-ticket
  log('POST auth.pw /kms/derive-session-ticket', await fetchWithCookies(
    `${AUTH_PW}/kms/v3/quorum/derive-session-ticket`,
    { 'content-type': 'application/json', 'origin': SITE, 'referer': `${SITE}/` },
    {},
  ));

  // 10. Try visiting auth.penpencil.cc.cd first to get cookies, then bypass
  const visit = await fetchWithCookies(`${AUTH_API}/`, { 'origin': SITE, 'referer': `${SITE}/` });
  log('GET auth.penpencil root', visit);
  const cookies = visit.setCookie;
  if (cookies) {
    log('POST bypass with auth cookies', await fetchWithCookies(
      `${AUTH_API}/bypass`,
      { 'content-type': 'application/json', 'origin': SITE, 'referer': `${SITE}/` },
      cookies,
    ));
  }

  writeFileSync('eduvibe-recon/probe-auth-bypass.json', JSON.stringify({ at: new Date().toISOString(), results }, null, 2));
  console.log(`\nProbe complete: ${results.length} attempts.`);
  process.exit(0);
}

main().catch(e => {
  console.error('Unhandled:', e);
  try { mkdirSync('eduvibe-recon', { recursive: true }); writeFileSync('eduvibe-recon/probe-auth-bypass.json', JSON.stringify({ at: new Date().toISOString(), error: e.message, results }, null, 2)); } catch {}
  process.exit(1);
});
