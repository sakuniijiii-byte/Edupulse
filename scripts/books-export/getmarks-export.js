// MARKS (web.getmarks.app) export — run in DevTools Console while signed in
// on https://web.getmarks.app/ (see scripts/books-export/README.md §3).
//
// Walks the known endpoints from docs/getmarks-books-questions-endpoints.md:
//   GET /api/v4/neet/books                          → Must-Do Digital Books list
//   GET /api/v4/neet/books/{bookId}/subjects        → subjects per book
//   GET /api/v1/tbs/dashboard/details               → Textbook Solutions sections
//   GET /api/v1/tbs/dashboard/last-seen-books
//   GET /api/v1|v2/cpyqb/exams/{examId}/subjects    → subjects + chapter ids
//   GET /api/v3/cpyqb/chapters/{chapterId}/questions?limit=300&offset=N
//
// Token: read from localStorage/sessionStorage (any JWT-shaped string) or
// pasted via prompt. It is never written to the downloaded file.
// Downloads getmarks-export.json (and getmarks-export-partial.json every
// 100 chapters). The Authorization header VALUE is never persisted.
(async () => {
  const JWT_RE = /eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}/;
  // The JSON API is NOT on web.getmarks.app (that host 404s /api/*);
  // the SPA calls this host cross-origin (live recon 2026-12-31, §6b of the endpoints doc).
  const API = 'https://production.getmarks.app';
  const CANDIDATE_EXAMS = ['615f0e999476412f48314daf', '61a8a124e8ce0dc8a5c62d2c', '616059730283de43c87e3e22'];
  const CONC = 6, MAX_CHAPTERS = 400, MAX_PAGES = 10;
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  function findToken() {
    for (const store of [localStorage, sessionStorage]) {
      try {
        for (let i = 0; i < store.length; i++) {
          const v = store.getItem(store.key(i)) || '';
          const m = v.match(JWT_RE);
          if (m) return m[0];
        }
      } catch (e) {}
    }
    return null;
  }
  function save(name) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(EXPORT, null, 1)], { type: 'application/json' }));
    a.download = name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }
  async function api(path, token, opts) {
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
        let j = null; try { j = JSON.parse(t); } catch (e) {}
        last = { s: r.status, j, t: j ? undefined : t.slice(0, 500) };
      } catch (e) {
        last = { s: 0, j: null, t: 'ERR ' + (e && e.name === 'AbortError' ? 'timeout' : ((e && e.message) || e)) };
      } finally { clearTimeout(timer); }
      const retryable = last.s === 0 || last.s === 429 || (last.s >= 500 && last.s <= 504);
      if (!retryable || attempt === 2) return last;
      await sleep(400 * Math.pow(2, attempt) + Math.floor(Math.random() * 250));
    }
    return last;
  }

  let token = findToken(), tokenSource = 'localStorage/sessionStorage';
  if (!token) {
    token = prompt('MARKS token not found in storage. Paste your bearer token (DevTools → Network → any /api/* → Authorization, after "Bearer "):');
    tokenSource = 'prompt';
  }
  if (!token) { console.error('No token — export cancelled.'); return; }

  const EXPORT = {
    exportedAt: new Date().toISOString(),
    source: 'web.getmarks.app',
    tokenSource,
    books: null, bookSubjects: {}, tbs: {}, cpyqb: { exams: {}, chapters: {} }, errors: [],
  };
  const note = (step, r) => { if (r.s !== 200) EXPORT.errors.push({ step, status: r.s, body: r.t || (r.j ? JSON.stringify(r.j).slice(0, 500) : undefined) }); };

  // 1) books list
  const b0 = await api(API + '/api/v4/neet/books', token);
  EXPORT.books = b0.j || { status: b0.s, body: b0.t };
  note('v4-neet-books', b0);
  if (b0.s !== 200) {
    console.error('Books list failed with HTTP', b0.s, '- are you signed in on this tab? The (failed) export was still saved.');
    save('getmarks-export.json'); return;
  }
  const books = (b0.j && b0.j.data && b0.j.data.books) || [];
  console.log('Books found:', books.length);

  // 2) subjects per book
  let bi = 0;
  for (const bk of books) {
    bi++;
    const r = await api(API + '/api/v4/neet/books/' + encodeURIComponent(bk._id) + '/subjects', token);
    EXPORT.bookSubjects[bk._id] = r.j || { status: r.s, body: r.t };
    if (r.s !== 200) EXPORT.errors.push({ step: 'book-subjects', book: bk._id, status: r.s, body: r.t });
    if (bi % 10 === 0) console.log('Book subjects:', bi + '/' + books.length);
  }

  // 3) textbook dashboards
  EXPORT.tbs.details = (await api(API + '/api/v1/tbs/dashboard/details', token)).j || null;
  EXPORT.tbs.lastSeen = (await api(API + '/api/v1/tbs/dashboard/last-seen-books', token)).j || null;

  // 4) cpyqb exams → subjects → chapters
  const chapterJobs = [], seen = new Set();
  for (const examId of CANDIDATE_EXAMS) {
    let res = await api(API + '/api/v1/cpyqb/exams/' + encodeURIComponent(examId) + '/subjects', token);
    let via = 'v1';
    if (res.s !== 200) { res = await api(API + '/api/v2/cpyqb/exams/' + encodeURIComponent(examId) + '/subjects', token); via = 'v2'; }
    EXPORT.cpyqb.exams[examId] = { via, ...(res.j ? { data: res.j } : { status: res.s, body: res.t }) };
    if (res.s !== 200) { EXPORT.errors.push({ step: 'cpyqb-exam-subjects', exam: examId, via, status: res.s, body: res.t }); continue; }
    const subjects = (res.j && res.j.data && res.j.data.subjects) || [];
    for (const sub of subjects) {
      for (const cid of (sub.chapters || [])) {
        if (seen.has(cid)) continue;
        seen.add(cid);
        chapterJobs.push({
          exam: examId,
          subject: sub.subjectId && sub.subjectId._id ? sub.subjectId._id : sub._id,
          subjectTitle: sub.subjectId && sub.subjectId.title ? sub.subjectId.title : sub.title,
          chapterId: cid,
        });
      }
    }
  }
  const jobs = chapterJobs.slice(0, MAX_CHAPTERS);
  if (chapterJobs.length > jobs.length) EXPORT.errors.push({ step: 'cap', skipped: chapterJobs.length - jobs.length });
  console.log('Chapters to fetch:', jobs.length);

  // 5) chapterwise questions (paginated, pooled)
  let idx = 0, done = 0, lastSnap = 0;
  const runners = [];
  for (let w = 0; w < Math.max(1, Math.min(CONC, jobs.length)); w++) {
    runners.push((async () => {
      while (idx < jobs.length) {
        const job = jobs[idx++];
        const pages = [];
        let offset = 0, count = null, filters = null;
        for (let p = 0; p < MAX_PAGES; p++) {
          const r = await api(API + '/api/v3/cpyqb/chapters/' + encodeURIComponent(job.chapterId) + '/questions?limit=300&offset=' + offset, token);
          if (r.s !== 200) { EXPORT.errors.push({ step: 'chapter-questions', chapter: job.chapterId, status: r.s, body: r.t }); break; }
          const d = r.j || {};
          if (count == null) { count = d.count; filters = d.filters; }
          const items = d.data || [];
          pages.push(...items);
          if (!items.length || (typeof count === 'number' && pages.length >= count)) break;
          offset += 300;
        }
        EXPORT.cpyqb.chapters[job.chapterId] = { exam: job.exam, subject: job.subject, subjectTitle: job.subjectTitle, count, filters, questions: pages };
        done++;
        if (done % 10 === 0 || done === jobs.length) console.log('Chapter questions:', done + '/' + jobs.length);
        if (done - lastSnap >= 100 && done < jobs.length) { lastSnap = done; save('getmarks-export-partial.json'); console.log('Saved safety snapshot getmarks-export-partial.json'); }
      }
    })());
  }
  await Promise.all(runners);

  EXPORT.stats = {
    books: books.length,
    bookSubjects: Object.keys(EXPORT.bookSubjects).length,
    exams: Object.keys(EXPORT.cpyqb.exams).length,
    chapters: Object.keys(EXPORT.cpyqb.chapters).length,
    questions: Object.values(EXPORT.cpyqb.chapters).reduce((n, c) => n + ((c && c.questions && c.questions.length) || 0), 0),
    errors: EXPORT.errors.length,
  };
  save('getmarks-export.json');
  console.log('Saved getmarks-export.json', EXPORT.stats);
})();