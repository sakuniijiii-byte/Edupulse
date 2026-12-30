import fs from 'node:fs';
import vm from 'node:vm';
const GUARD = 'probe-books-out/eduvibe/bundles/books.eduvibe.cc.cd__assets__app-guard-BSVdHPF9.js';
const src = fs.readFileSync(GUARD, 'utf8');
const calls = [];
const store = {};
const realFetch = globalThis.fetch;
async function loggingFetch(url, opts = {}) {
  const entry = { url: String(url), method: opts.method || 'GET', headers: opts.headers || null, bodyPreview: opts.body ? String(opts.body).slice(0, 200) : null };
  calls.push(entry);
  console.log('FETCH>>', JSON.stringify(entry).slice(0, 900));
  try {
    const r = await realFetch(url, opts);
    const t = await r.clone().text().catch(() => '');
    console.log('FETCH<<', r.status, t.slice(0, 400).replace(/\s+/g, ' '));
    return r;
  } catch (e) {
    console.log('FETCH<< ERROR', e.message);
    throw e;
  }
}
const anyFn = new Proxy(function () {}, {
  get: (t, p) => (p === Symbol.toPrimitive ? () => '' : anyFn),
  apply: () => anyFn,
  construct: () => anyFn,
});
const elStub = () => new Proxy({}, {
  get: (t, p) => {
    if (p === 'style') return {};
    if (p === 'classList') return { add() {}, remove() {}, toggle() {}, contains: () => false };
    if (p === 'dataset') return {};
    if (Array.isArray(p)) return [];
    return anyFn;
  },
  set: () => true,
});
const documentStub = {
  getElementById: () => null, querySelector: () => null, querySelectorAll: () => [],
  createElement: () => elStub(), createElementNS: () => elStub(),
  addEventListener: () => {}, removeEventListener: () => {},
  documentElement: elStub(), body: elStub(), head: elStub(),
  cookie: '', hidden: false, readyState: 'complete', title: '',
};
const ctx = {
  console, setTimeout, clearTimeout, setInterval, clearInterval, queueMicrotask,
  URL, URLSearchParams, TextEncoder, TextDecoder, AbortController, Blob, FormData, Headers, Request, Response,
  fetch: loggingFetch,
  document: documentStub,
  navigator: { userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36', platform: 'Linux x86_64', language: 'en-IN', languages: ['en-IN', 'en'] },
  location: new URL('https://books.eduvibe.cc.cd/'),
  localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } },
  sessionStorage: { getItem: () => null, setItem: () => {}, removeItem: () => {} },
  history: { pushState() {}, replaceState() {} },
  addEventListener: () => {}, removeEventListener: () => {},
  requestAnimationFrame: cb => setTimeout(() => cb(0), 0),
  cancelAnimationFrame: () => {},
  getComputedStyle: () => ({ getPropertyValue: () => '' }),
  matchMedia: q => ({ matches: false, media: q, addEventListener() {}, removeEventListener() {} }),
  XMLHttpRequest: undefined,
  btoa: s => Buffer.from(s, 'binary').toString('base64'),
  atob: s => Buffer.from(s, 'base64').toString('binary'),
};
ctx.window = ctx; ctx.globalThis = ctx; ctx.self = ctx;
ctx.postMessage = () => {};
vm.createContext(ctx);
try {
  vm.runInContext(src, ctx, { timeout: 25000 });
  console.log('GUARD EXECUTED OK');
} catch (e) {
  console.log('GUARD EXEC ERROR:', e.message.slice(0, 400));
}
await new Promise(r => setTimeout(r, 8000));
console.log('CAPTURED FETCH CALLS:', calls.length);
for (const c of calls) console.log('CALL', JSON.stringify(c).slice(0, 900));
console.log('LOCALSTORAGE KEYS:', Object.keys(store).join(', '));
for (const [k, v] of Object.entries(store)) console.log('LS', k, '=', String(v).slice(0, 300));
process.exit(0);
