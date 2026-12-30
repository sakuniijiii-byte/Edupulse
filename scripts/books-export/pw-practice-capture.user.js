// ==UserScript==
// @name         EduPulse PW Practice Capture
// @namespace    edupulse
// @version      1.7
// @description  Records every JSON/text response (and request body) the pw.eduvibe.cc.cd infinite-practice page makes in YOUR signed-in (or guest) browser session, and can crawl the batch's practice bank (subjects -> chapters -> start-test -> submit-question) from that same session. Reads responses only — no header signing, no proxies, no replay.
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
  const skip = u => /analytics\.google\.com|\/cdn-cgi\/|googletagmanager|facebook\.net|doubleclick/i.test(String(u));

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

  // ---------------------------------------------------------------------
  // Practice bank crawler (same session, same API the page uses)
  // ---------------------------------------------------------------------
  const API = 'https://api.penpencil.cc.cd';
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  async function api(path, opts = {}) {
    const r = await fetch(API + path, {
      method: opts.method || 'GET',
      headers: { 'Content-Type': 'application/json' },
      body: opts.body ? JSON.stringify(opts.body) : undefined,
      credentials: 'include',
    });
    const t = await r.text();
    let j = null; try { j = JSON.parse(t); } catch (e) {}
    if (!r.ok || !j || j.success === false) {
      const msg = r.status + ' ' + (t || '').slice(0, 140);
      if (/Request signature/i.test(t)) throw new Error(msg + ' — the API needs the site\'s signed requests; run the crawl from the page where the app signs them, or capture the app\'s own calls instead');
      throw new Error(msg);
    }
    return j;
  }

  window.__pwBank = null;
  window.__pwCrawlRunning = false;
  window.__pwSaveBank = () => {
    const bank = window.__pwBank;
    if (!bank) { alert('No bank data yet — run the crawl first.'); return; }
    const blob = new Blob([JSON.stringify(bank, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pw-infinite-practice-bank.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  };

  // --- background-friendly: resumable via localStorage + screen wake lock ---
  const LS_PREFIX = 'epPwBanks:';
  const LS_CAP = 1500; // questions kept in localStorage (~2 MB)
  const saveBankLocal = (bank) => {
    try {
      const payload = { batchId: bank.batchId, startedAt: bank.startedAt, savedAt: new Date().toISOString(), subjects: bank.subjects, errors: bank.errors, questions: bank.questions.slice(0, LS_CAP) };
      localStorage.setItem(LS_PREFIX + bank.batchId, JSON.stringify(payload));
      if (bank.questions.length > LS_CAP) console.log('[pw-bank] localStorage cap reached; extra questions stay in memory only');
    } catch (e) { console.log('[pw-bank] local save skipped:', e && e.message); }
  };
  const loadBankLocal = (batchId) => {
    try {
      const raw = localStorage.getItem(LS_PREFIX + batchId);
      if (!raw) return null;
      const j = JSON.parse(raw);
      if (!j || !Array.isArray(j.questions)) return null;
      return j;
    } catch (e) { return null; }
  };

  window.__pwCrawl = async ({ testsPerChapter = 2, questionsPerTest = 10, onlySubject = 0 } = {}) => {
    if (window.__pwCrawlRunning) { alert('Crawl already running.'); return; }
    const batchId = new URLSearchParams(location.search).get('batchId');
    if (!batchId) { alert('Open the infinite-practice page with ?batchId=... first.'); return; }
    // Diagnostic: the API rejects unsigned requests with "Request signature
    // missing or invalid". If the app signs via a global fetch wrapper, our
    // calls inherit it; log what fetch is so we know which case we are in.
    try {
      const src = String(window.fetch && window.fetch.toString ? window.fetch.toString() : '');
      console.log('[pw-bank] fetch signature check:', /signature|x-request|puzzle/i.test(src) ? 'APP-WRAPPED (signed)' : 'PLAIN (unsigned)', '|', src.slice(0, 160));
      if (/signature|x-request|puzzle/i.test(src)) window.__pwFetchSigned = true;
    } catch (e) {}
    window.__pwCrawlRunning = true;
    const saved = loadBankLocal(batchId);
    const bank = saved
      ? { batchId, startedAt: saved.startedAt || new Date().toISOString(), resumedFrom: saved.savedAt || null, subjects: saved.subjects || [], questions: saved.questions || [], errors: saved.errors || [] }
      : { batchId, startedAt: new Date().toISOString(), subjects: [], questions: [], errors: [] };
    window.__pwBank = bank;
    if (saved) console.log('[pw-bank] resuming from saved bank —', bank.questions.length, 'questions already');
    const seen = new Set(bank.questions.map(q => q.id));
    // keep the screen awake so a background tab keeps running at full speed
    try { if (navigator.wakeLock && navigator.wakeLock.request) window.__pwWake = await navigator.wakeLock.request('screen'); } catch (e) {}
    const qpt = Math.max(1, Math.min(50, Number(questionsPerTest) || 10));
    const tpc = Math.max(1, Math.min(20, Number(testsPerChapter) || 2));
    const only = Number(onlySubject) || 0;
    try {
      const sres = await api('/infinite-practice/subjects?batchId=' + encodeURIComponent(batchId));
      const meta = sres.data || {};
      const examCategory = meta.examCategory;
      const exams = meta.exams || [];
      let subjects = meta.subjects || [];
      if (only > 0 && only <= subjects.length) subjects = [subjects[only - 1]];
      for (const s of subjects) {
        const chRes = await api('/infinite-practice/chapters?batchId=' + encodeURIComponent(batchId) + '&subjectId=' + encodeURIComponent(s.subjectId));
        const chapters = chRes.data || [];
        bank.subjects.push({ name: s.englishName, id: s.subjectId, chapters: chapters.map(c => c.englishName) });
        for (const ch of chapters) {
          for (let t = 0; t < tpc; t++) {
            let start = null;
            for (let attempt = 1; attempt <= 3; attempt++) {
              try {
                start = await api('/infinite-practice/start-test', { method: 'POST', body: {
                  batchId, exams, examCategory, testMode: 'EXAM', questionsCount: qpt,
                  chapters: [{ chapterId: ch.chapterId, classId: ch.classId }],
                  subject: s.subjectId, difficultyLevel: [1, 2, 3], isReattempt: false, language: 'English',
                } });
                break;
              } catch (e) {
                if (/401|403/.test(String(e.message))) throw e;
                await sleep(800 * attempt);
              }
            }
            if (!start) { bank.errors.push({ step: 'start-test', chapterId: ch.chapterId, error: 'failed after retries' }); continue; }
            const testId = start.data._id;
            const questions = start.data.questions || [];
            for (let i = 0; i < questions.length; i++) {
              const q = questions[i];
              let ans = null;
              try {
                const sub = await api('/infinite-practice/submit-question?testId=' + encodeURIComponent(testId), { method: 'POST', body: {
                  questionId: q.questionId, status: 'ATTEMPTED', chapterId: q.chapterId, timeTaken: 1,
                  questionNumber: i + 1, markedSolutions: [1], difficulty: q.difficulty, type: q.type,
                } });
                ans = sub.data;
              } catch (e) {
                if (/401|403/.test(String(e.message))) throw e;
                bank.errors.push({ step: 'submit-question', questionId: q.questionId, error: String(e.message || e) });
              }
              if (!seen.has(q.questionId)) {
                seen.add(q.questionId);
                if (bank.questions.length && bank.questions.length % 10 === 0) saveBankLocal(bank);
                const opts = ans && ans.options || [];
                const correctIdx = opts.map((o, idx) => (o && o.isCorrect ? idx : -1)).filter(x => x >= 0);
                const correctTexts = opts.filter(o => o && o.isCorrect).map(o => o.text);
                const sol = (ans && ans.solution) || [];
                bank.questions.push({
                  id: q.questionId,
                  text: q.plainQuestionText || q.content || '',
                  content: q.content || '',
                  options: (q.options || []).map(o => (typeof o === 'string' ? o : o.text)),
                  correctIdx, correctTexts,
                  type: q.typeTitle || null, typeId: q.type ?? null, difficulty: q.difficulty ?? null,
                  chapterId: q.chapterId || null, chapterName: q.chapterName || null,
                  subjectId: q.subjectId || null, subjectName: q.subjectName || null,
                  testId,
                  questionStatus: ans && ans.questionStatus || null,
                  correctAnswerPercentage: (ans && ans.correctAnswerPercentage) ?? null,
                  solutionText: sol.map(s => s.otherSolution).filter(Boolean).join('\n'),
                  videoUrl: (sol[0] && sol[0].videoSolution && sol[0].videoSolution.url) || '',
                });
              }
              await sleep(250);
            }
          }
          await sleep(400);
        }
      }
      bank.stoppedAt = new Date().toISOString();
      bank.counts = { subjects: bank.subjects.length, chapters: bank.subjects.reduce((n, s) => n + s.chapters.length, 0), questions: bank.questions.length, errors: bank.errors.length };
    } catch (e) {
      bank.stoppedAt = new Date().toISOString();
      bank.errors.push({ step: 'fatal', error: String(e.message || e) });
      bank.counts = { subjects: bank.subjects.length, chapters: bank.subjects.reduce((n, s) => n + s.chapters.length, 0), questions: bank.questions.length, errors: bank.errors.length };
      alert('Crawl stopped: ' + (e.message || e) + '\nPartial bank saved in memory — tap “⬇ Save bank”.');
    }
    window.__pwCrawlRunning = false;
    try { if (window.__pwWake) window.__pwWake.release(); } catch (e) {}
    saveBankLocal(bank);
    // Auto-download whatever was collected (partial or complete) — no extra tap.
    try { window.__pwSaveBank(); console.log('[pw-bank] downloaded', bank.questions.length, 'questions,', bank.errors.length, 'errors'); } catch (e) {}
    return bank;
  };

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
    const crawl = btn('⬇ Crawl bank', '#0f766e');
    const saveBank = btn('⬇ Save bank (0)', '#1d4ed8');
    const copy = btn('⧉ Copy page text', '#334155');
    save.onclick = () => { window.__pwSave(); save.textContent = '✓ Saved (' + R.calls.length + ' calls)'; };
    saveBank.onclick = () => window.__pwSaveBank();
    crawl.onclick = async () => {
      if (window.__pwCrawlRunning) { alert('Crawl already running — tap “⬇ Save bank” to save progress.'); return; }
      const tp = prompt('Tests per chapter (1-20, default 2):', '2');
      if (tp === null) return;
      const qp = prompt('Questions per test (1-50, default 10):', '10');
      if (qp === null) return;
      const so = prompt('Subject: 0 = all, 1 = Botany, 2 = Chemistry, 3 = Zoology, 4 = Physics (default 0):', '0');
      if (so === null) return;
      crawl.textContent = 'Crawling…';
      try {
        const bank = await window.__pwCrawl({ testsPerChapter: Number(tp) || 2, questionsPerTest: Number(qp) || 10, onlySubject: Number(so) || 0 });
        crawl.textContent = '✓ ' + (bank.questions ? bank.questions.length : 0) + ' questions';
        setTimeout(() => (crawl.textContent = '⬇ Crawl bank'), 4000);
      } catch (e) {
        crawl.textContent = '✗ ' + (e.message || e);
        setTimeout(() => (crawl.textContent = '⬇ Crawl bank'), 4000);
      }
    };
    copy.onclick = () => {
      const t = (document.body && document.body.innerText) || '';
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(
        () => { copy.textContent = '✓ Copied'; setTimeout(() => (copy.textContent = '⧉ Copy page text'), 1500); },
        () => { copy.textContent = '✗ Copy failed'; }
      );
    };
    bar.appendChild(crawl); bar.appendChild(saveBank); bar.appendChild(save); bar.appendChild(copy);
    (document.body || document.documentElement).appendChild(bar);
    setInterval(() => {
      if (!save.textContent.startsWith('✓')) save.textContent = '⬇ Save capture (' + R.calls.length + ')';
      const b = window.__pwBank;
      if (!saveBank.textContent.startsWith('✓')) saveBank.textContent = '⬇ Save bank (' + ((b && b.questions && b.questions.length) || 0) + ')';
    }, 1000);
  };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);

  // ---- one-click auto mode: append &epauto=1 to the practice URL ----
  // Clicks the site's own guest-access button (if the gate is showing), waits
  // for the practice page, then starts the crawl with defaults
  // (1 test x 10 questions per chapter, all subjects) and auto-downloads.
  const autoVal = new URLSearchParams(location.search).get('epauto');
  const AUTO_SUBJ = { botany: 1, chemistry: 2, zoology: 3, physics: 4 };
  if (autoVal) {
    const startAuto = async () => {
      try {
        for (let i = 0; i < 30; i++) { await sleep(1000); if (document.body && document.body.innerText.trim().length > 50) break; }
        const txt = () => (document.body ? document.body.innerText : '');
        if (/guest access/i.test(txt())) {
          const b = Array.from(document.querySelectorAll('button')).find(x => /guest access/i.test(x.innerText || ''));
          if (b) { console.log('[pw-auto] clicking guest access'); b.click(); }
        }
        for (let i = 0; i < 40; i++) { await sleep(1000); if (!/please enter your mobile number|sign in to access all batches/i.test(txt())) break; }
        await sleep(3000);
        if (window.__pwCrawlRunning) return;
        const only = AUTO_SUBJ[String(autoVal).toLowerCase()] || 0;
        console.log('[pw-auto] starting crawl (1 test x 10 questions, subject:', only || 'all', ')');
        await window.__pwCrawl({ testsPerChapter: 1, questionsPerTest: 10, onlySubject: only });
      } catch (e) { console.log('[pw-auto] failed:', e && e.message); }
    };
    setTimeout(startAuto, 1500);
  }
  console.log('EduPulse PW Practice Capture v1.2 ON. Load the infinite-practice page (batchId), let the questions appear, then: “⬇ Save capture” for raw API traffic, or “⬇ Crawl bank” to collect the practice bank from this session.');
})();