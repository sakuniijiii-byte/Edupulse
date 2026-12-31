// ==UserScript==
// @name         EduPulse MARKS (getmarks) capture
// @namespace    edupulse
// @version      1.0
// @description  Record web.getmarks.app /api calls while you browse, and export books + chapterwise questions for EduPulse.
// @match        https://web.getmarks.app/*
// @run-at       document-start
// @grant        none
// ==/UserScript==
//
// Install in Tampermonkey (Firefox Android works; Chrome Android cannot run
// userscripts). Sign in on https://web.getmarks.app first.
//
// Buttons (bottom-right):
//   ⬤ GM Recorder   — toggle fetch/XHR recording of /api/* JSON responses
//   ⬇ GM Save       — download getmarks-capture.json (recorded calls)
//   ⬇ GM Export     — walk known endpoints: /api/v4/neet/books, /api/v1/tbs/*,
//                     /api/v1|v2/cpyqb/exams/{id}/subjects, then paginated
//                     /api/v3/cpyqb/chapters/{chapterId}/questions?limit=300&offset=N
//
// The Authorization header VALUE is never written to disk or to the capture
// files — only `auth: "bearer-present" | "none"` is recorded.
//
// See scripts/books-export/README.md §3 and docs/getmarks-books-questions-endpoints.md.
(function () {
  'use strict';
  if (window.__gmUI) return;
  window.__gmUI = true;

  const MAX = 2000000;          // max chars of a response body kept per call
  const JWT_RE = /eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}/;
  // The JSON API is NOT on web.getmarks.app (that host 404s /api/*);
  // the SPA calls this host cross-origin (live recon 2026-12-31, §6b of the endpoints doc).
  const API = 'https://production.getmarks.app';
  const CANDIDATE_EXAMS = ['615f0e999476412f48314daf', '61a8a124e8ce0dc8a5c62d2c', '616059730283de43c87e3e22'];
  const CONC = 6;               // parallel chapter requests during Export
  const MAX_CHAPTERS = 400;     // safety cap on chapter walks per run
  const MAX_PAGES = 10;         // pagination cap per chapter (limit 300 → 3000 Qs)

  const rec = { startedAt: new Date().toISOString(), source: 'web.getmarks.app', calls: [] };
  let recording = true;

  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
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
    b.style.cssText = 'background:' + bg + ';color:#fff;border:0;border-radius:8px;padding:10px 12px;font:600 13px sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.35);cursor:pointer';
    return b;
  }
  function mount() {
    const bar = document.createElement('div');
    bar.style.cssText = 'position:fixed;bottom:12px;right:12px;z-index:99999999;display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;max-width:92vw';
    bar.dataset.gmcap = '1';
    for (const el of mount.els) bar.appendChild(el);
    const go = () => { if (!bar.isConnected) (document.body || document.documentElement).appendChild(bar); };
    if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
  }
  mount.els = [];

  // ---------- token (never printed / never saved) ----------
  function findToken() {
    for (const store of [window.localStorage, window.sessionStorage]) {
      try {
        for (let i = 0; i < store.length; i++) {
          const k = store.key(i);
          const v = store.getItem(k) || '';
          const m = v.match(JWT_RE);
          if (m) return m[0];
        }
      } catch (e) { /* storage may be blocked */ }
    }
    return null;
  }

  // ---------- recorder ----------
  function headerHasBearer(h) {
    try {
      if (!h) return false;
      if (typeof h.get === 'function') return /^Bearer /i.test(h.get('Authorization') || '');
      if (Array.isArray(h)) return h.some((p) => /^authorization$/i.test(String(p[0])) && /^Bearer /i.test(String(p[1])));
      if (typeof h === 'object') return Object.keys(h).some((k) => /^authorization$/i.test(k) && /^Bearer /i.test(String(h[k])));
    } catch (e) { /* ignore */ }
    return false;
  }
  function logCall(e) { console.log('[GM-REC]', e.status || 0, String(e.url).slice(0, 140)); }
  function recordEntry(entry) {
    if (!recording) return;
    if (!/\/api\//.test(entry.url)) return; // only same-origin API traffic
    rec.calls.push(entry);
    logCall(entry);
  }

  const of = window.fetch.bind(window);
  window.fetch = async (...args) => {
    const r = await of(...args);
    try {
      const req = args[0];
      const init = args[1] || {};
      const url = String((req && req.url) || req);
      const ct = (r.headers && r.headers.get && r.headers.get('content-type')) || '';
      const e = { via: 'fetch', url, method: init.method || (req && req.method) || 'GET', status: r.status, contentType: ct, auth: headerHasBearer(init.headers || (req && req.headers)) ? 'bearer-present' : 'none' };
      if (ct.includes('json') || ct.includes('text')) {
        r.clone().text().then((t) => {
          e.body = t.length > MAX ? t.slice(0, MAX) : t;
          if (t.length > MAX) e.truncatedCharsBelow = t.length - MAX;
          recordEntry(e);
        }).catch(() => {});
      } else {
        e.note = 'non-text response (not recorded)';
        recordEntry(e);
      }
    } catch (err) { /* never break the app */ }
    return r;
  };

  const xo = XMLHttpRequest.prototype.open, xsend = XMLHttpRequest.prototype.send, xset = XMLHttpRequest.prototype.setRequestHeader;
  XMLHttpRequest.prototype.open = function (m, u) { this.__gmU = String(u); this.__gmM = m; this.__gmBearer = false; return xo.apply(this, arguments); };
  XMLHttpRequest.prototype.setRequestHeader = function (k, v) {
    if (/^authorization$/i.test(String(k)) && /^Bearer /i.test(String(v))) this.__gmBearer = true;
    return xset.apply(this, arguments);
  };
  XMLHttpRequest.prototype.send = function () {
    this.addEventListener('load', () => {
      try {
        const url = String(this.__gmU || '');
        if (!/\/api\//.test(url)) return;
        const ct = (this.getResponseHeader('content-type') || '');
        const body = typeof this.responseText === 'string' ? this.responseText : null;
        const e = { via: 'xhr', url, method: this.__gmM || 'GET', status: this.status, contentType: ct, auth: this.__gmBearer ? 'bearer-present' : 'none' };
        if (body != null) { e.body = body.length > MAX ? body.slice(0, MAX) : body; if (body.length > MAX) e.truncatedCharsBelow = body.length - MAX; }
        else e.note = 'empty responseText';
        recordEntry(e);
      } catch (err) { /* ignore */ }
    });
    return xsend.apply(this, arguments);
  };

  window.__gmRec = rec;
  window.__gmSave = () => {
    rec.stoppedAt = new Date().toISOString();
    dl('getmarks-capture.json', rec);
    console.log('Saved getmarks-capture.json with', rec.calls.length, 'recorded calls.');
  };

  // ---------- API helper (retry + timeout) ----------
  async function apiRaw(path, token, opts) {
    opts = opts || {};
    let last = { s: 0, j: null, t: 'ERR unknown' };
    for (let attempt = 0; attempt < 3; attempt++) {
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), opts.timeout || 30000);
      try {
        const headers = { Accept: 'application/json, text/plain, */*' };
        if (token) headers.Authorization = 'Bearer ' + token;
        const r = await (window.__gmRawFetch || fetch)(path, { credentials: 'same-origin', headers, signal: ctrl.signal });
        const t = await r.text();
        let j = null; try { j = JSON.parse(t); } catch (e) { /* non-JSON */ }
        last = { s: r.status, j, t: j ? undefined : t.slice(0, 500) };
      } catch (e) {
        last = { s: 0, j: null, t: 'ERR ' + ((e && e.name === 'AbortError') ? 'timeout' : ((e && e.message) || e)) };
      } finally { clearTimeout(timer); }
      const retryable = last.s === 0 || last.s === 429 || (last.s >= 500 && last.s <= 504);
      if (!retryable || attempt === 2) return last;
      await sleep(400 * Math.pow(2, attempt) + Math.floor(Math.random() * 250));
    }
    return last;
  }

  // ---------- export walk ----------
  async function exportWalk(button) {
    let token = findToken();
    let tokenSource = 'localStorage/sessionStorage';
    if (!token) {
      token = prompt('MARKS token not found in storage. Paste your bearer token (DevTools → Network → any /api/* request → Request Headers → Authorization, after "Bearer "):');
      tokenSource = 'prompt';
    }
    if (!token) { button.textContent = '⚠ No token — export cancelled'; return; }

    const out = {
      exportedAt: new Date().toISOString(),
      source: 'web.getmarks.app',
      tokenSource,
      books: null,
      bookSubjects: {},
      tbs: {},
      cpyqb: { exams: {}, chapters: {} },
      errors: [],
    };
    const note = (step, r) => { if (r.s !== 200) out.errors.push({ step, status: r.s, body: r.t || (r.j ? JSON.stringify(r.j).slice(0, 500) : undefined) }); };
    const prog = (t) => { button.textContent = t; console.log('[GM-EXPORT]', t); };

    // 1) Must-Do Digital Books list
    prog('Books list…');
    const b0 = await apiRaw(API + '/api/v4/neet/books', token);
    out.books = b0.j || { status: b0.s, body: b0.t };
    note('v4-neet-books', b0);
    const books = (b0.j && b0.j.data && b0.j.data.books) || [];

    // 2) subjects per book (small payload each)
    let i = 0;
    for (const bk of books) {
      i++;
      prog('Book subjects ' + i + '/' + books.length + '…');
      const r = await apiRaw(API + '/api/v4/neet/books/' + encodeURIComponent(bk._id) + '/subjects', token);
      out.bookSubjects[bk._id] = r.j || { status: r.s, body: r.t };
      if (r.s !== 200) out.errors.push({ step: 'book-subjects', book: bk._id, status: r.s, body: r.t });
    }

    // 3) textbook solutions dashboards
    prog('Textbook dashboards…');
    out.tbs.details = (await apiRaw(API + '/api/v1/tbs/dashboard/details', token)).j || null;
    out.tbs.lastSeen = (await apiRaw(API + '/api/v1/tbs/dashboard/last-seen-books', token)).j || null;

    // 4) cpyqb exams → subjects → chapters (legacy v1 endpoint, v2 fallback)
    const chapterJobs = []; // { exam, subject, chapterId, title }
    const seenChapters = new Set();
    for (const examId of CANDIDATE_EXAMS) {
      let res = await apiRaw(API + '/api/v1/cpyqb/exams/' + encodeURIComponent(examId) + '/subjects', token);
      let used = 'v1';
      if (res.s !== 200) { res = await apiRaw(API + '/api/v2/cpyqb/exams/' + encodeURIComponent(examId) + '/subjects', token); used = 'v2'; }
      out.cpyqb.exams[examId] = { via: used, ...(res.j ? { data: res.j } : { status: res.s, body: res.t }) };
      if (res.s !== 200) { out.errors.push({ step: 'cpyqb-exam-subjects', exam: examId, via: used, status: res.s, body: res.t }); continue; }
      const subjects = (res.j && res.j.data && res.j.data.subjects) || [];
      for (const sub of subjects) {
        for (const cid of (sub.chapters || [])) {
          if (seenChapters.has(cid)) continue;
          seenChapters.add(cid);
          chapterJobs.push({ exam: examId, subject: sub.subjectId && sub.subjectId._id ? sub.subjectId._id : sub._id, subjectTitle: sub.subjectId && sub.subjectId.title ? sub.subjectId.title : sub.title, chapterId: cid });
        }
      }
    }

    // 5) chapterwise questions (paginated, pooled)
    const jobs = chapterJobs.slice(0, MAX_CHAPTERS);
    if (chapterJobs.length > jobs.length) out.errors.push({ step: 'cap', skipped: chapterJobs.length - jobs.length });
    let idx = 0, done = 0, lastSnap = 0;
    const runners = [];
    for (let w = 0; w < Math.max(1, Math.min(CONC, jobs.length)); w++) {
      runners.push((async () => {
        while (idx < jobs.length) {
          const job = jobs[idx++];
          const pages = [];
          let offset = 0, count = null, filters = null;
          for (let p = 0; p < MAX_PAGES; p++) {
            const r = await apiRaw(API + '/api/v3/cpyqb/chapters/' + encodeURIComponent(job.chapterId) + '/questions?limit=300&offset=' + offset, token);
            if (r.s !== 200) {
              out.errors.push({ step: 'chapter-questions', chapter: job.chapterId, status: r.s, body: r.t });
              break;
            }
            const d = r.j || {};
            if (count == null) { count = d.count; filters = d.filters; }
            const items = d.data || [];
            pages.push(...items);
            if (!items.length || (typeof count === 'number' && pages.length >= count)) break;
            offset += 300;
          }
          out.cpyqb.chapters[job.chapterId] = { exam: job.exam, subject: job.subject, subjectTitle: job.subjectTitle, count, filters, questions: pages };
          done++;
          prog('Chapter questions ' + done + '/' + jobs.length + '…');
          if (done - lastSnap >= 100 && done < jobs.length) {
            lastSnap = done;
            dl('getmarks-export-partial.json', out);
            console.log('Saved safety snapshot getmarks-export-partial.json');
          }
        }
      })());
    }
    await Promise.all(runners);

    out.stats = {
      books: books.length,
      bookSubjects: Object.keys(out.bookSubjects).length,
      exams: Object.keys(out.cpyqb.exams).length,
      chapters: Object.keys(out.cpyqb.chapters).length,
      questions: Object.values(out.cpyqb.chapters).reduce((n, c) => n + ((c && c.questions && c.questions.length) || 0), 0),
      errors: out.errors.length,
    };
    dl('getmarks-export.json', out);
    prog('✅ Exported ' + out.stats.books + ' books · ' + out.stats.chapters + ' chapters · ' + out.stats.questions + ' questions · ' + out.stats.errors + ' errors');
  }

  // ---------- buttons ----------
  const recBtn = btn('⬤ GM Recorder ON', '#166534');
  recBtn.onclick = () => {
    recording = !recording;
    recBtn.textContent = recording ? '⬤ GM Recorder ON' : '⬤ GM Recorder OFF';
    recBtn.style.background = recording ? '#166534' : '#6b7280';
  };
  const saveBtn = btn('⬇ GM Save capture', '#1d4ed8');
  saveBtn.onclick = () => window.__gmSave();
  const expBtn = btn('⬇ GM Export books + PYQs', '#b91c1c');
  expBtn.onclick = () => { expBtn.disabled = true; exportWalk(expBtn).finally(() => { expBtn.disabled = false; }); };
  mount.els.push(recBtn, saveBtn, expBtn);
  mount();

  console.log('[GM] MARKS capture UI ready — recorder ' + (recording ? 'ON' : 'OFF') + '. Sign in, browse a book/chapter, then GM Save or GM Export.');
})();