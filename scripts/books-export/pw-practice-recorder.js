// EduVibe PW Infinite-Practice recorder — run in DevTools Console on
// https://pw.eduvibe.cc.cd/infinite-practice?batchId=<...> while signed in
// to your own account.
//
// What it does: hooks the page's own fetch/XHR so every response YOUR session
// legitimately receives while the practice page loads gets logged, then
// __evSave() downloads pw-infinite-practice-capture.json.
//
// What it does NOT do: no request signing, no header forging, no proxies, no
// replay of anything. It only reads responses that already arrive in your tab.
(() => {
  if (window.__evRec) { console.log('Recorder already installed — load the practice page, then run __evSave().'); return; }
  const rec = { startedAt: new Date().toISOString(), page: location.href, calls: [], failedLoads: [] };
  const MAX = 4000000; // practice payloads can be large; keep up to ~4 MB per call
  const interesting = u => /eduvibe|practice|batch|question|puzzle|api/i.test(String(u));

  // Also catch failed resource loads (the lazy chunk 429 issue in the other
  // session was a load failure, not a response) so we know what never arrived.
  window.addEventListener('error', e => {
    const t = e && e.target;
    if (t && (t.tagName === 'SCRIPT' || t.tagName === 'LINK' || t.tagName === 'IMG')) {
      rec.failedLoads.push({ tag: t.tagName, src: String(t.src || t.href || ''), at: new Date().toISOString() });
    }
  }, true);

  const of = window.fetch.bind(window);
  window.fetch = async (...args) => {
    const r = await of(...args);
    try {
      const url = String((args[0] && args[0].url) || args[0]);
      if (interesting(url) && !url.includes('analytics.google.com') && !url.includes('/cdn-cgi/')) {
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
        rec.calls.push(entry);
        console.log('[REC]', r.status, url.slice(0, 140));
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
        if (interesting(url)) {
          const body = typeof this.responseText === 'string' ? this.responseText.slice(0, MAX) : null;
          rec.calls.push({ via: 'xhr', url, method: this.__m, status: this.status, contentType: this.getResponseHeader('content-type'), reqBody: this.__reqBody ? this.__reqBody.slice(0, 20000) : null, body });
          console.log('[REC-xhr]', this.status, url.slice(0, 140));
        }
      } catch (e) {}
    });
    return xs.apply(this, arguments);
  };

  window.__evRec = rec;
  window.__evSave = () => {
    rec.stoppedAt = new Date().toISOString();
    const blob = new Blob([JSON.stringify(rec, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pw-infinite-practice-capture.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('Saved pw-infinite-practice-capture.json with', rec.calls.length, 'recorded calls,', rec.failedLoads.length, 'failed loads.');
  };
  window.__evList = () => rec.calls.map(c => ({ url: c.url, status: c.status, via: c.via, bytes: (c.body || '').length }));

  console.log('PW practice recorder ON. Now: reload the infinite-practice page with batchId, let the questions load, answer one, open a solution/hint if any — then run __evSave().');
})();