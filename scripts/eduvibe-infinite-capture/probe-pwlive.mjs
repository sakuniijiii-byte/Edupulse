#!/usr/bin/env node
// Probe http://pw.live — extract the PW main app TOKEN from localStorage and
// test whether it works for the EduVibe practice API on both api.penpencil.co
// and api.penpencil.cc.cd. Also inspect the PW auth SDK for bypass endpoints.
// Runs in GitHub Actions where Chromium is available.

import { writeFileSync, mkdirSync } from 'node:fs';
import { gateHeaders } from './header-solver.mjs';

const TARGET = 'http://pw.live';
const BATCH = '678b4cf5a3a368218a2b16e7';

async function main() {
  mkdirSync('eduvibe-recon', { recursive: true });
  const results = { steps: [], token: null, errors: [] };
  const log = (msg) => { console.log(msg); results.steps.push(msg); };

  let puppeteer;
  try {
    puppeteer = await import('puppeteer-core');
  } catch (e) {
    log(`puppeteer-core not installed: ${e.message}`);
    writeResults(results);
    process.exit(1);
  }

  let browser;
  try {
    log('Launching headless Chromium (system Chrome)...');
    const { execSync } = await import('node:child_process');
    let chromePath = process.env.CHROME_PATH;
    if (!chromePath) {
      const candidates = [
        '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable',
        '/usr/bin/chromium', '/usr/bin/chromium-browser',
        '/usr/local/bin/chrome', '/opt/google/chrome/chrome',
      ];
      for (const c of candidates) {
        try { execSync(`test -x ${c}`, { stdio: 'ignore' }); chromePath = c; break; } catch {}
      }
      if (!chromePath) {
        try {
          chromePath = execSync('which google-chrome || which google-chrome-stable || which chromium || which chromium-browser', { encoding: 'utf8' }).trim().split('\n')[0];
        } catch {}
      }
    }
    log(`Chrome path: ${chromePath || '(not found, using channel)'}`);
    browser = await puppeteer.default.launch({
      headless: 'new',
      executablePath: chromePath || undefined,
      channel: chromePath ? undefined : 'stable',
      args: [
        '--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage',
        '--disable-blink-features=AutomationControlled',
        '--disable-features=IsolateOrigins,site-per-process',
        '--disable-extensions',
        '--window-size=1920,1080',
        '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
      ],
    });
  } catch (e) {
    log(`Launch failed: ${e.message}`);
    try {
      log('Retrying with channel: stable...');
      browser = await puppeteer.default.launch({
        headless: 'new', channel: 'stable',
        args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage'],
      });
    } catch (e2) {
      log(`Retry failed: ${e2.message}`);
      writeResults(results);
      process.exit(1);
    }
  }

  try {
    const page = await browser.newPage();

    await page.evaluateOnNewDocument(() => {
      Object.defineProperty(navigator, 'webdriver', { get: () => false });
      Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3] });
      Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
      window.chrome = { runtime: {} };
    });

    // Capture network responses
    const networkLog = [];
    page.on('response', async (res) => {
      try {
        const ct = res.headers()['content-type'] || '';
        const url = res.url();
        if (url.includes('cdn-cgi') || url.includes('googleapis') || url.includes('clarity') || url.includes('facebook') || url.includes('googletagmanager') || url.includes('doubleclick') || url.includes('bat.bing')) return;
        if (ct.includes('application/json')) {
          const body = await res.text();
          if (body && body.length < 50000) {
            const hasToken = body.includes('token') || body.includes('TOKEN') || body.includes('accessToken') || body.includes('jwt');
            if (hasToken || url.includes('auth') || url.includes('token') || url.includes('bypass') || url.includes('infinite-practice') || url.includes('penpencil')) {
              networkLog.push({ type: 'response', status: res.status(), url: url.slice(0, 200), hasToken, body: body.slice(0, 1000) });
              log(`Response [${res.status()}]: ${url} hasToken=${hasToken}`);
              if (hasToken) log(`  body: ${body.slice(0, 300)}`);
            }
          }
        }
      } catch {}
    });

    // === STEP 1: Navigate to pw.live and solve Cloudflare ===
    log(`\n=== STEP 1: Navigate to ${TARGET} ===`);
    await page.goto(TARGET, { waitUntil: 'domcontentloaded', timeout: 60000 });

    for (let i = 0; i < 12; i++) {
      await new Promise(r => setTimeout(r, 5000));
      const title = await page.title();
      log(`  CF poll ${i+1}: title="${title}"`);
      if (title && title !== 'Just a moment...' && !title.includes('moment') && !title.includes('Attention Required')) {
        log('Cloudflare challenge resolved!');
        break;
      }
    }

    // Wait for app init
    log('Waiting for app to initialize (10s)...');
    await new Promise(r => setTimeout(r, 10000));

    // === STEP 2: Extract TOKEN from localStorage ===
    log('\n=== STEP 2: Extract TOKEN from localStorage ===');
    const storage = await page.evaluate(() => {
      const ls = {};
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        ls[k] = localStorage.getItem(k);
      }
      return ls;
    });
    results.localStorage = storage;

    const pwToken = storage['TOKEN'];
    const pwRefreshToken = storage['REFRESH_TOKEN'];
    log(`  TOKEN: ${pwToken ? pwToken.slice(0, 40) + '...' : '(none)'} (${pwToken ? pwToken.length : 0} chars)`);
    log(`  REFRESH_TOKEN: ${pwRefreshToken ? pwRefreshToken.slice(0, 40) + '...' : '(none)'}`);
    log(`  AUTH_CONFIG: ${storage['AUTH_CONFIG'] ? storage['AUTH_CONFIG'].slice(0, 200) : '(none)'}`);

    // Try to parse AUTH_CONFIG
    if (storage['AUTH_CONFIG']) {
      try {
        const authConfig = JSON.parse(storage['AUTH_CONFIG']);
        log(`  AUTH_CONFIG parsed: ${JSON.stringify(authConfig).slice(0, 300)}`);
        results.authConfig = authConfig;
      } catch {
        log(`  AUTH_CONFIG (raw): ${storage['AUTH_CONFIG'].slice(0, 300)}`);
      }
    }

    if (pwToken) {
      results.token = pwToken;
      log(`*** PW TOKEN FOUND (${pwToken.length} chars) ***`);
    }

    // === STEP 3: Test practice API on api.penpencil.co with PW token ===
    log('\n=== STEP 3: Test practice API on api.penpencil.co with PW token ===');
    const apiCoTests = [
      { url: `https://api.penpencil.co/infinite-practice/subjects?batchId=${BATCH}`, method: 'GET' },
      { url: `https://api.penpencil.co/infinite-practice/chapters?batchId=${BATCH}&subjectId=iydv16vvyph4i0hajzqbqxk2t`, method: 'GET' },
    ];

    for (const test of apiCoTests) {
      try {
        const resp = await page.evaluate(async (url, method, token) => {
          try {
            const r = await fetch(url, {
              method,
              headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`,
              },
            });
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 3000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, test.url, test.method, pwToken);

        log(`  GET ${test.url.slice(0, 60)} → ${resp.status || resp.error}`);
        if (resp.text) log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 300)}`);
        results[`apiCo_${test.url.split('/').pop().split('?')[0]}`] = resp;
      } catch (e) {
        log(`  api.penpencil.co test error: ${e.message}`);
      }
    }

    // === STEP 4: Test practice API on api.penpencil.cc.cd with PW token ===
    log('\n=== STEP 4: Test practice API on api.penpencil.cc.cd with PW token ===');
    const apiCcTests = [
      { url: `https://api.penpencil.cc.cd/infinite-practice/subjects?batchId=${BATCH}`, method: 'GET' },
      { url: `https://api.penpencil.cc.cd/infinite-practice/chapters?batchId=${BATCH}&subjectId=iydv16vvyph4i0hajzqbqxk2t`, method: 'GET' },
    ];

    for (const test of apiCcTests) {
      try {
        const resp = await page.evaluate(async (url, method, token) => {
          try {
            const r = await fetch(url, {
              method,
              headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`,
              },
            });
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 3000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, test.url, test.method, pwToken);

        log(`  GET ${test.url.slice(0, 60)} → ${resp.status || resp.error}`);
        if (resp.text) log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 300)}`);
        results[`apiCc_${test.url.split('/').pop().split('?')[0]}`] = resp;
      } catch (e) {
        log(`  api.penpencil.cc.cd test error: ${e.message}`);
      }
    }

    // === STEP 5: Test with gate headers + PW token ===
    log('\n=== STEP 5: Test practice API with gate headers + PW token ===');
    const gateTestUrl = `https://api.penpencil.cc.cd/infinite-practice/subjects?batchId=${BATCH}`;
    try {
      const gate = await gateHeaders({ method: 'GET', url: gateTestUrl });
      log(`  Gate headers: sig=${gate['x-request-signature'].slice(0, 20)}... ts=${gate['x-request-timestamp']} nonce=${gate['x-puzzle-nonce']}`);

      const resp = await page.evaluate(async (url, token, gate) => {
        try {
          const r = await fetch(url, {
            method: 'GET',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${token}`,
              'x-request-signature': gate['x-request-signature'],
              'x-request-timestamp': gate['x-request-timestamp'],
              'x-puzzle-nonce': gate['x-puzzle-nonce'],
            },
          });
          const text = await r.text();
          return { status: r.status, text: text.slice(0, 3000), ct: r.headers.get('content-type') };
        } catch (e) {
          return { error: e.message };
        }
      }, gateTestUrl, pwToken, gate);

      log(`  GET ${gateTestUrl.slice(0, 60)} → ${resp.status || resp.error}`);
      if (resp.text) log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 300)}`);
      results.gateTest_subjects = resp;

      if (resp.status === 200) {
        log('*** PRACTICE API ACCESS SUCCESSFUL WITH PW TOKEN + GATE HEADERS ***');
      }
    } catch (e) {
      log(`  Gate test error: ${e.message}`);
    }

    // === STEP 6: Check PW auth SDK for API URLs ===
    log('\n=== STEP 6: Check PW auth SDK for API URLs ===');
    try {
      // Fetch the PW auth SDK loader
      const sdkResp = await fetch('https://static.pw.live/web/sdk/auth-new/prod/pw-auth-sdk-loader.js?version=1.8.1');
      const sdkText = await sdkResp.text();
      log(`  Auth SDK: ${sdkText.length} bytes, status ${sdkResp.status}`);

      // Search for API URLs
      const urls = [...sdkText.matchAll(/https?:\/\/[a-zA-Z0-9.-]+[a-zA-Z0-9/_-]*/g)].map(m => m[0]);
      const uniqueUrls = [...new Set(urls)].filter(u => u.includes('auth') || u.includes('api') || u.includes('penpencil') || u.includes('bypass') || u.includes('token'));
      log(`  API URLs in SDK: ${uniqueUrls.join(', ')}`);
      results.authSdkUrls = uniqueUrls;

      // Search for bypass endpoint
      const bypassMatch = sdkText.match(/.{0,100}bypass.{0,100}/gi);
      if (bypassMatch) {
        log(`  Bypass references: ${bypassMatch.slice(0, 5).join(' | ')}`);
        results.authSdkBypass = bypassMatch.slice(0, 10);
      }
    } catch (e) {
      log(`  Auth SDK check error: ${e.message}`);
    }

    // === STEP 7: Try auth SDK endpoints on api.penpencil.co ===
    log('\n=== STEP 7: Try auth endpoints on api.penpencil.co ===');
    const coAuthTests = [
      { path: '/bypass', method: 'POST', body: {} },
      { path: '/token', method: 'POST', body: {} },
      { path: '/refresh', method: 'POST', body: { REFRESH_TOKEN: pwRefreshToken } },
    ];

    for (const at of coAuthTests) {
      try {
        const resp = await page.evaluate(async (apiBase, path, method, body, token) => {
          try {
            const opts = { method, headers: { 'Content-Type': 'application/json' } };
            if (body) opts.body = JSON.stringify(body);
            if (token) opts.headers['Authorization'] = `Bearer ${token}`;
            const r = await fetch(apiBase + path, opts);
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 2000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, 'https://api.penpencil.co', at.path, at.method, at.body, pwToken);

        log(`  ${at.method} ${at.path} → ${resp.status || resp.error}`);
        if (resp.text && !resp.text.startsWith('<!doctype') && !resp.text.startsWith('<html')) {
          log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 200)}`);
        }
        results[`coAuth_${at.method}_${at.path}`] = resp;

        if (resp.text) {
          const tokenMatch = resp.text.match(/"token"\s*:\s*"([^"]+)"/);
          if (tokenMatch && !results.token) {
            results.token = tokenMatch[1];
            log(`*** TOKEN FOUND via ${at.method} ${at.path} (${results.token.length} chars) ***`);
          }
        }
      } catch (e) {
        log(`  ${at.method} ${at.path} error: ${e.message}`);
      }
    }

    results.networkLog = networkLog.slice(0, 50);

  } catch (e) {
    results.errors.push(e.message);
    log(`Error: ${e.message}`);
  } finally {
    if (browser) await browser.close();
  }

  writeResults(results);
}

function writeResults(results) {
  writeFileSync('eduvibe-recon/probe-pwlive.json', JSON.stringify(results, null, 2));
  if (results.token) {
    writeFileSync('eduvibe-recon/guest-token.txt', results.token);
    console.log(`\n*** TOKEN SAVED to eduvibe-recon/guest-token.txt ***`);
  }
  console.log(`\nResults → eduvibe-recon/probe-pwlive.json`);
}

main().catch(e => {
  console.error('Unhandled:', e);
  try { mkdirSync('eduvibe-recon', { recursive: true }); writeFileSync('eduvibe-recon/probe-pwlive.json', JSON.stringify({ error: e.message, at: new Date().toISOString() }, null, 2)); } catch {}
  process.exit(1);
});
