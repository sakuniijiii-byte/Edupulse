#!/usr/bin/env node
// Browser probe: use headless Chromium to solve Cloudflare on auth.pw.eduvibe.cc.cd,
// then make a same-origin POST to /bypass to obtain a guest-mode session token.
// Also intercepts the practice page's bypass request and rewrites it to the
// Cloudflare-solvable auth origin to bypass CORS + IP block.
// Runs in GitHub Actions where Chromium is available.

import { writeFileSync, mkdirSync } from 'node:fs';

const AUTH_ORIGIN = 'https://auth.pw.eduvibe.cc.cd';
const SITE = 'https://pw.eduvibe.cc.cd';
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
    // Retry without executablePath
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

    // Remove webdriver flags that Cloudflare uses for bot detection
    await page.evaluateOnNewDocument(() => {
      Object.defineProperty(navigator, 'webdriver', { get: () => false });
      Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3] });
      Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
      window.chrome = { runtime: {} };
    });

    // Capture network responses for token leaks
    const networkTokens = [];
    page.on('response', async (res) => {
      try {
        const ct = res.headers()['content-type'] || '';
        const url = res.url();
        if (ct.includes('application/json') && !url.includes('cdn-cgi')) {
          const body = await res.text();
          if (body && body.length < 50000) {
            const hasToken = body.includes('token') || body.includes('TOKEN') || body.includes('accessToken') || body.includes('jwt') || body.includes('sessionId') || body.includes('userToken') || body.includes('data.token');
            if (hasToken || url.includes('bypass') || url.includes('auth') || url.includes('token') || url.includes('session')) {
              networkTokens.push({ url: url.slice(0, 150), status: res.status(), hasToken, body: body.slice(0, 1000) });
              log(`Network response [${res.status()}]: ${url} hasToken=${hasToken}`);
              if (hasToken) log(`  body: ${body.slice(0, 300)}`);
            }
          }
        }
      } catch {}
    });

    // === STEP 1: Navigate to auth.pw.eduvibe.cc.cd and solve Cloudflare ===
    log(`\n=== STEP 1: Navigating to ${AUTH_ORIGIN} to solve Cloudflare ===`);
    log(`Navigating to ${AUTH_ORIGIN}...`);
    await page.goto(AUTH_ORIGIN, { waitUntil: 'domcontentloaded', timeout: 60000 });

    let cfResolved = false;
    for (let i = 0; i < 15; i++) {
      await new Promise(r => setTimeout(r, 5000));
      const title = await page.title();
      log(`  CF poll ${i+1}: title="${title}"`);
      if (title && title !== 'Just a moment...' && !title.includes('moment') && !title.includes('Attention Required')) {
        log('Cloudflare challenge resolved on auth origin!');
        cfResolved = true;
        break;
      }
    }
    if (!cfResolved) {
      log('Cloudflare did not resolve on auth origin. Checking page content...');
      const text = await page.evaluate(() => document.body?.innerText?.slice(0, 500) || '');
      log(`  Page text: ${text}`);
    }

    // === STEP 2: Try all auth endpoints on auth.pw.eduvibe.cc.cd ===
    log('\n=== STEP 2: Trying all auth endpoints ===');
    const bypassResults = [];

    const endpoints = [
      { path: '/bypass', method: 'POST', body: {} },
      { path: '/bypass', method: 'POST', body: null },
      { path: '/token', method: 'POST', body: {} },
      { path: '/token', method: 'GET' },
      { path: '/refresh', method: 'POST', body: {} },
      { path: '/refresh', method: 'GET' },
      { path: '/count', method: 'GET' },
      { path: '/count', method: 'POST', body: {} },
    ];

    for (const ep of endpoints) {
      try {
        const label = `${ep.method} ${ep.path}`;
        const resp = await page.evaluate(async (origin, ep) => {
          try {
            const opts = { method: ep.method, headers: { 'Content-Type': 'application/json' } };
            if (ep.body !== undefined && ep.body !== null) opts.body = JSON.stringify(ep.body);
            const r = await fetch(origin + ep.path, opts);
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 2000) };
          } catch (e) {
            return { error: e.message };
          }
        }, AUTH_ORIGIN, ep);
        bypassResults.push({ endpoint: label, result: resp });
        log(`  ${label} → ${resp.status || resp.error}`);
        if (resp.text && !resp.text.startsWith('<!doctype') && !resp.text.startsWith('<html')) {
          log(`    body: ${resp.text.slice(0, 300)}`);
          // Check for token in response
          const tokenMatch = resp.text.match(/"token"\s*:\s*"([^"]+)"/);
          if (tokenMatch && !results.token) {
            results.token = tokenMatch[1];
            log(`*** TOKEN FOUND in ${label} response (${results.token.length} chars) ***`);
          }
        }
      } catch (e) {
        log(`  ${ep.method} ${ep.path} error: ${e.message}`);
      }
    }

    results.bypassResults = bypassResults;

    // === STEP 2b: Check if api.penpencil.cc.cd is accessible from browser ===
    log('\n=== STEP 2b: Testing api.penpencil.cc.cd accessibility ===');
    try {
      const apiTest = await page.evaluate(async () => {
        try {
          const r = await fetch('https://api.penpencil.cc.cd/', { method: 'GET' });
          const text = await r.text();
          return { status: r.status, text: text.slice(0, 500), ct: r.headers.get('content-type') };
        } catch (e) {
          return { error: e.message };
        }
      });
      log(`  api.penpencil.cc.cd GET → ${apiTest.status || apiTest.error}`);
      if (apiTest.text) log(`    ct: ${apiTest.ct}, body: ${apiTest.text.slice(0, 100)}`);
      results.apiPenpencilTest = apiTest;
    } catch (e) {
      log(`  api test error: ${e.message}`);
    }

    // === STEP 2c: Test practice API endpoints without token ===
    log('\n=== STEP 2c: Testing practice API without token ===');
    const BATCH = '678b4cf5a3a368218a2b16e7';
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
            return { status: r.status, text: text.slice(0, 2000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, 'https://api.penpencil.cc.cd', pt);
        log(`  GET ${pt.path.slice(0, 50)} → ${resp.status || resp.error}`);
        if (resp.text) log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 300)}`);
        results[`practiceTest_${pt.path.split('?')[0].split('/').pop()}`] = resp;

        // Check for token in response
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

    // === STEP 3: Check localStorage/sessionStorage on auth page ===
    log('\n=== STEP 3: Checking storage on auth page ===');
    const authStorage = await page.evaluate(() => {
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
    results.authPageStorage = authStorage;
    log(`  localStorage keys: ${Object.keys(authStorage.localStorage).join(', ') || '(none)'}`);
    log(`  sessionStorage keys: ${Object.keys(authStorage.sessionStorage).join(', ') || '(none)'}`);

    if (authStorage.localStorage['TOKEN'] && !results.token) {
      results.token = authStorage.localStorage['TOKEN'];
      log(`*** TOKEN FOUND in auth localStorage (${results.token.length} chars) ***`);
    }

    // === STEP 4: Try practice page with request interception ===
    if (!results.token) {
      log('\n=== STEP 4: Practice page with URL rewrite interception ===');

      // Enable request interception to rewrite bypass URL from penpencil to pw.eduvibe
      await page.setRequestInterception(true);
      page.on('request', async (req) => {
        const url = req.url();

        // Rewrite auth.penpencil.cc.cd → auth.pw.eduvibe.cc.cd for bypass calls
        if (url.includes('auth.penpencil.cc.cd')) {
          const newUrl = url.replace('auth.penpencil.cc.cd', 'auth.pw.eduvibe.cc.cd');
          log(`Rewriting request URL: ${url.slice(0, 80)} → ${newUrl.slice(0, 80)}`);
          try {
            await req.continue({ url: newUrl });
            return;
          } catch (e) {
            log(`URL rewrite error: ${e.message}`);
          }
        }
        try { await req.continue(); } catch {}
      });

      // Navigate to practice page
      log(`Navigating to ${TARGET_URL}...`);
      await page.goto(TARGET_URL, { waitUntil: 'domcontentloaded', timeout: 60000 });

      // Poll for Cloudflare
      for (let i = 0; i < 12; i++) {
        await new Promise(r => setTimeout(r, 5000));
        const title = await page.title();
        log(`  CF poll ${i+1}: title="${title}"`);
        if (title && title !== 'Just a moment...' && !title.includes('moment')) {
          log('Cloudflare challenge resolved!');
          break;
        }
      }

      // Wait for app to initialize
      log('Waiting for app to initialize (10s)...');
      await new Promise(r => setTimeout(r, 10000));

      // Find and click Guest Access (Bypass) button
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
        log(`localStorage after click keys: ${Object.keys(lsAfter).join(', ') || '(none)'}`);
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
      }

      results.networkTokens = networkTokens;
    } else {
      results.networkTokens = networkTokens;
    }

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
