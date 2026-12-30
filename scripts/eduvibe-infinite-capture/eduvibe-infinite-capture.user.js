// ==UserScript==
// @name         EduVibe Infinite Practice capture (EduPulse)
// @namespace    edupulse
// @version      1.1
// @description  Records pw.eduvibe.cc.cd Infinite Practice API traffic and auto-collects a chapter's questions (+ answers/solutions) into eduvibe-infinite-capture.json for the EduPulse importer.
// @match        https://pw.eduvibe.cc.cd/*
// @run-at       document-idle
// @grant        none
// ==/UserScript==
/* eslint-disable no-undef */
// Buttons (bottom-right):
//   ⬇ Auto-collect chapter — reads batchId/epsubj/epch from the page URL, then
//     subjects → chapters → start-test (up to 90 questions) → submit-test →
//     test-solution, recording every payload. Tap repeatedly to accumulate
//     more sets (importer deduplicates by questionId).
//   🔑 Copy TOKEN — copies the signed-in session JWT (localStorage.TOKEN) for
//     the EDUVIBE_TOKEN GitHub secret (Android-friendly, no devtools needed).
//   ⬇ Save capture — downloads eduvibe-infinite-capture.json.
// Passive recording covers anything you do manually in the UI as well.
(() => {
  if (window.__evRec) { return; }

  // ---------------- passive recorder (same core as the console version) ----
  const rec = { kind: 'eduvibe-infinite-capture', startedAt: new Date().toISOString(), pageUrl: location.href, calls: [] };
  const MAX_ENTRY = 6e6, MAX_CALLS = 8000;
  const WANT_URL = /penpencil|eduvibe|infinitepractice|\/api\//i;
  const HEADER_KEYS = ['authorization', 'client-id', 'client-type', 'client-version', 'clientv', 'content-type', 'x-requested-with', 'token'];
  const push = e => { try { if (rec.calls.length < MAX_CALLS) rec.calls.push(e); } catch (_) {} status(); };
  const reqHeaders = headers => {
    const out = {};
    try {
      if (!headers) return out;
      const iter = typeof headers.forEach === 'function' ? headers : new Headers(headers);
      iter.forEach((v, k) => { if (HEADER_KEYS.includes(k.toLowerCase()) || k.toLowerCase().startsWith('x-')) out[k] = String(v).slice(0, 400); });
    } catch (_) {}
    return out;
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
          if (method === 'POST') { const init = args[1] || {}; entry.reqBody = typeof init.body === 'string' ? init.body : null; }
        }
        const ct = entry.contentType;
        if ((ct.includes('json') || ct.includes('text')) && (want || ct.includes('json'))) {
          const t = await r.clone().text();
          entry.body = t.length > MAX_ENTRY ? t.slice(0, MAX_ENTRY) : t;
        }
        push(entry);
      }
    } catch (_) { /* never break the app */ }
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
          HEADER_KEYS.forEach(k => { try { const v = this.getRequestHeader(k); if (v) entry.reqHeaders[k] = String(v).slice(0, 400); } catch (_) {} });
          if (typeof body === 'string') entry.reqBody = body.slice(0, MAX_ENTRY);
        }
        const ct = entry.contentType || '';
        if (typeof this.responseText === 'string' && (want || ct.includes('json'))) entry.body = this.responseText.slice(0, MAX_ENTRY);
        push(entry);
      } catch (_) {}
    });
    return xs.apply(this, arguments);
  };
  window.__evRec = rec;

  // ---------------- UI ------------------------------------------------------
  const panel = document.createElement('div');
  panel.style.cssText = 'position:fixed;right:10px;bottom:10px;z-index:2147483647;display:flex;flex-direction:column;gap:6px;align-items:flex-end;font:600 12px/1.4 system-ui,sans-serif';
  const mkBtn = (label, bg, fn) => {
    const b = document.createElement('button');
    b.textContent = label;
    b.style.cssText = `cursor:pointer;border:0;border-radius:10px;padding:9px 12px;color:#fff;background:${bg};box-shadow:0 4px 12px rgba(0,0,0,.35);font:inherit`;
    b.onclick = () => { try { fn(b); } catch (e) { setStat('Error: ' + e.message); } };
    return b;
  };
  const stat = document.createElement('div');
  stat.style.cssText = 'background:rgba(17,24,39,.92);color:#5eead4;border-radius:10px;padding:7px 10px;max-width:300px;text-align:right';
  const setStat = t => { stat.textContent = t; };
  const status = () => setStat(`⦿ ${rec.calls.length} API calls · ${countQuestions()} questions captured`);
  const collectBtn = mkBtn('⬇ Auto-collect chapter', '#0d9488', autoCollect);
  const saveBtn = mkBtn('⬇ Save capture', '#b45309', () => save());
  const tokenBtn = mkBtn('🔑 Copy TOKEN', '#1d4ed8', copyToken);
  panel.append(stat, tokenBtn, collectBtn, saveBtn);
  const mount = () => (document.body || document.documentElement).appendChild(panel);
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);

  async function copyToken() {
    let t = null;
    try { t = localStorage.getItem('TOKEN') || null; } catch (_) {}
    if (!t) { setStat('No localStorage.TOKEN — are you signed in?'); return; }
    let ok = false;
    try { await navigator.clipboard.writeText(t); ok = true; } catch (_) {}
    if (!ok) { prompt('Long-press below and Copy:', t); ok = true; }
    setStat(ok ? `TOKEN copied (${t.length} chars, starts ${t.slice(0, 8)}…) — paste it into the GitHub secret EDUVIBE_TOKEN` : 'Copy failed');
  }

  function countQuestions() {
    const ids = new Set();
    rec.calls.forEach(c => {
      if (!/infinitePractice\/v2\/start-test/.test(c.url) || c.method !== 'POST') return;
      try { const j = JSON.parse(c.body || 'null'); (j?.data?.questions || []).forEach(q => q.questionId && ids.add(q.questionId)); } catch (_) {}
    });
    return ids.size;
  }
  function save() {
    rec.stoppedAt = new Date().toISOString();
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(rec, null, 1)], { type: 'application/json' }));
    a.download = 'eduvibe-infinite-capture.json';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    setStat(`Saved eduvibe-infinite-capture.json (${rec.calls.length} calls, ${countQuestions()} questions)`);
  }

  // ---------------- auto-collect --------------------------------------------
  const DEFAULT_HEADERS = { 'client-id': '5eb393ee95fab7468a79d189', 'client-type': 'WEB', 'client-version': '300' };
  const EXAM_CATEGORY = 'vckzned6mqjlkub8wsfh605rp';
  const EXAM_FALLBACK = '7d5erv0sihqah96p8noqgbxkp';
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  function observedApiOrigin() {
    for (let i = rec.calls.length - 1; i >= 0; i--) {
      const m = /^https:\/\/api\.([a-z.]+)\//i.exec(rec.calls[i].url || '');
      if (m && /penpencil|eduvibe/.test(m[0])) return new URL(rec.calls[i].url).origin;
    }
    return null;
  }
  function observedHeaders() {
    for (let i = rec.calls.length - 1; i >= 0; i--) {
      const h = rec.calls[i].reqHeaders;
      if (h && (h.authorization || h['client-id'])) return { ...h };
    }
    return null;
  }
  function baseCandidates() {
    const list = [];
    const seen = observedApiOrigin();
    if (seen) list.push(seen);
    list.push('https://api.penpencil.cc.cd', 'https://api.penpencil.co');
    return [...new Set(list)];
  }
  function headersFor(json) {
    return { ...DEFAULT_HEADERS, ...(observedHeaders() || {}), ...(json ? { 'content-type': 'application/json' } : {}) };
  }
  async function apiTry(path, init, parseJson = true) {
    for (const base of baseCandidates()) {
      try {
        const r = await fetch(base + path, init);
        const text = await r.text();
        let j = null;
        if (parseJson) { try { j = JSON.parse(text); } catch (_) {} }
        if (r.ok) return { ok: true, json: j, status: r.status, base };
        if (j) return { ok: false, json: j, status: r.status, base, text };
      } catch (e) { /* try next base */ }
    }
    return { ok: false, status: 0, text: 'all API bases failed' };
  }

  async function autoCollect(btn) {
    setStat('Starting…');
    const q = new URLSearchParams(location.search);
    const batchId = q.get('batchId');
    if (!batchId) { setStat('Open the infinite-practice deep link (?batchId=…&epsubj=…&epch=…) first.'); return; }
    const subjName = (q.get('epsubj') || '').trim();
    const epch = Number(q.get('epch') || 0);

    setStat('Loading subjects…');
    const sub = await apiTry(`/v3/batches/${batchId}/infinitePractice/subjects`, { headers: headersFor(false) });
    if (!sub.ok || !sub.json?.data?.subjects?.length) { setStat('Subjects call failed — browse the practice page once (so the recorder sees a real subjects call), then retry. ' + (sub.text || '')); return; }
    const subjects = sub.json.data.subjects;
    let subject = subjects.find(s => (s.englishName || '').toLowerCase() === subjName.toLowerCase())
      || subjects.find(s => /botany|zoology|biolog/i.test(s.englishName || ''))
      || subjects[0];
    setStat(`Subject: ${subject.englishName}. Loading chapters…`);

    const chp = await apiTry(`/v3/batches/${batchId}/infinitePractice/chapters?subjectId=${encodeURIComponent(subject.subjectId)}`, { headers: headersFor(false) });
    if (!chp.ok || !Array.isArray(chp.json?.data) || !chp.json.data.length) { setStat('Chapters call failed. ' + (chp.text || '')); return; }
    const chapters = chp.json.data;
    let chapter = epch && chapters[epch - 1];
    if (!chapter) chapter = chapters[0];
    const total = Number(chapter.questionCount) || 90;
    const want = Math.max(5, Math.min(total, 90));
    setStat(`Chapter: ${chapter.englishName} (${total} questions on EduVibe). Starting set of up to ${want}…`);

    const chapterReq = [{ chapterId: chapter.chapterId, classId: chapter.classId }];
    const variants = [
      { exams: [], examCategory: EXAM_CATEGORY, testMode: 'PRACTICE' },
      { exams: [], examCategory: EXAM_CATEGORY, testMode: 'EXAM' },
      { exams: [EXAM_FALLBACK], examCategory: EXAM_CATEGORY, testMode: 'PRACTICE' },
      { exams: [EXAM_FALLBACK], examCategory: EXAM_CATEGORY, testMode: 'EXAM' },
    ];
    let data = null, usedReq = null, lastErr = '';
    for (const v of variants) {
      const req = {
        ...v,
        questionsCount: want,
        chapters: chapterReq,
        subject: subject.subjectId,
        difficultyLevel: [1, 2, 3],
        isReattempt: false,
        language: 'English',
      };
      const res = await apiTry(`/v3/test-service/${batchId}/infinitePractice/v2/start-test`, {
        method: 'POST', headers: headersFor(true), body: JSON.stringify(req),
      });
      if (res.ok && res.json?.data?.questions?.length) { data = res.json.data; usedReq = req; break; }
      lastErr = (res.json && (res.json.error?.message || res.json.message)) || res.text || `HTTP ${res.status}`;
      await sleep(250);
    }
    if (!data) { setStat('start-test failed: ' + lastErr + ' — do ONE manual set in the UI instead, then tap Save.'); return; }
    setStat(`Got ${data.questions.length} questions. Submitting for solutions…`);

    const testId = data._id;
    const questionsResponse = data.questions.map((x, i) => ({
      questionId: x.questionId, status: 'SKIPPED', chapterId: x.chapterId || chapter.chapterId,
      timeTaken: 3, questionNumber: i + 1, markedSolutions: [], difficulty: x.difficulty, type: x.type,
    }));
    const subRes = await apiTry(`/v3/test-service/${testId}/infinitePractice/submit-test`, {
      method: 'POST', headers: headersFor(true), body: JSON.stringify({ questionsResponse }),
    });
    let solutionRows = subRes.json?.data?.questionsResponses || [];
    if (!solutionRows.length) {
      const solRes = await apiTry(`/v3/test-service/${testId}/infinitePractice/test-solution`, { headers: headersFor(false) });
      solutionRows = solRes.json?.data?.questionsResponses || [];
    }
    if (!solutionRows.length) {
      setStat('Solutions not returned in bulk — trying per-question submit…');
      let i = 0;
      for (const x of data.questions) {
        i++;
        await apiTry(`/v3/test-service/${testId}/infinitePractice/submit-question`, {
          method: 'POST', headers: headersFor(true), body: JSON.stringify({
            questionId: x.questionId, status: 'ATTEMPTED', chapterId: x.chapterId || chapter.chapterId,
            timeTaken: 8, questionNumber: i, markedSolutions: [0], difficulty: x.difficulty, type: x.type,
          }),
        });
        await sleep(120);
      }
    }
    const withAnswers = countQuestions() ? solutionRows.length : 0;
    setStat(`Captured set: ${data.questions.length} questions (${usedReq ? usedReq.testMode : '?'}) · ${solutionRows.length} solutions. Tap again for another set, then Save.`);
    void withAnswers; void btn;
  }
})();
