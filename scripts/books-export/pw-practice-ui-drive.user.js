// ==UserScript==
// @name         EduPulse PW Practice UI Drive
// @namespace    edupulse
// @version      2.0
// @description  Drives the pw.eduvibe.cc.cd infinite-practice UI (the app signs its own requests): guest access -> subject -> every chapter -> run tests, answering every question -> record the app's own responses. Auto-downloads the capture.
// @match        https://pw.eduvibe.cc.cd/*
// @run-at       document-start
// @grant        none
// ==/UserScript==

(function () {
  'use strict';
  if (window.__epPwDrive) return;
  window.__epPwDrive = true;

  const MAX = 4000000;
  const interesting = u => /penpencil|eduvibe|practice|question|api/i.test(String(u));
  const skip = u => /analytics\.google\.com|googletagmanager|facebook\.net|doubleclick|clarity\.ms|bing\.com/i.test(String(u));
  const R = { startedAt: new Date().toISOString(), page: location.href, calls: [], failedLoads: [] };

  const of = window.fetch.bind(window);
  window.fetch = async (...args) => {
    const r = await of(...args);
    try {
      const url = String((args[0] && args[0].url) || args[0]);
      if (interesting(url) && !skip(url)) {
        const ct = (r.headers && r.headers.get && r.headers.get('content-type')) || '';
        const entry = { via: 'fetch', url, method: (args[1] && args[1].method) || 'GET', status: r.status, contentType: ct };
        try { const b = args[1] && args[1].body; if (typeof b === 'string') entry.reqBody = b.slice(0, 20000); } catch (e) {}
        if (ct.includes('json') || ct.includes('text') || ct === '') {
          const t = await r.clone().text();
          entry.body = t.length > MAX ? t.slice(0, MAX) : t;
          if (t.length > MAX) entry.truncatedCharsBelow = t.length - MAX;
        } else { entry.body = null; entry.note = 'non-text response (not recorded)'; }
        R.calls.push(entry);
        console.log('[pw-drive REC]', r.status, url.slice(0, 140));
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
        }
      } catch (e) {}
    });
    return xs.apply(this, arguments);
  };

  window.__pwDriveRec = R;
  window.__pwDriveSave = () => {
    R.stoppedAt = new Date().toISOString();
    const blob = new Blob([JSON.stringify(R, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pw-infinite-practice-ui-capture.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('[pw-drive] saved capture —', R.calls.length, 'calls');
  };

  // ---- helpers ----
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const visible = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const txt = el => (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ');
  const all = () => Array.from(document.querySelectorAll('button, a, [role="button"], li, [tabindex]')).filter(e => visible(e) && txt(e));
  const esc = s => String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const bodyText = () => (document.body ? document.body.innerText || '' : '');
  function findByText(re, maxLen = 120) {
    return all().find(e => re.test(txt(e)) && txt(e).length <= maxLen);
  }
  function dumpDom() {
    const items = all().slice(0, 500).map(e => ({ tag: e.tagName, text: txt(e).slice(0, 90) }));
    const blob = new Blob([JSON.stringify({ at: new Date().toISOString(), url: location.href, items, bodyText: bodyText().slice(0, 4000) }, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pw-practice-dom-dump.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('[pw-drive] DOM dump saved:', items.length, 'clickable items');
  }
  window.__pwDriveDump = dumpDom;

  // ---- UI driver ----
  const log = (...a) => console.log('[pw-drive]', ...a);

  // answer every question in the current test: pick an option, then submit/next
  async function answerTest(maxQuestions = 60) {
    let answered = 0;
    for (let q = 0; q < maxQuestions; q++) {
      const btns = all();
      const next = btns.find(e => /^(submit|next|save|check|skip|continue|done)/i.test(txt(e)));
      if (!next) {
        if (/result|score|congrat|completed|finished|back to|practice again/i.test(bodyText())) { log('test finished after', answered, 'questions'); break; }
        await sleep(1200);
        const retry = all().find(e => /^(submit|next|save|check|skip|continue|done)/i.test(txt(e)));
        if (!retry) { log('no next button — dumping DOM'); dumpDom(); break; }
      }
      const btn = all().find(e => /^(submit|next|save|check|skip|continue|done)/i.test(txt(e)));
      const opts = all().filter(e => e !== btn && !/submit|next|save|check|skip|continue|done|back|home|logout|menu/i.test(txt(e)) && txt(e).length < 200);
      if (opts.length) { opts[0].click(); await sleep(350); }
      btn.click();
      answered++;
      await sleep(1400);
      if (/result|score|congrat|completed|finished|back to|practice again/i.test(bodyText())) { log('test finished after', answered, 'questions'); break; }
    }
    return answered;
  }

  async function backToChapters() {
    const back = all().find(e => /^(back|chapters|all chapters|←|home)/i.test(txt(e)));
    if (back) { back.click(); await sleep(1800); return true; }
    return false;
  }

  window.__pwDriveUI = async ({ subject = 'Botany', chapters = 'all', testsPerChapter = 5, maxQuestionsPerTest = 60 } = {}) => {
    if (window.__pwDriving) { alert('Already driving.'); return; }
    window.__pwDriving = true;
    try {
      for (let i = 0; i < 20; i++) { await sleep(1000); if (document.body && document.body.innerText.trim().length > 50) break; }
      if (/guest access|please enter your mobile number|welcome to pw/i.test(bodyText())) {
        const g = all().find(e => /guest access/i.test(txt(e)));
        if (g) { log('clicking guest access'); g.click(); }
        for (let i = 0; i < 30; i++) { await sleep(1000); if (!/please enter your mobile number|sign in to access all batches/i.test(bodyText())) break; }
      }
      await sleep(2500);
      const subj = all().find(e => new RegExp('^' + esc(subject) + '$', 'i').test(txt(e)));
      if (!subj) { log('subject not found; dumping DOM'); dumpDom(); return; }
      log('clicking subject:', subject);
      subj.click();
      await sleep(3000);

      // collect chapter-like items
      const chapterEls = all().filter(e => {
        const t = txt(e);
        return t.length > 3 && t.length < 80 && !/back|home|subject|botany|chemistry|zoology|physics|start|login|sign in|guest|menu|logout/i.test(t);
      });
      const seen = new Set();
      const chapterList = [];
      for (const e of chapterEls) { const t = txt(e); if (!seen.has(t)) { seen.add(t); chapterList.push(t); } }
      const todo = chapters === 'all' ? chapterList : chapterList.slice(0, Number(chapters) || 0);
      log('chapters found:', chapterList.length, '| driving:', todo.length, '×', testsPerChapter, 'tests');
      window.__pwDriveProgress = { total: todo.length, done: 0, tests: 0, questions: 0 };

      for (const chText of todo) {
        for (let t = 0; t < testsPerChapter; t++) {
          const ch = findByText(new RegExp('^' + esc(chText) + '$', 'i'), 80) || findByText(new RegExp(esc(chText), 'i'), 80);
          if (!ch) { log('chapter not found:', chText); break; }
          ch.click();
          await sleep(2800);
          const n = await answerTest(maxQuestionsPerTest);
          window.__pwDriveProgress.tests++; window.__pwDriveProgress.questions += n;
          log('chapter', chText.slice(0, 30), 'test', t + 1, '→', n, 'questions');
          await backToChapters();
          await sleep(1200);
        }
        window.__pwDriveProgress.done++;
        if (window.__pwDriveProgress.done % 2 === 0) window.__pwDriveSave();
      }
      log('done:', window.__pwDriveProgress, '| recorded calls =', R.calls.length);
      window.__pwDriveSave();
    } catch (e) { log('error:', e && e.message); }
    window.__pwDriving = false;
  };

  if (new URLSearchParams(location.search).get('epuidrive')) {
    const q = new URLSearchParams(location.search);
    setTimeout(() => window.__pwDriveUI({
      subject: q.get('epsubj') || 'Botany',
      chapters: q.get('epch') || 'all',
      testsPerChapter: Number(q.get('eptests')) || 5,
    }), 1500);
  }

  // floating buttons
  const btn = (label, bg) => { const b = document.createElement('button'); b.textContent = label; b.style.cssText = 'background:' + bg + ';color:#fff;border:0;border-radius:8px;padding:10px 12px;font:600 14px sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.35)'; return b; };
  const mount = () => {
    if (document.getElementById('ep-pw-drive')) return;
    const bar = document.createElement('div');
    bar.id = 'ep-pw-drive';
    bar.style.cssText = 'position:fixed;bottom:12px;right:12px;z-index:99999999;display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;max-width:92vw';
    const drive = btn('▶ Drive UI', '#7c3aed');
    const dump = btn('⬇ DOM dump', '#334155');
    const save = btn('⬇ Save capture', '#b45309');
    drive.onclick = async () => {
      const s = prompt('Subject (Botany default):', 'Botany'); if (s === null) return;
      const c = prompt('Chapters (number or "all", default all):', 'all'); if (c === null) return;
      const t = prompt('Tests per chapter (default 5):', '5'); if (t === null) return;
      drive.textContent = 'Driving…';
      await window.__pwDriveUI({ subject: s || 'Botany', chapters: c === 'all' ? 'all' : Number(c), testsPerChapter: Number(t) || 5 });
      drive.textContent = '▶ Drive UI';
    };
    dump.onclick = () => window.__pwDriveDump();
    save.onclick = () => window.__pwDriveSave();
    bar.appendChild(drive); bar.appendChild(dump); bar.appendChild(save);
    (document.body || document.documentElement).appendChild(bar);
  };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  console.log('[pw-drive] v2.0 UI driver ON. Tap ▶ Drive UI (subject, chapters = number or "all", tests per chapter) or open the practice URL with &epuidrive=1&epsubj=Botany&epch=all&eptests=5. It clicks the site\'s guest button, walks every chapter, runs tests and answers every question through the app\'s own UI (which signs its own requests), recording the app\'s responses.');
})();