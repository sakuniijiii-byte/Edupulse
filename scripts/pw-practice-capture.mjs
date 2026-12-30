// Load the PW EduVibe infinite-practice page in headless Chromium and capture
// whatever the site legitimately serves to an anonymous browser session.
//
// Guardrails (deliberate):
//   - No request signing, no forged headers, no proxies, no Cloudflare
//     challenge solving. The only interaction is clicking the site's own
//     public "instant access" button if it exists.
//   - If the mobile-number sign-in gate or a bot challenge is still shown,
//     the script reports it and exits non-zero instead of trying to get past.
//
// Outputs (pw-capture-out/):
//   capture.json  - interesting JSON/text responses seen by the page
//   page-text.txt - rendered visible text
//   page.html     - rendered DOM
//   screenshot.png
//
// playwright-core is resolved from NODE_PATH-style locations (the workflow
// installs it into .cache/pdf-browser/node_modules).
import { createRequire } from 'node:module';
import { writeFileSync, mkdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(here, '..');
const require = createRequire(import.meta.url);

async function loadPlaywright() {
  const candidates = [
    'playwright-core',
    resolve(repo, '.cache/pdf-browser/node_modules/playwright-core'),
    resolve(repo, '.cache/pw-browser/node_modules/playwright-core'),
  ];
  for (const c of candidates) {
    try {
      const resolved = require.resolve(c);
      const mod = await import(pathToFileURL(resolved).href);
      return mod.chromium ? mod : mod.default;
    } catch { /* try next */ }
  }
  throw new Error('playwright-core not found; install it (e.g. npm install --prefix .cache/pdf-browser --no-save playwright-core@1.66.0)');
}

const URL_TO_LOAD = 'https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7';
const OUT = resolve(process.env.PW_CAPTURE_OUT || resolve(repo, 'pw-capture-out'));
mkdirSync(OUT, { recursive: true });

const MAX_BODY = 4_000_000;
const interesting = u => /eduvibe|practice|batch|question|puzzle|api/i.test(String(u));
const skip = u => /analytics\.google\.com|\/cdn-cgi\/|googletagmanager|facebook\.net|doubleclick/i.test(String(u));

const { chromium } = await loadPlaywright();

const browser = await chromium.launch({ headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage'] });
const context = await browser.newContext({
  locale: 'en-IN',
  timezoneId: 'Asia/Kolkata',
  viewport: { width: 1280, height: 900 },
  userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
});
const page = await context.newPage();

const calls = [];
const failedLoads = [];
page.on('response', async resp => {
  try {
    const url = resp.url();
    if (!interesting(url) || skip(url)) return;
    const ct = (resp.headers()['content-type'] || '').toLowerCase();
    const entry = { via: 'page-response', url, status: resp.status(), contentType: ct };
    if (ct.includes('json') || ct.includes('text') || ct === '') {
      const t = await resp.text();
      entry.body = t.length > MAX_BODY ? t.slice(0, MAX_BODY) : t;
      if (t.length > MAX_BODY) entry.truncatedCharsBelow = t.length - MAX_BODY;
    } else {
      entry.body = null;
      entry.note = 'non-text response (not recorded)';
    }
    calls.push(entry);
  } catch { /* ignore */ }
});
page.on('requestfailed', req => {
  failedLoads.push({ url: req.url(), error: req.failure() && req.failure().errorText, at: new Date().toISOString() });
});

const log = (...a) => console.log('[pw-capture]', ...a);
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function snapshot(tag) {
  const text = await page.evaluate(() => document.body ? document.body.innerText : '').catch(() => '');
  const html = await page.content().catch(() => '');
  await page.screenshot({ path: resolve(OUT, `${tag}.png`), fullPage: false }).catch(() => {});
  writeFileSync(resolve(OUT, `${tag}-text.txt`), text);
  writeFileSync(resolve(OUT, `${tag}.html`), html);
  return text;
}

log('goto', URL_TO_LOAD);
await page.goto(URL_TO_LOAD, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => log('goto error:', e.message));
await sleep(6000);
let text = await snapshot('01-loaded');
log('title:', await page.title().catch(() => '?'));
log('text length:', text.length, '| first 400 chars:', JSON.stringify(text.slice(0, 400)));

const isBotWall = /just a moment|cf-challenge|checking your browser|attention required|access denied/i.test(text) || /just a moment/i.test(await page.title().catch(() => ''));
if (isBotWall) {
  log('BOT CHALLENGE detected — stopping without attempting to bypass.');
  writeFileSync(resolve(OUT, 'RESULT.txt'), 'BOT_CHALLENGE\n');
  await browser.close();
  process.exit(3);
}

const isLoginGate = /please enter your mobile number|sign in to access all batches|welcome to pw/i.test(text);
log('login gate visible:', isLoginGate);

if (isLoginGate) {
  // The site's own public guest flow: click "instant access" if it is a real
  // button/link on the page. Nothing else is attempted.
  const guest = page.getByText(/instant access/i).first();
  let clicked = false;
  try {
    if (await guest.count()) {
      log('clicking site-provided "instant access"');
      await Promise.race([guest.click({ timeout: 8000 }), sleep(8000)]);
      clicked = true;
      await sleep(8000);
    }
  } catch (e) { log('instant-access click failed:', e.message); }
  log('after instant access, url =', page.url());
  text = await snapshot('02-after-instant-access');
  log('text length:', text.length, '| first 400 chars:', JSON.stringify(text.slice(0, 400)));
  if (/please enter your mobile number|sign in to access all batches/i.test(text)) {
    log('STILL gated after "instant access" (mobile-number sign-in required). Stopping — no further attempts.');
    writeFileSync(resolve(OUT, 'RESULT.txt'), `GATED\nurl=${page.url()}\nclicked=${clicked}\n`);
    writeFileSync(resolve(OUT, 'capture.json'), JSON.stringify({ startedAt: new Date().toISOString(), url: URL_TO_LOAD, finalUrl: page.url(), guestClicked: clicked, calls, failedLoads }, null, 1));
    await browser.close();
    process.exit(2);
  }
}

// Let practice content load; scroll to trigger lazy sections.
for (let i = 0; i < 6; i++) {
  await page.mouse.wheel(0, 900).catch(() => {});
  await sleep(1500);
}
text = await snapshot('03-practice-loaded');
log('final text length:', text.length, '| first 600 chars:', JSON.stringify(text.slice(0, 600)));
log('captured calls:', calls.length, '| failed loads:', failedLoads.length);

writeFileSync(resolve(OUT, 'capture.json'), JSON.stringify({ startedAt: new Date().toISOString(), url: URL_TO_LOAD, finalUrl: page.url(), calls, failedLoads }, null, 1));
writeFileSync(resolve(OUT, 'RESULT.txt'), `OK\nurl=${page.url()}\ncalls=${calls.length}\nfailedLoads=${failedLoads.length}\n`);
await browser.close();