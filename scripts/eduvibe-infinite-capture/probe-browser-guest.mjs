#!/usr/bin/env node
// Browser probe: use headless Chromium to solve Cloudflare, enter guest mode,
// and extract a session token from localStorage / network traffic.
// Runs in GitHub Actions where Chromium is available.

import { writeFileSync, mkdirSync } from 'node:fs';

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
    // Find Chrome executable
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
        // Use `which` to find chrome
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
    log(`Browser launch failed: ${e.message}`);
    // Try with channel only
    try {
      log('Retrying with channel=stable...');
      browser = await puppeteer.default.launch({
        headless: 'new',
        channel: 'stable',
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

    // Capture all network requests for token leaks
    const networkTokens = [];
    const failedRequests = [];
    const consoleErrors = [];

    // Enable request interception to bypass CORS on the bypass endpoint.
    // The app at pw.eduvibe.cc.cd makes a cross-origin fetch to auth.penpencil.cc.cd/bypass.
    // If the auth server doesn't return CORS headers (e.g. Cloudflare challenge HTML),
    // the browser blocks the response. We inject CORS headers into the preflight response.
    await page.setRequestInterception(true);
    page.on('request', async (req) => {
      const url = req.url();

      // Capture Authorization headers on all requests
      const auth = req.headers()['authorization'];
      if (auth) networkTokens.push({ url: url.slice(0, 120), auth: auth.slice(0, 50) });

      // Intercept CORS preflight for the auth domain and respond with proper CORS headers
      if (url.includes('auth.penpencil.cc.cd') && req.method() === 'OPTIONS') {
        log(`Intercepting CORS preflight: ${url}`);
        try {
          req.respond({
            status: 204,
            headers: {
              'Access-Control-Allow-Origin': 'https://pw.eduvibe.cc.cd',
              'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
              'Access-Control-Allow-Headers': 'Content-Type, Authorization',
              'Access-Control-Max-Age': '86400',
            },
          });
          return;
        } catch (e) {
          log(`Preflight intercept error: ${e.message}`);
        }
      }
      req.continue();
    });
    page.on('requestfailed', (req) => {
      const url = req.url();
      if (url.includes('auth') || url.includes('bypass') || url.includes('token') || url.includes('api')) {
        failedRequests.push({ url: url.slice(0, 150), failure: req.failure()?.errorText || 'unknown' });
        log(`Request FAILED: ${url} (${req.failure()?.errorText})`);
      }
    });
    page.on('console', (msg) => {
      if (msg.type() === 'error') {
        const text = msg.text();
        consoleErrors.push(text);
        log(`Console error: ${text.slice(0, 200)}`);
      }
    });
    page.on('response', async (res) => {
      try {
        const ct = res.headers()['content-type'] || '';
        if (ct.includes('application/json') && !res.url().includes('cdn-cgi')) {
          const url = res.url();
          const body = await res.text();
          if (body && body.length < 50000) {
            const hasToken = body.includes('token') || body.includes('TOKEN') || body.includes('accessToken') || body.includes('jwt') || body.includes('sessionId') || body.includes('userToken');
            if (hasToken || url.includes('auth') || url.includes('bypass') || url.includes('token') || url.includes('session')) {
              networkTokens.push({ url: url.slice(0, 120), status: res.status(), hasToken, body: body.slice(0, 500) });
              if (hasToken) log(`Network response with token: ${url}`);
            }
          }
        }
      } catch {}
    });

    // FIRST: Navigate to auth.penpencil.cc.cd to solve Cloudflare on the auth origin.
    // The Guest Access button makes a cross-origin fetch to auth.penpencil.cc.cd/bypass
    // from pw.eduvibe.cc.cd. If Cloudflare isn't solved on the auth domain, the response
    // lacks CORS headers and the browser blocks it.
    log('Pre-solving Cloudflare on auth.penpencil.cc.cd...');
    try {
      await page.goto('https://auth.penpencil.cc.cd', { waitUntil: 'domcontentloaded', timeout: 60000 });
      // Poll for Cloudflare challenge resolution on the auth origin
      for (let i = 0; i < 12; i++) {
        await new Promise(r => setTimeout(r, 5000));
        const title = await page.title();
        log(`  Auth CF poll ${i+1}: title="${title}"`);
        if (title && title !== 'Just a moment...' && !title.includes('moment')) {
          log('Auth origin Cloudflare resolved!');
          break;
        }
      }
    } catch (e) {
      log(`Auth origin navigation error: ${e.message}`);
    }

    // Now navigate to the practice page (Cloudflare cookies for auth domain are now stored)
    log(`Navigating to ${TARGET_URL}...`);
    await page.goto(TARGET_URL, { waitUntil: 'domcontentloaded', timeout: 60000 });
    log('Page loaded. Waiting for Cloudflare challenge to resolve...');

    // Wait for Cloudflare challenge to complete - poll for the real page
    let challengeResolved = false;
    for (let i = 0; i < 12; i++) {
      await new Promise(r => setTimeout(r, 5000));
      const title = await page.title();
      log(`  Poll ${i+1}: title="${title}"`);
      if (title && title !== 'Just a moment...' && !title.includes('moment')) {
        log('Cloudflare challenge resolved!');
        challengeResolved = true;
        break;
      }
    }

    if (!challengeResolved) {
      log('Cloudflare challenge did not resolve after 60s. Taking screenshot of challenge page.');
      try {
        await page.screenshot({ path: 'eduvibe-recon/cf-challenge.png', fullPage: true });
      } catch (e) {}
      // Try one more reload with longer wait
      log('Reloading page and waiting longer...');
      await page.goto(TARGET_URL, { waitUntil: 'networkidle2', timeout: 90000 });
      await new Promise(r => setTimeout(r, 30000));
      const title2 = await page.title();
      log(`  After reload: title="${title2}"`);
    }

    // Wait for the app to fully initialize
    log('Waiting for app to initialize (10s)...');
    await new Promise(r => setTimeout(r, 10000));

    // Take a screenshot to see what's on the page
    try {
      await page.screenshot({ path: 'eduvibe-recon/page-screenshot.png', fullPage: true });
      log('Screenshot saved to eduvibe-recon/page-screenshot.png');
    } catch (e) {
      log(`Screenshot failed: ${e.message}`);
    }

    // Get the page title and visible text
    const pageInfo = await page.evaluate(() => {
      return {
        title: document.title,
        url: window.location.href,
        text: document.body?.innerText?.slice(0, 2000) || '',
        html: document.body?.innerHTML?.slice(0, 3000) || '',
        iframes: document.querySelectorAll('iframe').length,
        links: Array.from(document.querySelectorAll('a, button')).slice(0, 30).map(el => ({
          tag: el.tagName,
          text: (el.textContent || '').trim().slice(0, 60),
          href: el.href || '',
        })),
      };
    });
    results.pageInfo = pageInfo;
    log(`Page title: ${pageInfo.title}`);
    log(`Page URL: ${pageInfo.url}`);
    log(`Visible text (first 200 chars): ${pageInfo.text.slice(0, 200)}`);
    log(`Iframes: ${pageInfo.iframes}`);
    log(`Interactive elements: ${pageInfo.links.length}`);
    for (const l of pageInfo.links.slice(0, 15)) {
      log(`  ${l.tag}: "${l.text}" href=${l.href.slice(0, 60)}`);
    }

    // Check localStorage for TOKEN
    log('Checking localStorage for TOKEN...');
    const localStorageData = await page.evaluate(() => {
      const result = {};
      for (let i = 0; i < localStorage.length; i++) {
        const key = localStorage.key(i);
        result[key] = localStorage.getItem(key);
      }
      return result;
    });
    results.localStorage = localStorageData;
    log(`localStorage keys: ${Object.keys(localStorageData).join(', ')}`);

    if (localStorageData['TOKEN']) {
      results.token = localStorageData['TOKEN'];
      log(`*** TOKEN FOUND in localStorage (${results.token.length} chars) ***`);
    }

    // Check sessionStorage too
    log('Checking sessionStorage...');
    const sessionStorageData = await page.evaluate(() => {
      const result = {};
      for (let i = 0; i < sessionStorage.length; i++) {
        const key = sessionStorage.key(i);
        result[key] = sessionStorage.getItem(key);
      }
      return result;
    });
    results.sessionStorage = sessionStorageData;
    log(`sessionStorage keys: ${Object.keys(sessionStorageData).join(', ')}`);

    // Try to find and click a "Guest" / "Continue as Guest" / "Skip" button
    log('Searching for guest/skip/continue buttons...');
    const guestClicks = await page.evaluate(() => {
      const candidates = [];
      document.querySelectorAll('button, a, [role="button"], [role="link"], div[role], span').forEach(el => {
        const text = (el.textContent || '').trim().toLowerCase();
        if (text.length > 0 && text.length < 60) {
          if (/guest|skip|continue|enter|visit|guest mode|anonymous|without login|try|start/.test(text)) {
            candidates.push({ tag: el.tagName, text: text.slice(0, 50), class: el.className?.toString?.().slice(0, 50) });
          }
        }
      });
      return candidates.slice(0, 20);
    });
    results.guestButtons = guestClicks;
    log(`Found ${guestClicks.length} potential guest buttons:`);
    for (const c of guestClicks) log(`  ${c.tag}: "${c.text}" (class: ${c.class})`);

    // Try clicking the "Guest Access (Bypass)" button specifically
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

      // Re-check localStorage after click
      const lsAfter = await page.evaluate(() => {
        const result = {};
        for (let i = 0; i < localStorage.length; i++) {
          const key = localStorage.key(i);
          result[key] = localStorage.getItem(key);
        }
        return result;
      });
      results.localStorageAfterClick = lsAfter;
      log(`localStorage after click keys: ${Object.keys(lsAfter).join(', ')}`);
      if (lsAfter['TOKEN']) {
        results.token = lsAfter['TOKEN'];
        log(`*** TOKEN FOUND after guest click (${results.token.length} chars) ***`);
      }

      // Check if the page changed
      const afterClick = await page.evaluate(() => ({
        title: document.title,
        url: window.location.href,
        text: document.body?.innerText?.slice(0, 500) || '',
      }));
      results.afterClickPage = afterClick;
      log(`After click: title="${afterClick.title}", url="${afterClick.url}"`);
      log(`After click text: ${afterClick.text.slice(0, 200)}`);
    }

    // Try navigating to the auth page directly to trigger guest bypass
    if (!results.token) {
      log('No token yet. Trying auth.pw.eduvibe.cc.cd/bypass via browser...');
      const authPage = await browser.newPage();
      authPage.on('response', async (res) => {
        try {
          const url = res.url();
          if (url.includes('bypass') || url.includes('token') || url.includes('auth')) {
            const ct = res.headers()['content-type'] || '';
            if (ct.includes('json')) {
              const body = await res.text();
              if (body) {
                networkTokens.push({ url: url.slice(0, 120), status: res.status(), body: body.slice(0, 500) });
              }
            }
          }
        } catch {}
      });
      await authPage.goto('https://auth.pw.eduvibe.cc.cd/bypass', { waitUntil: 'networkidle2', timeout: 30000 });
      await new Promise(r => setTimeout(r, 3000));
      log('Auth page loaded. Checking for token...');

      const authLs = await authPage.evaluate(() => {
        const result = {};
        for (let i = 0; i < localStorage.length; i++) {
          const key = localStorage.key(i);
          result[key] = localStorage.getItem(key);
        }
        return result;
      });
      results.authPageLocalStorage = authLs;
      if (authLs['TOKEN'] && !results.token) {
        results.token = authLs['TOKEN'];
        log(`*** TOKEN FOUND on auth page (${results.token.length} chars) ***`);
      }
    }

    results.networkTokens = networkTokens;
    results.failedRequests = failedRequests;
    results.consoleErrors = consoleErrors.slice(0, 20);
    log(`\nNetwork token captures: ${networkTokens.length}`);
    for (const n of networkTokens.slice(0, 10)) log(`  ${n.url} → ${n.auth || n.body || ''}`);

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
