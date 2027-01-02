#!/usr/bin/env node
// Probe http://pwlive.pages.dev — a Cloudflare Pages deployment that may
// expose the EduVibe app with a different auth path not IP-blocked like
// auth.penpencil.cc.cd. Investigates page content, guest mode, tokens,
// and the API endpoints the app calls.
// Runs in GitHub Actions where Chromium is available.

import { writeFileSync, mkdirSync } from 'node:fs';
import { gateHeaders } from './header-solver.mjs';

const TARGET = 'http://pwlive.pages.dev';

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

    // Capture ALL network requests/responses
    const networkLog = [];
    page.on('request', (req) => {
      const url = req.url();
      if (url.includes('cdn-cgi')) return;
      networkLog.push({ type: 'request', method: req.method(), url: url.slice(0, 200) });
    });
    page.on('response', async (res) => {
      try {
        const ct = res.headers()['content-type'] || '';
        const url = res.url();
        if (url.includes('cdn-cgi')) return;
        if (ct.includes('application/json')) {
          const body = await res.text();
          if (body && body.length < 50000) {
            const hasToken = body.includes('token') || body.includes('TOKEN') || body.includes('accessToken') || body.includes('jwt') || body.includes('sessionId');
            networkLog.push({ type: 'response', status: res.status(), url: url.slice(0, 200), ct, hasToken, body: body.slice(0, 1000) });
            log(`Response [${res.status()}]: ${url} hasToken=${hasToken}`);
            if (hasToken) log(`  body: ${body.slice(0, 300)}`);
          }
        } else {
          networkLog.push({ type: 'response', status: res.status(), url: url.slice(0, 200), ct });
        }
      } catch {}
    });

    // === STEP 1: Navigate to pwlive.pages.dev ===
    log(`\n=== STEP 1: Navigate to ${TARGET} ===`);
    await page.goto(TARGET, { waitUntil: 'domcontentloaded', timeout: 60000 });

    // Poll for Cloudflare
    let cfResolved = false;
    for (let i = 0; i < 12; i++) {
      await new Promise(r => setTimeout(r, 5000));
      const title = await page.title();
      log(`  CF poll ${i+1}: title="${title}"`);
      if (title && title !== 'Just a moment...' && !title.includes('moment') && !title.includes('Attention Required')) {
        log('Cloudflare challenge resolved!');
        cfResolved = true;
        break;
      }
    }
    if (!cfResolved) {
      log('Cloudflare did not resolve. Checking page content...');
      const text = await page.evaluate(() => document.body?.innerText?.slice(0, 1000) || '');
      log(`  Page text: ${text}`);
    }

    // Wait for app init
    log('Waiting for app to initialize (10s)...');
    await new Promise(r => setTimeout(r, 10000));

    // === STEP 2: Get page info ===
    log('\n=== STEP 2: Page info ===');
    const pageInfo = await page.evaluate(() => {
      return {
        title: document.title,
        url: window.location.href,
        text: document.body?.innerText?.slice(0, 2000) || '',
        html: document.body?.innerHTML?.slice(0, 2000) || '',
        links: Array.from(document.querySelectorAll('a, button')).slice(0, 30).map(el => ({
          tag: el.tagName,
          text: (el.textContent || '').trim().slice(0, 80),
          href: el.href || '',
        })),
      };
    });
    results.pageInfo = pageInfo;
    log(`  Title: ${pageInfo.title}`);
    log(`  URL: ${pageInfo.url}`);
    log(`  Text: ${pageInfo.text.slice(0, 500)}`);
    log(`  Links (${pageInfo.links.length}):`);
    for (const l of pageInfo.links) {
      log(`    ${l.tag}: "${l.text}" href=${l.href.slice(0, 80)}`);
    }

    // === STEP 3: Check storage ===
    log('\n=== STEP 3: Check storage ===');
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
    results.storage = storage;
    log(`  localStorage: ${Object.keys(storage.localStorage).join(', ') || '(none)'}`);
    log(`  sessionStorage: ${Object.keys(storage.sessionStorage).join(', ') || '(none)'}`);

    if (storage.localStorage['TOKEN']) {
      results.token = storage.localStorage['TOKEN'];
      log(`*** TOKEN FOUND in localStorage (${results.token.length} chars) ***`);
    }

    // === STEP 4: Find and click guest/bypass buttons ===
    log('\n=== STEP 4: Find guest buttons ===');
    const guestClicks = await page.evaluate(() => {
      const els = document.querySelectorAll('button, a, [role="button"]');
      const found = [];
      for (const el of els) {
        const text = (el.textContent || '').trim().toLowerCase();
        if (/guest|skip|bypass|continue|enter|visit|try|start/.test(text) && text.length < 80) {
          found.push({ tag: el.tagName, text: (el.textContent || '').trim(), class: el.className || '' });
        }
      }
      return found;
    });
    results.guestButtons = guestClicks;
    log(`Found ${guestClicks.length} potential buttons:`);
    for (const c of guestClicks) log(`  ${c.tag}: "${c.text}" (class: ${c.class})`);

    // Click guest/bypass button
    if (guestClicks.length > 0) {
      log('Clicking guest-like button...');
      const clicked = await page.evaluate(() => {
        const els = document.querySelectorAll('button, a, [role="button"]');
        for (const el of els) {
          const text = (el.textContent || '').trim().toLowerCase();
          if (text.includes('guest') && !text.includes('google')) { el.click(); return text; }
          if (text.includes('bypass')) { el.click(); return text; }
        }
        // fallback: first button
        const btn = document.querySelector('button');
        if (btn) { btn.click(); return btn.textContent?.trim(); }
        return null;
      });
      log(`  Clicked: "${clicked}"`);
      await new Promise(r => setTimeout(r, 8000));

      // Re-check storage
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
      if (lsAfter['TOKEN'] && !results.token) {
        results.token = lsAfter['TOKEN'];
        log(`*** TOKEN FOUND after click (${results.token.length} chars) ***`);
      }

      // Check page after click
      const afterClick = await page.evaluate(() => ({
        title: document.title,
        url: window.location.href,
        text: document.body?.innerText?.slice(0, 500) || '',
      }));
      results.afterClickPage = afterClick;
      log(`After click: title="${afterClick.title}", url="${afterClick.url}"`);
      log(`After click text: ${afterClick.text.slice(0, 300)}`);
    }

    // === STEP 5: Check what API the app calls ===
    log('\n=== STEP 5: Network requests summary ===');
    const apiRequests = networkLog.filter(n => n.type === 'response' && n.url && !n.url.includes('pages.dev/') && !n.url.includes('cdn-cgi'));
    log(`Total network events: ${networkLog.length}`);
    log(`API/external responses: ${apiRequests.length}`);
    for (const r of apiRequests.slice(0, 20)) {
      log(`  [${r.status}] ${r.url}`);
    }

    // === STEP 6: Try common auth endpoints on pwlive.pages.dev ===
    log('\n=== STEP 6: Try auth endpoints on pwlive.pages.dev ===');
    const authTests = [
      { path: '/bypass', method: 'POST', body: {} },
      { path: '/token', method: 'POST', body: {} },
      { path: '/bypass', method: 'GET' },
      { path: '/api/bypass', method: 'POST', body: {} },
    ];

    for (const at of authTests) {
      try {
        const resp = await page.evaluate(async (path, method, body) => {
          try {
            const opts = { method, headers: { 'Content-Type': 'application/json' } };
            if (body) opts.body = JSON.stringify(body);
            const r = await fetch(path, opts);
            const text = await r.text();
            return { status: r.status, text: text.slice(0, 2000), ct: r.headers.get('content-type') };
          } catch (e) {
            return { error: e.message };
          }
        }, at.path, at.method, at.body);
        log(`  ${at.method} ${at.path} → ${resp.status || resp.error}`);
        if (resp.text && !resp.text.startsWith('<!doctype') && !resp.text.startsWith('<html')) {
          log(`    ct: ${resp.ct}, body: ${resp.text.slice(0, 200)}`);
        }
        results[`auth_${at.method}_${at.path}`] = resp;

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

    // === STEP 7: Check if the app uses a different API origin ===
    log('\n=== STEP 7: Check app bundle for API URLs ===');
    try {
      // Try to find the app's JS bundle and search for API URLs
      const scripts = await page.evaluate(() => {
        return Array.from(document.querySelectorAll('script[src]')).map(s => s.src);
      });
      log(`Scripts: ${scripts.join(', ') || '(none)'}`);

      for (const src of scripts) {
        if (src.includes('pages.dev')) {
          try {
            const resp = await fetch(src);
            const text = await resp.text();
            const urls = [...text.matchAll(/https?:\/\/[a-zA-Z0-9.-]+[a-zA-Z0-9/_-]*/g)].map(m => m[0]);
            const uniqueUrls = [...new Set(urls)].filter(u => u.includes('auth') || u.includes('api') || u.includes('penpencil') || u.includes('eduvibe'));
            if (uniqueUrls.length > 0) {
              log(`  ${src.slice(0, 80)} → ${uniqueUrls.join(', ')}`);
              results.bundleUrls = uniqueUrls;
            }
          } catch (e) {}
        }
      }
    } catch (e) {
      log(`Bundle check error: ${e.message}`);
    }

    results.networkLog = networkLog.slice(0, 100);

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
    console.log(`\n*** GUEST TOKEN SAVED to eduvibe-recon/guest-token.txt ***`);
  }
  console.log(`\nResults → eduvibe-recon/probe-pwlive.json`);
}

main().catch(e => {
  console.error('Unhandled:', e);
  try { mkdirSync('eduvibe-recon', { recursive: true }); writeFileSync('eduvibe-recon/probe-pwlive.json', JSON.stringify({ error: e.message, at: new Date().toISOString() }, null, 2)); } catch {}
  process.exit(1);
});
