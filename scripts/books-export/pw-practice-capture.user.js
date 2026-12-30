// ==UserScript==
// @name         EduPulse PW Practice Capture
// @namespace    edupulse
// @version      1.1
// @description  Records every JSON/text response the pw.eduvibe.cc.cd infinite-practice page makes in YOUR signed-in (or guest) browser session, then downloads pw-infinite-practice-capture.json for import into EduPulse. Reads responses only — no header signing, no proxies, no replay.
// @match        https://pw.eduvibe.cc.cd/*
// @run-at       document-start
// @grant        none
// ==/UserScript==

(function () {
  'use strict';
  if (window.__epPwCapture) return;
  window.__epPwCapture = true;

  const MAX = 4000000; // ~4 MB per response; practice payloads can be large
  const interesting = u => /eduvibe|practice|batch|question|puzzle|api/i.test(String(u));
  const skip = u => /analytics\.google\.com|\/cdn-cgi\/|googletagmanager|facebook\.net/i.test(String(u));

  const R = { startedAt: new Date().toISOString(), page: location.href, calls: [], failedLoads: [] };

  // Failed resource loads (e.g. a lazy chunk that 429s) — recorded so we know
  // what never arrived instead of mistaking an empty page for no data.
  window.addEventListener('error', e => {
    const t = e && e.target;
    if (t && (t.tagName === 'SCRIPT' || t.tagName === 'LINK' || t.tagName === 'IMG')) {
      R.failedLoads.push({ tag: t.tagName, src: String(t.src || t.href || ''), at: new Date().toISOString() });
    }
  }, true);

  const of = window.fetch.bind(window);
  window.fetch = async (...args) => {
    const r = await of(...args);
    try {
      const url = String((args[0] && args[0].url) || args[0]);
      if (interesting(url) && !skip(url)) {
        const ct = (r.headers && r.headers.get && r.headers.get('content-type')) || '';
        const entry = { via: 'fetch', url, method: (args[1] && args[1].method) || 'GET', status: r.status, contentType: ct };
        try {
          const b = args[1] && args[1].body;
          if (typeof b === 'string') entry.reqBody = b.slice(0, 20000);
          else if (b && typeof b.toString === 'function' && !(typeof Blob !== 'undefined' && b instanceof Blob)) entry.reqBody = String(b).slice(0, 20000);
        } catch (e) { /* ignore */ }
        if (ct.includes('json') || ct.includes('text') || ct === '') {
          const t = await r.clone().text();
          entry.body = t.length > MAX ? t.slice(0, MAX) : t;
          if (t.length > MAX) entry.truncatedCharsBelow = t.length - MAX;
        } else {
          entry.body = null; entry.note = 'non-text response (not recorded)';
        }
        R.calls.push(entry);
        console.log('[PW-REC]', r.status, url.slice(0, 140));
      }
    } catch (e) { /* never break the app */ }
    return r;
  };

  const xo = XMLHttpRequest.prototype.open, xs = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function (m, u) { this.__u = u; this.__m = m; return xo.apply(this, arguments); };
  XMLHttpRequest.prototype.send = function (payload) {
    this.__reqBody = typeof payload === 'string' ? payload : (payload ? String(payload) : null);
    this.addEventListener('load', () => {
      try {
        const url = String(this.__u || '');
        if (interesting(url) && !skip(url)) {
          const body = typeof this.responseText === 'string' ? this.responseText.slice(0, MAX) : null;
          R.calls.push({ via: 'xhr', url, method: this.__m, status: this.status, contentType: this.getResponseHeader('content-type'), reqBody: this.__reqBody ? this.__reqBody.slice(0, 20000) : null, body });
          console.log('[PW-REC-xhr]', this.status, url.slice(0, 140));
        }
      } catch (e) {}
    });
    return xs.apply(this, arguments);
  };

  window.__pwRec = R;
  window.__pwSave = () => {
    R.stoppedAt = new Date().toISOString();
    const blob = new Blob([JSON.stringify(R, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pw-infinite-practice-capture.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('Saved pw-infinite-practice-capture.json —', R.calls.length, 'calls,', R.failedLoads.length, 'failed loads.');
  };
  window.__pwList = () => R.calls.map(c => ({ url: c.url, status: c.status, via: c.via, bytes: (c.body || '').length }));

  // ---- floating UI (bottom-right, same look as the Books capture script) ----
  const btn = (label, bg) => {
    const b = document.createElement('button');
    b.textContent = label;
    b.style.cssText = 'background:' + bg + ';color:#fff;border:0;border-radius:8px;padding:10px 12px;font:600 14px sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.35)';
    return b;
  };
  const mount = () => {
    if (document.getElementById('ep-pw-cap')) return;
    const bar = document.createElement('div');
    bar.id = 'ep-pw-cap';
    bar.style.cssText = 'position:fixed;bottom:12px;right:12px;z-index:99999999;display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;max-width:92vw';
    const save = btn('⬇ Save capture (0)', '#b45309');
    const copy = btn('⧉ Copy page text', '#1d4ed8');
    save.onclick = () => { window.__pwSave(); save.textContent = '✓ Saved (' + R.calls.length + ' calls)'; };
    copy.onclick = () => {
      const t = (document.body && document.body.innerText) || '';
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(
        () => { copy.textContent = '✓ Copied'; setTimeout(() => (copy.textContent = '⧉ Copy page text'), 1500); },
        () => { copy.textContent = '✗ Copy failed'; }
      );
    };
    bar.appendChild(save); bar.appendChild(copy);
    (document.body || document.documentElement).appendChild(bar);
    setInterval(() => { if (!save.textContent.startsWith('✓')) save.textContent = '⬇ Save capture (' + R.calls.length + ')'; }, 1000);
  };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  console.log('EduPulse PW Practice Capture ON. Load the infinite-practice page (batchId), let the questions appear, scroll / answer one, then tap “⬇ Save capture”.');
})();