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
      args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage'],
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

    // Capture all network requests for token leaks
    const networkTokens = [];
    page.on('request', (req) => {
      const auth = req.headers()['authorization'];
      if (auth) networkTokens.push({ url: req.url().slice(0, 120), auth: auth.slice(0, 50) });
    });
    page.on('response', async (res) => {
      try {
        const ct = res.headers()['content-type'] || '';
        if (ct.includes('application/json')) {
          const url = res.url();
          if (url.includes('auth') || url.includes('bypass') || url.includes('token') || url.includes('session')) {
            const body = await res.text();
            if (body && body.length < 5000) {
              networkTokens.push({ url: url.slice(0, 120), status: res.status(), body: body.slice(0, 300) });
            }
          }
        }
      } catch {}
    });

    log(`Navigating to ${TARGET_URL}...`);
    await page.goto(TARGET_URL, { waitUntil: 'networkidle2', timeout: 60000 });
    log('Page loaded (Cloudflare challenge auto-solved by browser).');

    // Wait a bit for the app to initialize
    await new Promise(r => setTimeout(r, 5000));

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

    // Try clicking the first guest-like button
    if (guestClicks.length > 0) {
      log('Clicking first guest-like button...');
      await page.evaluate(() => {
        const els = document.querySelectorAll('button, a, [role="button"], [role="link"], div[role], span');
        for (const el of els) {
          const text = (el.textContent || '').trim().toLowerCase();
          if (/guest|skip|continue|enter|visit|try|start/.test(text) && text.length < 60) {
            el.click();
            return text;
          }
        }
      });
      await new Promise(r => setTimeout(r, 5000));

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
      if (lsAfter['TOKEN'] && !results.token) {
        results.token = lsAfter['TOKEN'];
        log(`*** TOKEN FOUND after guest click (${results.token.length} chars) ***`);
      }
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
