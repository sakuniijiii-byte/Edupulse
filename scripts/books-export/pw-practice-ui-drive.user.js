// ==UserScript==
// @name         EduPulse PW Practice UI Drive
// @namespace    edupulse
// @version      1.0
// @description  Drives the pw.eduvibe.cc.cd infinite-practice UI (the app signs its own requests) and records the app's own responses: guest access -> subject -> chapter -> answer questions -> next chapter. Auto-downloads the capture.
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
  function findByText(re, exact = false) {
    return all().find(e => {
      const t = txt(e);
      return exact ? re.test(t) && t.length < 80 : re.test(t) && t.length < 120;
    });
  }
  function dumpDom() {
    const items = all().slice(0, 400).map(e => ({ tag: e.tagName, text: txt(e).slice(0, 90) }));
    const bodyText = (document.body ? document.body.innerText : '').slice(0, 4000);
    const blob = new Blob([JSON.stringify({ at: new Date().toISOString(), url: location.href, items, bodyText }, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pw-practice-dom-dump.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('[pw-drive] DOM dump saved:', items.length, 'clickable items');
  }
  window.__pwDriveDump = dumpDom;

  // ---- UI driver ----
  window.__pwDriveUI = async ({ subject = 'Botany', chapters = 3, maxQuestionsPerTest = 10 } = {}) => {
    if (window.__pwDriving) { alert('Already driving.'); return; }
    window.__pwDriving = true;
    const log = (...a) => console.log('[pw-drive]', ...a);
    try {
      for (let i = 0; i < 20; i++) { await sleep(1000); if (document.body && document.body.innerText.trim().length > 50) break; }
      const gate = /guest access|please enter your mobile number|welcome to pw/i.test(document.body.innerText || '');
      if (gate) {
        const g = all().find(e => /guest access/i.test(txt(e)));
        if (g) { log('clicking guest access'); g.click(); }
        for (let i = 0; i < 30; i++) { await sleep(1000); if (!/please enter your mobile number|sign in to access all batches/i.test(document.body.innerText || '')) break; }
      }
      await sleep(3000);
      const subj = all().find(e => new RegExp(subject, 'i').test(txt(e)) && txt(e).length < 40);
      if (!subj) { log('subject not found; dumping DOM'); dumpDom(); return; }
      log('clicking subject:', subject);
      subj.click();
      await sleep(3000);
      // chapter list: pick the first N clickable items that look like chapters (not subject/back/nav)
      let picked = 0;
      for (let attempt = 0; attempt < 200 && picked < chapters; attempt++) {
        const cands = all().filter(e => {
          const t = txt(e);
          return t.length > 3 && t.length < 80 && !/back|home|subject|botany|chemistry|zoology|physics|start|login|sign in/i.test(t);
        });
        const ch = cands.find(e => !e.__epPicked);
        if (!ch) { await sleep(1000); continue; }
        ch.__epPicked = true;
        log('clicking chapter:', txt(ch).slice(0, 60));
        ch.click();
        await sleep(3000);
        // answer up to maxQuestionsPerTest questions: click first option, then submit/next
        for (let q = 0; q < maxQuestionsPerTest; q++) {
          const btns = all();
          const next = btns.find(e => /^(submit|next|save|check|skip)/i.test(txt(e)));
          const opts = btns.filter(e => /^(a|b|c|d|1|2|3|4)[\.\)]?/i.test(txt(e)) || txt(e).length > 10);
          if (!next) { log('no submit/next button found; dumping DOM'); dumpDom(); break; }
          const opt = opts.find(e => e !== next && !/submit|next|save|check|skip|back/i.test(txt(e)));
          if (opt) { opt.click(); await sleep(400); }
          next.click();
          await sleep(1500);
          const t = document.body.innerText || '';
          if (/result|score|completed|finished|back to/i.test(t)) { log('test finished'); break; }
        }
        picked++;
        await sleep(1500);
      }
      log('done: chapters driven =', picked, '| recorded calls =', R.calls.length);
      window.__pwDriveSave();
    } catch (e) { log('error:', e && e.message); }
    window.__pwDriving = false;
  };

  // auto start with &epuidrive=1
  if (new URLSearchParams(location.search).get('epuidrive')) {
    setTimeout(() => window.__pwDriveUI({ subject: new URLSearchParams(location.search).get('epsubj') || 'Botany', chapters: Number(new URLSearchParams(location.search).get('epch')) || 3 }), 1500);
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
      const n = prompt('Chapters to drive (default 3):', '3'); if (n === null) return;
      drive.textContent = 'Driving…';
      await window.__pwDriveUI({ subject: s || 'Botany', chapters: Number(n) || 3 });
      drive.textContent = '▶ Drive UI';
    };
    dump.onclick = () => window.__pwDriveDump();
    save.onclick = () => window.__pwDriveSave();
    bar.appendChild(drive); bar.appendChild(dump); bar.appendChild(save);
    (document.body || document.documentElement).appendChild(bar);
  };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  console.log('[pw-drive] UI driver ON. Tap ▶ Drive UI (or open the practice URL with &epuidrive=1). It clicks the site\'s guest button, picks a subject/chapter, answers questions via the app\'s own UI (which signs its own requests), and records the app\'s responses.');
})();