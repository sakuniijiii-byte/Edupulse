// ==UserScript==
// @name         EduPulse Books Capture
// @namespace    edupulse
// @version      1.0
// @description  Export Pikachu questions / record EduVibe catalog JSON for the EduPulse Books page. Fallback if Chrome blocks bookmarklets: install via Tampermonkey in Kiwi Browser or Firefox Android.
// @match        https://pikachu-books.vercel.app/*
// @match        https://books.eduvibe.cc.cd/*
// @run-at       document-start
// @grant        none
// ==/UserScript==

(function () {
  'use strict';
  if (window.__epCaptureUI) return;
  window.__epCaptureUI = true;
  const host = location.hostname;
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  function dl(name, obj) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(obj, null, 1)], { type: 'application/json' }));
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }
  function btn(label, bg) {
    const b = document.createElement('button');
    b.textContent = label;
    b.style.cssText = 'background:' + bg + ';color:#fff;border:0;border-radius:8px;padding:10px 12px;font:600 14px sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.35)';
    return b;
  }
  function mount() {
    const bar = document.createElement('div');
    bar.style.cssText = 'position:fixed;bottom:12px;right:12px;z-index:99999999;display:flex;gap:8px';
    bar.dataset.epcap = '1';
    for (const el of mount.els) bar.appendChild(el);
    const go = () => { if (!bar.isConnected) (document.body || document.documentElement).appendChild(bar); };
    if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
  }
  mount.els = [];

  if (host === 'pikachu-books.vercel.app') {
    const b = btn('⬇ Export Pikachu questions', '#b91c1c');
    mount.els.push(b);
    b.onclick = async () => {
      const api = async (base, path) => {
        const r = await fetch(base + '?path=' + encodeURIComponent(path), { credentials: 'same-origin' });
        const t = await r.text();
        let j = null; try { j = JSON.parse(t); } catch (e) {}
        return { s: r.status, j, t: j ? undefined : t.slice(0, 500) };
      };
      const out = { exportedAt: new Date().toISOString(), source: 'pikachu-books.vercel.app', catalog: null, books: {}, errors: [] };
      const c = await api('/api/books', 'books');
      out.catalog = c.j || { status: c.s, body: c.t };
      if (c.s !== 200) {
        out.errors.push({ step: 'catalog', status: c.s, body: c.t });
        dl('pikachu-export.json', out);
        b.textContent = '⚠ HTTP ' + c.s + ' - sign in first, then tap again';
        return;
      }
      const list = c.j.books || [];
      for (let i = 0; i < list.length; i++) {
        const id = list[i].id;
        const rec = { catalogEntry: list[i], detail: null, chapters: null, readerManifest: null, exercises: {} };
        b.textContent = 'Book ' + (i + 1) + '/' + list.length + '…';
        const jobs = [
          ['detail', '/api/books', 'books/' + id],
          ['chapters', '/api/books', 'books/' + id + '/chapters'],
          ['readerManifest', '/api/reader-books', 'books/' + id],
        ];
        for (const [k, base, p] of jobs) {
          const r = await api(base, p);
          rec[k] = r.j || { status: r.s, body: r.t };
          if (r.s !== 200) out.errors.push({ book: id, step: k, status: r.s, body: r.t });
          await sleep(150);
        }
        const ids = new Set();
        for (const ch of ((rec.chapters && rec.chapters.chapters) || []))
          for (const ex of (ch.exercises || [])) if (ex && ex.id) ids.add(ex.id);
        let done = 0;
        for (const exId of ids) {
          const r = await api('/api/books', 'exercises/' + exId);
          rec.exercises[exId] = r.j || { status: r.s, body: r.t };
          if (r.s !== 200) out.errors.push({ book: id, exercise: exId, status: r.s, body: r.t });
          done++;
          b.textContent = 'Book ' + (i + 1) + '/' + list.length + ' · ex ' + done + '/' + ids.size;
          await sleep(150);
        }
        out.books[id] = rec;
        await sleep(200);
      }
      dl('pikachu-export.json', out);
      b.textContent = '✓ Downloaded pikachu-export.json (' + Object.keys(out.books).length + ' books)';
    };
  }

  if (host === 'books.eduvibe.cc.cd') {
    const R = { startedAt: new Date().toISOString(), calls: [] };
    const MAX = 2000000;
    const saveBtn = btn('⬇ Save capture (0)', '#b45309');
    const recBtn = btn('● REC', '#15803d');
    const crawlBtn = btn('⬇ Export FULL catalog + details', '#7c3aed');
    mount.els.push(recBtn, saveBtn, crawlBtn);
    recBtn.onclick = () => alert('Recording every API response now. Browse (change a filter / open a book / open the reader), then tap Save capture.');
    saveBtn.onclick = () => {
      R.stoppedAt = new Date().toISOString();
      dl('eduvibe-capture.json', R);
      saveBtn.textContent = '✓ Downloaded (' + R.calls.length + ' calls)';
    };
    // One-tap full walk: every cohort list page (deduped), then a detail
    // fetch per book (+ chapter/reader guesses for the first 15). All
    // responses are recorded by the fetch wrapper above, so a single
    // download (eduvibe-full-capture.json) contains everything.
    crawlBtn.onclick = async () => {
      const api = 'https://api-books.eduvibe.cc.cd';
      const get = async (u) => {
        try { await window.fetch(u); } catch (e) { /* wrapper records outcomes */ }
        const last = R.calls[R.calls.length - 1];
        if (last && last.url === u && last.body) {
          try { return JSON.parse(last.body); } catch (e) { return null; }
        }
        return null;
      };
      crawlBtn.textContent = 'Catalog: starting…';
      const seen = new Set();
      const ids = [];
      const combos = [];
      for (const c of ['9', '10', '11', '12', '12+'])
        for (const e of ['IIT-JEE', 'NEET', 'SCHOOL_PREPARATION', 'UPSC']) combos.push([c, e]);
      for (const [c, e] of combos) {
        let page = 1, totalPages = 1;
        while (page <= totalPages) {
          const u = api + '/books?classes=' + encodeURIComponent(c) + '&exams=' + encodeURIComponent(e) + '&page=' + page + '&limit=50';
          const j = await get(u);
          if (!j || !Array.isArray(j.data)) break;
          if (j.paginate && j.paginate.totalPages) totalPages = j.paginate.totalPages;
          for (const b of j.data)
            if (b._id && !seen.has(b._id)) { seen.add(b._id); ids.push(b._id); }
          crawlBtn.textContent = 'Catalog ' + c + '/' + e + ' p' + page + ' · ' + ids.length + ' books so far';
          page++;
          await sleep(120);
        }
      }
      let i = 0;
      for (const id of ids) {
        i++;
        await get(api + '/books/' + id);
        if (i <= 15) {
          await get(api + '/books/' + id + '/chapters');
          await get(api + '/books/' + id + '/reader');
        }
        crawlBtn.textContent = 'Details ' + i + '/' + ids.length + ' · keep this tab open';
        await sleep(100);
      }
      R.stoppedAt = new Date().toISOString();
      dl('eduvibe-full-capture.json', R);
      crawlBtn.textContent = '✓ Downloaded eduvibe-full-capture.json';
    };
    const note = () => { saveBtn.textContent = '⬇ Save capture (' + R.calls.length + ')'; };

    const of = window.fetch.bind(window);
    window.fetch = async (...a) => {
      const r = await of(...a);
      try {
        const u = String((a[0] && a[0].url) || a[0]);
        const ct = (r.headers.get('content-type') || '');
        const e = { via: 'fetch', url: u, status: r.status, contentType: ct };
        if (ct.includes('json') || ct.includes('text')) {
          const t = await r.clone().text();
          e.body = t.slice(0, MAX);
          if (t.length > MAX) e.truncatedCharsBelow = t.length - MAX;
        } else {
          e.body = null;
          e.note = 'non-text response (not recorded)';
        }
        R.calls.push(e);
        note();
      } catch (x) { /* never break the app */ }
      return r;
    };

    const xo = XMLHttpRequest.prototype.open, xs = XMLHttpRequest.prototype.send;
    XMLHttpRequest.prototype.open = function (m, u) { this.__u = u; return xo.apply(this, arguments); };
    XMLHttpRequest.prototype.send = function () {
      this.addEventListener('load', () => {
        try {
          R.calls.push({
            via: 'xhr',
            url: String(this.__u),
            status: this.status,
            contentType: this.getResponseHeader('content-type'),
            body: typeof this.responseText === 'string' ? this.responseText.slice(0, MAX) : null,
          });
          note();
        } catch (x) {}
      });
      return xs.apply(this, arguments);
    };
  }

  mount();
})();
