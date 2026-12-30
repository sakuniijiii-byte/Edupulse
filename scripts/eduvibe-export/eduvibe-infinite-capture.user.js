// ==UserScript==
// @name         Edupulse EduVibe Infinite Practice Capture
// @namespace    edupulse
// @version      1.0
// @description  Capture EduVibe (pw.eduvibe.cc.cd) Infinite Practice questions for this batch via the site's own guest session, and download them as JSON for import into Edupulse.
// @match        https://pw.eduvibe.cc.cd/infinite-practice*
// @match        https://infinite-practice.pw.eduvibe.cc.cd/*
// @grant        none
// @run-at       document-idle
// ==/UserScript==

(function () {
  'use strict';

  const API = 'https://api.penpencil.cc.cd';
  const MAX_ROUNDS_PER_CHAPTER = 15;
  const COUNT_PER_ROUND = 90;
  const DELAY_MS = 700;

  const params = new URLSearchParams(location.search);
  const batchId = params.get('batchId') || location.hash.match(/batchId=([^&]+)/)?.[1] || '';

  function findToken() {
    try {
      const direct = localStorage.getItem('TOKEN') || localStorage.getItem('token');
      if (direct) return direct;
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (!k) continue;
        const v = localStorage.getItem(k) || '';
        // JWT-looking value (three dot-separated base64url parts)
        if (/^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$/.test(v) && v.length > 80) return v;
      }
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (k && /token/i.test(k)) {
          const v = localStorage.getItem(k);
          if (v && v.length > 20) return v;
        }
      }
    } catch (e) { /* storage unavailable */ }
    return '';
  }

  function getFp() {
    try {
      let fp = localStorage.getItem('edupulse-ev-fp');
      if (!fp) {
        const bytes = new Uint8Array(32);
        crypto.getRandomValues(bytes);
        fp = Array.from(bytes, (b) => b.toString(16).padStart(2, '0')).join('');
        localStorage.setItem('edupulse-ev-fp', fp);
      }
      return fp;
    } catch (e) {
      return '0'.repeat(64);
    }
  }

  async function api(path, opts) {
    opts = opts || {};
    const headers = { 'Content-Type': 'application/json', 'x-device-fp': getFp() };
    const tok = findToken();
    if (tok) headers['Authorization'] = 'bearer ' + tok;
    const res = await fetch(API + path, {
      method: opts.method || 'GET',
      headers,
      credentials: 'include',
      body: opts.body !== undefined ? JSON.stringify(opts.body) : undefined,
    });
    const text = await res.text();
    let json = null;
    try { json = JSON.parse(text); } catch (e) { /* non-json */ }
    if (!res.ok) throw new Error(path + ' HTTP ' + res.status + ': ' + text.slice(0, 220));
    return json;
  }

  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const qid = (q) => String((q && (q._id || q.id)) || '');

  // ---- tiny UI panel ----
  const panel = document.createElement('div');
  panel.style.cssText = 'position:fixed;right:12px;bottom:12px;z-index:2147483647;background:#111827;color:#f9fafb;padding:12px 14px;border-radius:10px;font:13px/1.5 system-ui;max-width:340px;box-shadow:0 8px 30px rgba(0,0,0,.4)';
  panel.innerHTML = '<b>Edupulse capture</b> — EduVibe Infinite Practice<br>' +
    '<span id="ev-status">Click Guest Access (Bypass) above first, then Start.</span><br>' +
    '<button id="ev-start" style="margin-top:8px;padding:7px 12px;border:0;border-radius:8px;background:#4f46e5;color:#fff;cursor:pointer">Start capture</button>';
  document.body.appendChild(panel);
  const statusEl = panel.querySelector('#ev-status');
  const setStatus = (s) => { statusEl.textContent = s; };

  panel.querySelector('#ev-start').addEventListener('click', async () => {
    try {
      await run();
    } catch (e) {
      setStatus('Error: ' + e.message + ' (are you still on the guest/Bypass session?)');
      console.error(e);
    }
  });

  async function run() {
    if (!batchId) throw new Error('No batchId in URL. Open the infinite-practice link with ?batchId=... first.');
    if (!findToken()) throw new Error('No login token found. Click "Guest Access (Bypass)" first, wait for the page to load, then Start.');

    setStatus('Loading subjects…');
    const subjectsRes = await api('/infinite-practice/subjects?batchId=' + encodeURIComponent(batchId));
    const subjectsData = (subjectsRes && subjectsRes.data) || {};
    const subjects = subjectsData.subjects || [];
    const examCategory = subjectsData.examCategory || '';
    const exams = subjectsData.exams || [];
    if (!subjects.length) throw new Error('No subjects returned for this batch.');
    setStatus('Subjects: ' + subjects.map((s) => s.englishName || s.subjectId).join(', '));

    const out = {
      source: 'eduvibe-infinite-practice',
      batchId,
      examCategory,
      exams,
      exportedAt: new Date().toISOString(),
      subjects: subjectsData,
      chaptersBySubject: {},
      questionsByChapter: {}, // key: subjectId::chapterId -> {subjectId, chapterId, classId, chapterName, questions: []}
      meta: { rounds: {}, sampleSubmitQuestion: null, sampleSubmitTest: null, errors: [] },
    };

    for (const subj of subjects) {
      const subjectId = subj.subjectId;
      const subjectName = subj.englishName || subjectId;
      setStatus('Chapters for ' + subjectName + '…');
      const chRes = await api('/infinite-practice/chapters?batchId=' + encodeURIComponent(batchId) + '&subjectId=' + encodeURIComponent(subjectId));
      const chapters = (chRes && chRes.data) || [];
      out.chaptersBySubject[subjectId] = chRes;
      setStatus(subjectName + ': ' + chapters.length + ' chapters');

      for (const ch of chapters) {
        const chapterId = ch.chapterId;
        const classId = ch.classId || '';
        const chapterName = ch.englishName || ch.hindiName || chapterId;
        const key = subjectId + '::' + chapterId;
        const bucket = out.questionsByChapter[key] || {
          subjectId, subjectName, chapterId, classId, chapterName, questions: [],
        };
        const seen = new Set(bucket.questions.map(qid));
        out.questionsByChapter[key] = bucket;
        let emptyRounds = 0;

        for (let round = 1; round <= MAX_ROUNDS_PER_CHAPTER; round++) {
          setStatus(subjectName + ' › ' + chapterName + ' — round ' + round + ' (' + bucket.questions.length + ' saved)');
          let startRes;
          try {
            startRes = await api('/infinite-practice/start-test', {
              method: 'POST',
              body: {
                batchId,
                exams,
                examCategory,
                testMode: 'EXAM',
                questionsCount: COUNT_PER_ROUND,
                chapters: [{ chapterId, classId }],
                subject: subjectId,
                difficultyLevel: [1, 2, 3],
                isReattempt: false,
                language: 'English',
              },
            });
          } catch (e) {
            out.meta.errors.push(subjectName + '/' + chapterName + ' round ' + round + ': ' + e.message);
            break;
          }
          const data = (startRes && startRes.data) || {};
          const testId = data._id || data.id || '';
          const qs = data.questions || [];
          let added = 0;
          for (const q of qs) {
            const id = qid(q);
            if (id && !seen.has(id)) { seen.add(id); bucket.questions.push(q); added++; }
          }
          out.meta.rounds[key] = round;

          // One-time probes (shape discovery for the importer)
          if (testId && qs.length && !out.meta.sampleSubmitQuestion) {
            try {
              const first = qs[0];
              const opt = (first.options && first.options[0]) || {};
              const sub = await api('/infinite-practice/submit-question?testId=' + encodeURIComponent(testId), {
                method: 'POST',
                body: { qId: qid(first), questionId: qid(first), selectedOptionId: opt._id || opt.id || '', optionId: opt._id || opt.id || '' },
              });
              out.meta.sampleSubmitQuestion = sub;
            } catch (e) {
              out.meta.sampleSubmitQuestion = { error: e.message };
            }
          }
          if (testId && !out.meta.sampleSubmitTest) {
            try {
              out.meta.sampleSubmitTest = await api('/infinite-practice/submit-test', { method: 'POST', body: { testId } });
            } catch (e) {
              out.meta.sampleSubmitTest = { error: e.message };
            }
          }

          if (added === 0) { emptyRounds++; if (emptyRounds >= 2) break; } else { emptyRounds = 0; }
          if (qs.length === 0) break;
          await sleep(DELAY_MS);
        }
        await sleep(DELAY_MS);
      }
    }

    const total = Object.values(out.questionsByChapter).reduce((n, b) => n + b.questions.length, 0);
    setStatus('Done — ' + total + ' questions. Downloading JSON…');
    const blob = new Blob([JSON.stringify(out)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'eduvibe-infinite-' + batchId + '.json';
    document.body.appendChild(a);
    a.click();
    a.remove();
    setStatus('Done — ' + total + ' questions downloaded. Upload that file to Edupulse chat.');
  }
})();
