#!/usr/bin/env node
// Browser probe v3: Use headless Chromium to solve Cloudflare on pw.eduvibe.cc.cd,
// then test practice API endpoints from the correct Origin. Also try auth endpoints
// on api.penpencil.cc.cd and intercept the app's bypass call.
// Runs in GitHub Actions where Chromium is available.

import { writeFileSync, mkdirSync } from 'node:fs';
import { gateHeaders } from './header-solver.mjs';

const SITE = 'https://pw.eduvibe.cc.cd';
const AUTH_ORIGIN = 'https://auth.pw.eduvibe.cc.cd';
const API_ORIGIN = 'https://api.penpencil.cc.cd';
const BATCH = '678b4cf5a3a368218a2b16e7';
const TARGET_URL = `${SITE}/infinite-practice?batchId=${BATCH}&epuidrive=1`;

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

    // Remove webdriver flags
    await page.evaluateOnNewDocument(() => {
      Object.defineProperty(navigator, 'webdriver', { get: () => false });
      Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3] });
      Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
      window.chrome = { runtime: {} };
    });

    // Capture all JSON responses
    const networkTokens = [];
    page.on('response', async (res) => {
      try {
        const ct = res.headers()['content-type'] || '';
        const url = res.url();
        if (ct.includes('application/json') && !url.includes('cdn-cgi')) {
          const body = await res.text();
          if (body && body.length < 50000) {
            const hasToken = body.includes('token') || body.includes('TOKEN') || body.includes('accessToken') || body.includes('jwt') || body.includes('sessionId') || body.includes('userToken');
            if (hasToken || url.includes('bypass') || url.includes('auth') || url.includes('token') || url.includes('session') || url.includes('infinite-practice')) {
              networkTokens.push({ url: url.slice(0, 150), status: res.status(), hasToken, body: body.slice(0, 1000) });
              log(`Network response [${res.status()}]: ${url} hasToken=${hasToken}`);
              if (hasToken) log(`  body: ${body.slice(0, 300)}`);
            }
          }
        }
      } catch {}
    });

    // === STEP 1: Navigate to practice page and solve Cloudflare ===
    log(`\n=== STEP 1: Navigate to ${TARGET_URL} ===`);
    await page.goto(TARGET_URL, { waitUntil: 'domcontentloaded', timeout: 60000 });

    for (let i = 0; i < 12; i++) {
      await new Promise(r => setTimeout(r, 5000));
      const title = await page.title();
      log(`  CF poll ${i+1}: title="${title}"`);
      if (title && title !== 'Just a moment...' && !title.includes('moment')) {
        log('Cloudflare challenge resolved!');
        break;
      }
    }

    // Wait for app init
    log('Waiting for app to initialize (10s)...');
    await new Promise(r => setTimeout(r, 10000));

    // === STEP 1b: Check auth SPA remoteEntry.js for different authApiUrl ===
    log('\n=== STEP 1b: Check auth.pw.eduvibe.cc.cd remoteEntry.js for authApiUrl ===');
    try {
      // Fetch the auth SPA's remoteEntry.js and search for authApiUrl
      const remoteEntry = await fetch(`${AUTH_ORIGIN}/remoteEntry.js`);
      const remoteText = await remoteEntry.text();
      log(`  remoteEntry.js: ${remoteText.length} bytes, status ${remoteEntry.status}`);

      // Search for authApiUrl
      const authApiMatch = remoteText.match(/authApiUrl[^,}]{1,100}/);
      if (authApiMatch) {
        log(`  authApiUrl found: ${authApiMatch[0]}`);
        results.authSpaAuthApiUrl = authApiMatch[0];
      } else {
        log('  authApiUrl NOT found in remoteEntry.js');
      }

      // Search for all URLs in the bundle
      const urls = [...remoteText.matchAll(/https?:\/\/[a-zA-Z0-9.-]+[a-zA-Z0-9/_-]*/g)].map(m => m[0]);
      const uniqueUrls = [...new Set(urls)].filter(u => u.includes('auth') || u.includes('penpencil') || u.includes('eduvibe'));
      log(`  URLs in bundle: ${uniqueUrls.join(', ')}`);
      results.authSpaUrls = uniqueUrls;
    } catch (e) {
      log(`  remoteEntry.js fetch error: ${e.message}`);
    }

    // === STEP 1c: Try KMS session-ticket endpoint ===
    log('\n=== STEP 1c: Try KMS derive-session-ticket endpoint ===');
    const kmsTests = [
      { url: `${SITE}/kms/v3/quorum/derive-session-ticket`, method: 'POST' },
      { url: `${SITE}/kms/v3/quorum/derive-session-ticket`, method: 'GET' },
      { url: `${API_ORIGIN}/kms/v3/quorum/derive-session-ticket`, method: 'POST' },
      { url: `${API_ORIGIN}/kms/v3/quorum/derive-session-ticket`, method: 'GET' },
    ];

    for (const kms of kmsTests) {
      try {
        const resp = await page.evaluate(async (kms) => {
          try {
            const r = await fetch(kms.url, {
              method: kms.method,
              headers: { 'Content-Type': 'application/json' },
              body: kms.method === 'POST' ? JSON.stringify({}) : undefined,
            });
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 2000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, kms);
        log(`  ${kms.method} ${kms.url.slice(0, 50)} → ${resp.status || resp.error}`);
        if (resp.text && !resp.text.startsWith('<!doctype')) {
          log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 300)}`);
        }
        const label = `kms_${kms.method}_${kms.url.includes('eduvibe') ? 'site' : 'api'}`;
        results[label] = resp;

        if (resp.text) {
          const tokenMatch = resp.text.match(/"token"\s*:\s*"([^"]+)"/);
          const ticketMatch = resp.text.match(/"ticket"\s*:\s*"([^"]+)"/);
          const sessionMatch = resp.text.match(/"session[_-]?ticket"\s*:\s*"([^"]+)"/);
          let found = tokenMatch || ticketMatch || sessionMatch;
          if (found && !results.token) {
            results.token = found[1];
            log(`*** TOKEN/TICKET FOUND via KMS endpoint (${results.token.length} chars) ***`);
          }
        }
      } catch (e) {
        log(`  KMS test error: ${e.message}`);
      }
    }

    // === STEP 2: Test practice API from correct Origin ===
    log('\n=== STEP 2: Test practice API from correct Origin ===');
    const practiceTests = [
      { path: `/infinite-practice/subjects?batchId=${BATCH}`, method: 'GET' },
      { path: `/infinite-practice/chapters?batchId=${BATCH}&subjectId=iydv16vvyph4i0hajzqbqxk2t`, method: 'GET' },
    ];

    for (const pt of practiceTests) {
      try {
        const resp = await page.evaluate(async (apiBase, pt) => {
          try {
            const r = await fetch(apiBase + pt.path, { method: pt.method, headers: { 'Content-Type': 'application/json' } });
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 3000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, API_ORIGIN, pt);
        log(`  GET ${pt.path.slice(0, 50)} → ${resp.status || resp.error}`);
        if (resp.text) log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 300)}`);
        results[`practiceTest_${pt.path.split('?')[0].split('/').pop()}`] = resp;

        if (resp.text) {
          const tokenMatch = resp.text.match(/"token"\s*:\s*"([^"]+)"/);
          if (tokenMatch && !results.token) {
            results.token = tokenMatch[1];
            log(`*** TOKEN FOUND in practice API response (${results.token.length} chars) ***`);
          }
        }
      } catch (e) {
        log(`  practice test error: ${e.message}`);
      }
    }

    // === STEP 2b: Try CORS proxies to fetch bypass token from non-blocked IP ===
    log('\n=== STEP 2b: Try CORS proxies for auth.penpencil.cc.cd/bypass ===');
    const proxies = [
      { name: 'corsproxy.io', url: (target) => `https://corsproxy.io/?url=${encodeURIComponent(target)}` },
      { name: 'allorigins_raw', url: (target) => `https://api.allorigins.win/raw?url=${encodeURIComponent(target)}` },
      { name: 'allorigins_get', url: (target) => `https://api.allorigins.win/get?url=${encodeURIComponent(target)}` },
      { name: 'codetabs', url: (target) => `https://api.codetabs.com/v1/proxy?quest=${encodeURIComponent(target)}` },
      { name: 'thingproxy', url: (target) => `https://thingproxy.freeboard.io/fetch/${target}` },
      { name: 'jina_reader', url: (target) => `https://r.jina.ai/${target}` },
      { name: 'cors_sh', url: (target) => `https://proxy.cors.sh/${target}` },
    ];
    const bypassTarget = 'https://auth.penpencil.cc.cd/bypass';

    // Use Node.js fetch directly — no browser CORS restrictions
    for (const proxy of proxies) {
      for (const method of ['POST', 'GET']) {
        try {
          log(`Trying ${proxy.name} (${method})...`);
          const opts = { method, headers: { 'Content-Type': 'application/json' } };
          if (method === 'POST') opts.body = JSON.stringify({});

          const resp = await fetch(proxy.url(bypassTarget), opts);
          const text = await resp.text();
          log(`  ${proxy.name} ${method} → ${resp.status}`);
          if (text) log(`    ct: ${resp.headers.get('content-type')}, body: ${text.slice(0, 300)}`);
          results[`proxy_${proxy.name}_${method}`] = { status: resp.status, text: text.slice(0, 3000), ct: resp.headers.get('content-type') };

          if (text) {
            const tokenMatch = text.match(/"token"\s*:\s*"([^"]+)"/);
            const authTokenMatch = text.match(/"auth[_-]?token"\s*:\s*"([^"]+)"/);
            const accessTokenMatch = text.match(/"access[_-]?token"\s*:\s*"([^"]+)"/);
            const dataTokenMatch = text.match(/"data"\s*:\s*{[^}]*"token"\s*:\s*"([^"]+)"/);
            let found = tokenMatch || authTokenMatch || accessTokenMatch || dataTokenMatch;
            if (found && !results.token) {
              results.token = found[1];
              log(`*** TOKEN FOUND via ${proxy.name} ${method} (${results.token.length} chars) ***`);
            }
          }
          if (results.token) break;
        } catch (e) {
          log(`  ${proxy.name} ${method} error: ${e.message}`);
          results[`proxy_${proxy.name}_${method}`] = { error: e.message };
        }
      }
      if (results.token) break;
    }

    // === STEP 2c: Test practice API with gate headers but NO token ===
    log('\n=== STEP 2c: Test practice API with gate headers, no token ===');
    const gateTestUrls = [
      { url: `${API_ORIGIN}/infinite-practice/subjects?batchId=${BATCH}`, method: 'GET' },
      { url: `${API_ORIGIN}/infinite-practice/chapters?batchId=${BATCH}&subjectId=iydv16vvyph4i0hajzqbqxk2t`, method: 'GET' },
    ];

    for (const gt of gateTestUrls) {
      try {
        log(`Generating gate headers for ${gt.url.slice(0, 60)}...`);
        const gate = await gateHeaders({ method: gt.method, url: gt.url });
        log(`  Gate headers: sig=${gate['x-request-signature'].slice(0, 20)}... ts=${gate['x-request-timestamp']} nonce=${gate['x-puzzle-nonce']}`);

        const resp = await page.evaluate(async (apiBase, path, gate) => {
          try {
            const r = await fetch(apiBase + path, {
              method: 'GET',
              headers: {
                'Content-Type': 'application/json',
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
        }, API_ORIGIN, gt.url.replace(API_ORIGIN, ''), gate);

        log(`  GET ${gt.url.slice(0, 50)} → ${resp.status || resp.error}`);
        if (resp.text) log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 400)}`);
        const label = `gateTest_${gt.url.split('?')[0].split('/').pop()}`;
        results[label] = resp;

        if (resp.text) {
          const tokenMatch = resp.text.match(/"token"\s*:\s*"([^"]+)"/);
          if (tokenMatch && !results.token) {
            results.token = tokenMatch[1];
            log(`*** TOKEN FOUND in gate-header response (${results.token.length} chars) ***`);
          }
        }
      } catch (e) {
        log(`  gate test error: ${e.message}`);
        results.gateTestError = e.message;
      }
    }

    // === STEP 3: Try auth endpoints on api.penpencil.cc.cd ===
    log('\n=== STEP 3: Try auth endpoints on api.penpencil.cc.cd ===');
    const apiAuthTests = [
      { path: '/bypass', method: 'POST', body: {} },
      { path: '/token', method: 'POST', body: {} },
      { path: '/refresh', method: 'POST', body: {} },
      { path: '/bypass', method: 'GET' },
    ];

    for (const at of apiAuthTests) {
      try {
        const resp = await page.evaluate(async (apiBase, at) => {
          try {
            const opts = { method: at.method, headers: { 'Content-Type': 'application/json' } };
            if (at.body) opts.body = JSON.stringify(at.body);
            const r = await fetch(apiBase + at.path, opts);
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 2000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, API_ORIGIN, at);
        log(`  ${at.method} ${at.path} → ${resp.status || resp.error}`);
        if (resp.text && !resp.text.startsWith('<!doctype')) {
          log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 200)}`);
        }
        const label = `apiAuth_${at.method}_${at.path}`;
        results[label] = resp;
        if (resp.text) {
          const tokenMatch = resp.text.match(/"token"\s*:\s*"([^"]+)"/);
          if (tokenMatch && !results.token) {
            results.token = tokenMatch[1];
            log(`*** TOKEN FOUND in ${at.method} ${at.path} response (${results.token.length} chars) ***`);
          }
        }
      } catch (e) {
        log(`  ${at.method} ${at.path} error: ${e.message}`);
      }
    }

    // === STEP 4: Check localStorage on practice page ===
    log('\n=== STEP 4: Check storage on practice page ===');
    const storage = await page.evaluate(() => {
      const ls = {};
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        ls[k] = localStorage.getItem(k);
      }
      const ss = {};
      for (let i = 0; i < sessionStorage.length; i++) {
        const k = sessionStorage.key(i);
        ss[k] = sessionStorage.getItem(k);
      }
      return { localStorage: ls, sessionStorage: ss };
    });
    results.practicePageStorage = storage;
    log(`  localStorage: ${Object.keys(storage.localStorage).join(', ') || '(none)'}`);
    log(`  sessionStorage: ${Object.keys(storage.sessionStorage).join(', ') || '(none)'}`);

    if (storage.localStorage['TOKEN'] && !results.token) {
      results.token = storage.localStorage['TOKEN'];
      log(`*** TOKEN FOUND in practice localStorage (${results.token.length} chars) ***`);
    }

    // === STEP 5: Click Guest Access with URL rewrite ===
    log('\n=== STEP 5: Click Guest Access with URL rewrite ===');

    // Enable request interception to rewrite bypass URL from penpencil to pw.eduvibe
    await page.setRequestInterception(true);
    page.on('request', async (req) => {
      const url = req.url();
      if (url.includes('auth.penpencil.cc.cd')) {
        const newUrl = url.replace('auth.penpencil.cc.cd', 'auth.pw.eduvibe.cc.cd');
        log(`Rewriting: ${url.slice(0, 80)} → ${newUrl.slice(0, 80)}`);
        try { await req.continue({ url: newUrl }); return; } catch (e) { log(`Rewrite error: ${e.message}`); }
      }
      try { await req.continue(); } catch {}
    });

    // Find and click Guest Access button
    const guestClicks = await page.evaluate(() => {
      const els = document.querySelectorAll('button, a, [role="button"]');
      const found = [];
      for (const el of els) {
        const text = (el.textContent || '').trim().toLowerCase();
        if (text.includes('guest') && !text.includes('google')) {
          found.push({ tag: el.tagName, text: (el.textContent || '').trim(), class: el.className || '' });
        }
      }
      return found;
    });
    log(`Found ${guestClicks.length} guest buttons`);

    if (guestClicks.length > 0) {
      log('Clicking "Guest Access (Bypass)" button...');
      const clicked = await page.evaluate(() => {
        let btn = document.querySelector('.uBTNeD');
        if (!btn) {
          const els = document.querySelectorAll('button, a, [role="button"]');
          for (const el of els) {
            const text = (el.textContent || '').trim().toLowerCase();
            if (text.includes('guest') && text.includes('bypass')) { btn = el; break; }
            if (text === 'guest access') { btn = el; break; }
          }
        }
        if (btn) { btn.click(); return (btn.textContent || '').trim(); }
        return null;
      });
      log(`  Clicked: "${clicked}"`);
      await new Promise(r => setTimeout(r, 8000));

      // Check localStorage
      const lsAfter = await page.evaluate(() => {
        const result = {};
        for (let i = 0; i < localStorage.length; i++) {
          const key = localStorage.key(i);
          result[key] = localStorage.getItem(key);
        }
        return result;
      });
      results.localStorageAfterClick = lsAfter;
      log(`localStorage after click: ${Object.keys(lsAfter).join(', ') || '(none)'}`);
      if (lsAfter['TOKEN']) {
        results.token = lsAfter['TOKEN'];
        log(`*** TOKEN FOUND after guest click (${results.token.length} chars) ***`);
      }

      // Check page after click
      const afterClick = await page.evaluate(() => ({
        title: document.title,
        url: window.location.href,
        text: document.body?.innerText?.slice(0, 500) || '',
      }));
      results.afterClickPage = afterClick;
      log(`After click: title="${afterClick.title}"`);
      log(`After click text: ${afterClick.text.slice(0, 200)}`);

      // Also check localStorage for any token-like keys
      for (const [k, v] of Object.entries(lsAfter)) {
        if (k.toUpperCase().includes('TOKEN') || k.toUpperCase().includes('AUTH') || k.toUpperCase().includes('SESSION')) {
          log(`  Token-like key: ${k} = ${String(v).slice(0, 100)}`);
          if (!results.token) results.token = v;
        }
      }
    }

    results.networkTokens = networkTokens;

  } catch (e) {
    results.errors.push(e.message);
    log(`Error: ${e.message}`);
  } finally {
    if (browser) await browser.close();
  }

  writeResults(results);
}

function writeResults(results) {
  writeFileSync('eduvibe-recon/probe-browser-guest.json', JSON.stringify(results, null, 2));
  if (results.token) {
    writeFileSync('eduvibe-recon/guest-token.txt', results.token);
    console.log(`\n*** GUEST TOKEN SAVED to eduvibe-recon/guest-token.txt ***`);
  }
  console.log(`\nResults → eduvibe-recon/probe-browser-guest.json`);
}

main().catch(e => {
  console.error('Unhandled:', e);
  try { mkdirSync('eduvibe-recon', { recursive: true }); writeFileSync('eduvibe-recon/probe-browser-guest.json', JSON.stringify({ error: e.message, at: new Date().toISOString() }, null, 2)); } catch {}
  process.exit(1);
});
