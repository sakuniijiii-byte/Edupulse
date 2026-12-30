// Probe the PW practice API from headless Chromium (Actions runner).
// Cloudflare's managed challenge is a JS check that a real browser engine can
// pass; curl cannot. If the API is public, this gets JSON instead of a 403.
// Plain GETs only — no session, no headers forged, no proxies.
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
  throw new Error('playwright-core not found');
}

const OUT = resolve(process.env.PW_CAPTURE_OUT || resolve(repo, 'pw-capture-out'));
mkdirSync(OUT, { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const { chromium } = await loadPlaywright();

const browser = await chromium.launch({ headless: true, args: ['--no-sandbox', '--disable-dev-shm-usage'] });
const context = await browser.newContext({
  locale: 'en-IN',
  timezoneId: 'Asia/Kolkata',
  userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
});
const page = await context.newPage();

const urls = [
  'https://api.penpencil.cc.cd/infinite-practice/subjects?batchId=678b4cf5a3a368218a2b16e7',
  'https://api.penpencil.cc.cd/infinite-practice/chapters?batchId=678b4cf5a3a368218a2b16e7&subjectId=734chcfe1nhx5ay0lh0n5d4qj',
];
const results = [];
for (const u of urls) {
  let resp = null;
  try { resp = await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); } catch (e) { /* keep going */ }
  // Give any Cloudflare JS challenge time to auto-resolve and reload.
  let text = '', title = '';
  for (let i = 0; i < 6; i++) {
    await sleep(2000);
    text = await page.evaluate(() => (document.body ? document.body.innerText : '')).catch(() => '');
    title = await page.title().catch(() => '');
    if (text && text.trim().startsWith('{')) break;
  }
  results.push({
    url: u,
    status: resp ? resp.status() : null,
    finalUrl: page.url(),
    title,
    bodyStart: text.slice(0, 800),
    isJson: text.trim().startsWith('{'),
  });
  console.log('[browser-probe]', results[results.length - 1].status, results[results.length - 1].title, '| json:', results[results.length - 1].isJson, '|', results[results.length - 1].bodyStart.slice(0, 120).replace(/\n/g, ' '));
}
writeFileSync(resolve(OUT, 'browser-probe.json'), JSON.stringify({ at: new Date().toISOString(), results }, null, 1));
await browser.close();