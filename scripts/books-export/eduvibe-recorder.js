// EduVibe Books recorder — run in DevTools Console on
// https://books.eduvibe.cc.cd/ (see README.md in this folder).
// Records every fetch/XHR JSON response the app makes while you browse,
// then call __evSave() to download eduvibe-capture.json. This is needed
// because api-books.eduvibe.cc.cd is Cloudflare-blocked for server-side
// clients; your browser session passes, so we capture its responses.
(() => {
  if (window.__evRec) { console.log('Recorder already installed — keep browsing, then run __evSave().'); return; }
  const rec = { startedAt: new Date().toISOString(), calls: [] };
  const MAX = 2000000;

  const of = window.fetch.bind(window);
  window.fetch = async (...args) => {
    const r = await of(...args);
    try {
      const url = String((args[0] && args[0].url) || args[0]);
      const ct = (r.headers && r.headers.get && r.headers.get('content-type')) || '';
      const entry = { via: 'fetch', url, status: r.status, contentType: ct };
      if (ct.includes('json') || ct.includes('text')) {
        const t = await r.clone().text();
        entry.body = t.length > MAX ? t.slice(0, MAX) : t;
        if (t.length > MAX) entry.truncatedCharsBelow = t.length - MAX;
      } else {
        entry.body = null; entry.note = 'non-text response (not recorded)';
      }
      rec.calls.push(entry);
      console.log('[REC]', r.status, url.slice(0, 140));
    } catch (e) { /* never break the app */ }
    return r;
  };

  const xo = XMLHttpRequest.prototype.open, xs = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function (m, u) { this.__u = u; this.__m = m; return xo.apply(this, arguments); };
  XMLHttpRequest.prototype.send = function () {
    this.addEventListener('load', () => {
      try {
        const body = typeof this.responseText === 'string' ? this.responseText.slice(0, MAX) : null;
        rec.calls.push({ via: 'xhr', url: String(this.__u), method: this.__m, status: this.status, contentType: this.getResponseHeader('content-type'), body });
        console.log('[REC-xhr]', this.status, String(this.__u).slice(0, 140));
      } catch (e) {}
    });
    return xs.apply(this, arguments);
  };

  window.__evRec = rec;
  window.__evSave = () => {
    rec.stoppedAt = new Date().toISOString();
    const blob = new Blob([JSON.stringify(rec, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'eduvibe-capture.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('Saved eduvibe-capture.json with', rec.calls.length, 'recorded calls.');
  };
  console.log('EduVibe recorder ON. Now: change a cohort filter / search something, open any book, open its reader, scroll the list — then run __evSave().');
})();
