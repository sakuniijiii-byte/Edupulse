// EduVibe Infinite Practice recorder — paste into the DevTools Console on
// https://pw.eduvibe.cc.cd/infinite-practice?... while logged in.
//
//   1. Open the infinite-practice page (the batch/subject/chapter deep link).
//   2. DevTools (F12) → Console → paste this file → Enter.
//      (Chrome may ask you to type `allow pasting` first.)
//   3. Use the page normally: open the chapter, START a practice set, answer
//      the questions (or skip), then open the SOLUTIONS screen.
//      Repeat "start set" as many times as you like — sets are merged later.
//   4. Back in the Console run:  __evSave()
//      → downloads eduvibe-infinite-capture.json — upload/drop that file into
//        scripts/eduvibe-infinite-capture/ in the EduPulse repo.
//
// Records every JSON/text response the app receives (with request bodies and
// request headers for the practice API) so the importer can rebuild the
// questions, correct answers and solutions. See README.md in this folder.
(() => {
  if (window.__evRec) { console.log('Recorder already ON — keep browsing, then run __evSave()'); return; }
  const rec = {
    kind: 'eduvibe-infinite-capture',
    startedAt: new Date().toISOString(),
    pageUrl: location.href,
    calls: [],
  };
  const MAX_ENTRY = 6e6, MAX_CALLS = 6000;
  const WANT_URL = /penpencil|eduvibe|infinitepractice|\/api\//i;
  const HEADER_KEYS = ['authorization', 'client-id', 'client-type', 'client-version', 'clientv', 'content-type', 'x-requested-with', 'examcategory', 'batchid', 'x-auth', 'token'];

  // small fixed badge so you can see it working
  const badge = document.createElement('div');
  badge.textContent = '⦿ EP capture: 0';
  badge.style.cssText = 'position:fixed;right:10px;bottom:10px;z-index:2147483647;background:#111827;color:#5eead4;font:600 12px/1 system-ui,sans-serif;padding:8px 10px;border-radius:9999px;box-shadow:0 4px 12px rgba(0,0,0,.35);pointer-events:none;opacity:.9';
  (document.body || document.documentElement).appendChild(badge);
  const bump = () => { badge.textContent = '⦿ EP capture: ' + rec.calls.length; };

  const push = entry => {
    try {
      if (rec.calls.length >= MAX_CALLS) return;
      rec.calls.push(entry);
      bump();
    } catch (e) { /* never break the app */ }
  };
  const reqHeaders = headers => {
    try {
      const out = {};
      if (!headers) return out;
      const iter = typeof headers.forEach === 'function' ? headers : new Headers(headers);
      iter.forEach((v, k) => { if (HEADER_KEYS.includes(k.toLowerCase()) || k.toLowerCase().startsWith('x-')) out[k] = String(v).slice(0, 400); });
      return out;
    } catch (e) { return {}; }
  };

  const of = window.fetch.bind(window);
  window.fetch = async (...args) => {
    const r = await of(...args);
    try {
      const url = String((args[0] && args[0].url) || args[0]);
      const method = String((args[0] && args[0].method) || (args[0] instanceof Request ? args[0].method : 'GET') || 'GET').toUpperCase();
      const want = WANT_URL.test(url);
      if (want || rec.calls.length < 1200) {
        const entry = { via: 'fetch', url, method, status: r.status, contentType: (r.headers && r.headers.get('content-type')) || '' };
        if (want) {
          entry.reqHeaders = reqHeaders(args[0] && args[0].headers);
          if (args[0] instanceof Request && !Object.keys(entry.reqHeaders).length) entry.reqHeaders = reqHeaders(args[0].headers);
          if (method === 'POST') {
            const init = args[1] || {};
            entry.reqBody = typeof init.body === 'string' ? init.body : (args[0] instanceof Request && args[0].body ? '[stream body]' : null);
          }
        }
        const ct = entry.contentType;
        if ((ct.includes('json') || ct.includes('text')) && (want || ct.includes('json'))) {
          const t = await r.clone().text();
          entry.body = t.length > MAX_ENTRY ? t.slice(0, MAX_ENTRY) : t;
          if (t.length > MAX_ENTRY) entry.truncatedCharsBelow = t.length - MAX_ENTRY;
        }
        push(entry);
      }
    } catch (e) { /* never break the app */ }
    return r;
  };

  const xo = XMLHttpRequest.prototype.open, xs = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function (m, u) { this.__u = u; this.__m = m; return xo.apply(this, arguments); };
  XMLHttpRequest.prototype.send = function (body) {
    this.addEventListener('load', () => {
      try {
        const url = String(this.__u || '');
        const want = WANT_URL.test(url);
        if (!want && rec.calls.length >= 1200) return;
        const entry = { via: 'xhr', url, method: String(this.__m || 'GET').toUpperCase(), status: this.status, contentType: this.getResponseHeader('content-type') };
        if (want) {
          entry.reqHeaders = {};
          HEADER_KEYS.forEach(k => { try { const v = this.getRequestHeader(k); if (v) entry.reqHeaders[k] = String(v).slice(0, 400); } catch (e) {} });
          if (typeof body === 'string') entry.reqBody = body.slice(0, MAX_ENTRY);
        }
        const ct = entry.contentType || '';
        if (typeof this.responseText === 'string' && (want || ct.includes('json'))) {
          entry.body = this.responseText.length > MAX_ENTRY ? this.responseText.slice(0, MAX_ENTRY) : this.responseText;
        }
        push(entry);
      } catch (e) { /* never break the app */ }
    });
    return xs.apply(this, arguments);
  };

  window.__evRec = rec;
  window.__evSave = () => {
    rec.stoppedAt = new Date().toISOString();
    const blob = new Blob([JSON.stringify(rec, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'eduvibe-infinite-capture.json';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('Saved eduvibe-infinite-capture.json with', rec.calls.length, 'recorded calls.');
  };
  console.log('%cEduVibe Infinite Practice recorder ON (' + rec.calls.length + ' calls so far).', 'color:#0d9488;font-weight:bold');
  console.log('Now: open the chapter → START a practice set → answer it → open the SOLUTIONS screen. More sets = more questions. Then run __evSave()');
})();
