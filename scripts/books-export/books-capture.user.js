// ==UserScript==
// @name         EduPulse Books Capture
// @namespace    edupulse
// @version      1.3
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
    bar.style.cssText = 'position:fixed;bottom:12px;right:12px;z-index:99999999;display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;max-width:92vw';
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
      // FAST walk for 200+ books (v1.3): 16 requests in flight (HTTP/2
      // streams), no artificial delays, retry-with-backoff on 429/5xx/
      // network errors, 30s timeout per request, exercises deduped across
      // books, chapters-only per book (detail + reader-manifest calls are
      // skipped — the import only needs chapters + exercises), and a
      // safety snapshot every 500 exercises.
      const CONC = 16;
      const api = async (base, path) => {
        let last = { s: 0, j: null, t: 'ERR unknown' };
        for (let attempt = 0; attempt < 3; attempt++) {
          const ctrl = new AbortController();
          const timer = setTimeout(() => ctrl.abort(), 30000);
          try {
            const r = await fetch(base + '?path=' + encodeURIComponent(path), { credentials: 'same-origin', signal: ctrl.signal });
            const t = await r.text();
            let j = null; try { j = JSON.parse(t); } catch (e) {}
            last = { s: r.status, j, t: j ? undefined : t.slice(0, 500) };
          } catch (e) {
            last = { s: 0, j: null, t: 'ERR ' + ((e && e.message) || e) };
          } finally { clearTimeout(timer); }
          const retryable = last.s === 0 || last.s === 429 || (last.s >= 500 && last.s <= 504);
          if (!retryable || attempt === 2) return last;
          await sleep(400 * Math.pow(2, attempt) + Math.floor(Math.random() * 250));
        }
        return last;
      };
      const pool = async (items, worker, onDone) => {
        let idx = 0, done = 0;
        const runners = [];
        const n = Math.max(1, Math.min(CONC, items.length || 1));
        for (let w = 0; w < n; w++) runners.push((async () => {
          while (idx < items.length) {
            const cur = items[idx++];
            await worker(cur);
            done++; if (onDone) onDone(done, items.length);
          }
        })());
        await Promise.all(runners);
      };
      const out = { exportedAt: new Date().toISOString(), source: 'pikachu-books.vercel.app', catalog: null, books: {}, errors: [] };
      b.textContent = 'Loading catalog…';
      const c = await api('/api/books', 'books');
      out.catalog = c.j || { status: c.s, body: c.t };
      if (c.s !== 200) {
        out.errors.push({ step: 'catalog', status: c.s, body: c.t });
        dl('pikachu-export.json', out);
        b.textContent = '⚠ HTTP ' + c.s + ' - sign in first, then tap again';
        return;
      }
      const list = c.j.books || [];
      list.forEach(bk => { out.books[bk.id] = { catalogEntry: bk, detail: null, chapters: null, readerManifest: null, exercises: {} }; });
      // Phase 1 (parallel): chapter lists only (exercise ids live there)
      await pool(list, async (bk) => {
        const rec = out.books[bk.id];
        const r = await api('/api/books', 'books/' + bk.id + '/chapters');
        rec.chapters = r.j || { status: r.s, body: r.t };
        if (r.s !== 200) out.errors.push({ book: bk.id, step: 'chapters', status: r.s, body: r.t });
      }, (d, t) => { b.textContent = 'Book chapters ' + d + '/' + t + '…'; });
      // Phase 2 (parallel): every exercise once, shared across books
      const exBooks = {};
      list.forEach(bk => {
        const rec = out.books[bk.id];
        ((rec.chapters && rec.chapters.chapters) || []).forEach(ch => (ch.exercises || []).forEach(ex => {
          if (ex && ex.id) (exBooks[ex.id] = exBooks[ex.id] || []).push(bk.id);
        }));
      });
      const exIds = Object.keys(exBooks);
      let lastSave = 0;
      await pool(exIds, async (exId) => {
        const r = await api('/api/books', 'exercises/' + exId);
        const val = r.j || { status: r.s, body: r.t };
        exBooks[exId].forEach(bid => { out.books[bid].exercises[exId] = val; });
        if (r.s !== 200) out.errors.push({ exercise: exId, status: r.s, body: r.t });
      }, (d, t) => {
        b.textContent = 'Exercises ' + d + '/' + t + ' · keep tab open';
        if (d - lastSave >= 500 && d < t) { lastSave = d; dl('pikachu-export-partial.json', out); }
      });
      dl('pikachu-export.json', out);
      b.textContent = '✓ Downloaded pikachu-export.json (' + Object.keys(out.books).length + ' books, ' + exIds.length + ' exercises, ' + out.errors.length + ' errors)';
    };
  }

  if (host === 'books.eduvibe.cc.cd') {
    const R = { startedAt: new Date().toISOString(), calls: [] };
    const MAX = 2000000;
    const saveBtn = btn('⬇ Save capture (0)', '#b45309');
    const recBtn = btn('● REC', '#15803d');
    const crawlBtn = btn('⬇ Export FULL catalog + details', '#7c3aed');
    const detailsBtn = btn('⬇ Fetch ALL chapter lists', '#0f766e');
    mount.els.push(recBtn, saveBtn, crawlBtn, detailsBtn);
    recBtn.onclick = () => alert('Recording every API response now. Browse (change a filter / open a book / open the reader), then tap Save capture.');
    saveBtn.onclick = () => {
      R.stoppedAt = new Date().toISOString();
      dl('eduvibe-capture.json', R);
      saveBtn.textContent = '✓ Downloaded (' + R.calls.length + ' calls)';
    };
    // One-tap full walk: every cohort list page (deduped), then a detail
    // fetch per book (+ chapter/reader guesses for the first 15). All
    // responses are recorded by the fetch wrapper below, so a single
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
    // Fetch /books/details for every book (chapter lists). Captured app
    // traffic shows no query string, i.e. bookId travels in a POST body.
    // Probe a few request shapes on the first book, then reuse the one
    // that returns chapterDetails for all remaining books.
    detailsBtn.onclick = async () => {
      const api = 'https://api-books.eduvibe.cc.cd';
      const lastJson = (u) => {
        const last = R.calls[R.calls.length - 1];
        if (last && last.url === u && last.body) {
          try { return JSON.parse(last.body); } catch (e) { return null; }
        }
        return null;
      };
      const call = async (url, opts) => {
        try { await window.fetch(url, opts); } catch (e) { /* wrapper records outcomes */ }
        return lastJson(url);
      };
      detailsBtn.textContent = 'Chapter lists: collecting book ids…';
      const ids = [];
      const seen = new Set();
      const combos = [];
      for (const c of ['9', '10', '11', '12', '12+'])
        for (const e of ['IIT-JEE', 'NEET', 'SCHOOL_PREPARATION', 'UPSC']) combos.push([c, e]);
      for (const [c, e] of combos) {
        let page = 1, totalPages = 1;
        while (page <= totalPages) {
          const u = api + '/books?classes=' + encodeURIComponent(c) + '&exams=' + encodeURIComponent(e) + '&page=' + page + '&limit=50';
          const j = await call(u);
          if (!j || !Array.isArray(j.data)) break;
          if (j.paginate && j.paginate.totalPages) totalPages = j.paginate.totalPages;
          for (const b of j.data)
            if (b._id && !seen.has(b._id)) { seen.add(b._id); ids.push(b._id); }
          page++;
          await sleep(100);
        }
      }
      if (!ids.length) { detailsBtn.textContent = '⚠ No books found - reload the page and retry'; return; }
      detailsBtn.textContent = 'Chapter lists: ' + ids.length + ' books, probing format…';
      const jsonPost = (obj) => ({ method: 'POST', credentials: 'include', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(obj) });
      const variants = [
        id => [api + '/books/details', jsonPost({ bookId: id })],
        id => [api + '/books/details', jsonPost({ id })],
        id => [api + '/books/details?bookId=' + encodeURIComponent(id), { credentials: 'include' }],
      ];
      let working = null;
      for (const v of variants) {
        const [u, o] = v(ids[0]);
        const j = await call(u, o);
        if (j && j.data && Array.isArray(j.data.chapterDetails)) { working = v; break; }
        await sleep(150);
      }
      if (!working) {
        detailsBtn.textContent = '⚠ Format not recognized - saving what was recorded';
        R.stoppedAt = new Date().toISOString();
        dl('eduvibe-details-capture.json', R);
        return;
      }
      let i = 1; // first book fetched by the probe
      for (let k = 1; k < ids.length; k++) {
        const [u, o] = working(ids[k]);
        await call(u, o);
        i++;
        detailsBtn.textContent = 'Chapter lists ' + i + '/' + ids.length + ' · keep tab open';
        await sleep(110);
      }
      R.stoppedAt = new Date().toISOString();
      dl('eduvibe-details-capture.json', R);
      detailsBtn.textContent = '✓ Downloaded eduvibe-details-capture.json';
    };
    const note = () => { saveBtn.textContent = '⬇ Save capture (' + R.calls.length + ')'; };

    const of = window.fetch.bind(window);
    window.fetch = async (...a) => {
      const r = await of(...a);
      try {
        const u = String((a[0] && a[0].url) || a[0]);
        const ct = (r.headers.get('content-type') || '');
        let reqBody = null;
        try { reqBody = a[1] && a[1].body ? String(a[1].body).slice(0, 2000) : null; } catch (x) {}
        const e = { via: 'fetch', url: u, method: (a[1] && a[1].method) || (a[0] && a[0].method) || 'GET', reqBody, status: r.status, contentType: ct };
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
    XMLHttpRequest.prototype.open = function (m, u) { this.__u = u; this.__m = m; return xo.apply(this, arguments); };
    XMLHttpRequest.prototype.send = function (body) {
      this.__body = body ? String(body).slice(0, 2000) : null;
      this.addEventListener('load', () => {
        try {
          R.calls.push({
            via: 'xhr',
            url: String(this.__u),
            method: this.__m || 'GET',
            reqBody: this.__body,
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
