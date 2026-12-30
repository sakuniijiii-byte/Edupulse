// Pikachu Books export — run in DevTools Console while signed in on
// https://pikachu-books.vercel.app/ (see README.md in this folder).
// FAST walk: 8 requests in flight, no artificial delays, per-request
// timeouts, exercises deduped across books, periodic safety saves.
// Downloads pikachu-export.json (final) and pikachu-export-partial.json
// snapshots during the run. Raw payloads are preserved verbatim.
(async () => {
  const CONC = 8;
  async function apiRaw(base, path) {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), 30000);
    try {
      const res = await fetch(`${base}?path=${encodeURIComponent(path)}`, { credentials: 'same-origin', signal: ctrl.signal });
      const text = await res.text();
      let json = null; try { json = JSON.parse(text); } catch {}
      return { status: res.status, json, text: json ? undefined : text.slice(0, 500) };
    } catch (e) {
      return { status: 0, json: null, text: 'ERR ' + (e && e.message || e) };
    } finally { clearTimeout(timer); }
  }
  async function pool(items, worker, onDone) {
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
  }
  const out = { exportedAt: new Date().toISOString(), source: 'pikachu-books.vercel.app', catalog: null, books: {}, errors: [] };
  function save(name) {
    const blob = new Blob([JSON.stringify(out, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }

  // 0) sanity: catalog must load (401 = not signed in in this tab)
  const cat = await apiRaw('/api/books', 'books');
  out.catalog = cat.json || { status: cat.status, body: cat.text };
  if (cat.status !== 200) {
    out.errors.push({ step: 'catalog', status: cat.status, body: cat.text });
    console.error('Catalog failed with HTTP', cat.status, '- are you signed in on this tab? The (failed) export was still saved.');
    save('pikachu-export.json'); return;
  }
  const books = cat.json.books || [];
  console.log('Books found:', books.length);
  books.forEach(b => { out.books[b.id] = { catalogEntry: b, detail: null, chapters: null, readerManifest: null, exercises: {} }; });

  // Phase 1 (parallel): detail + chapters + reader manifest per book
  await pool(books, async (bk) => {
    const rec = out.books[bk.id];
    for (const [key, base, path] of [
      ['detail', '/api/books', `books/${bk.id}`],
      ['chapters', '/api/books', `books/${bk.id}/chapters`],
      ['readerManifest', '/api/reader-books', `books/${bk.id}`],
    ]) {
      const r = await apiRaw(base, path);
      rec[key] = r.json || { status: r.status, body: r.text };
      if (r.status !== 200) out.errors.push({ book: bk.id, step: key, status: r.status, body: r.text });
    }
  }, (d, t) => console.log(`Phase 1 (book meta): ${d}/${t}`));

  // Phase 2 (parallel): every exercise once, shared across books
  const exBooks = {};
  for (const bk of books) {
    const rec = out.books[bk.id];
    for (const ch of (rec.chapters?.chapters || []))
      for (const ex of (ch.exercises || []))
        if (ex && ex.id) (exBooks[ex.id] = exBooks[ex.id] || []).push(bk.id);
  }
  const exIds = Object.keys(exBooks);
  console.log('Total unique exercises:', exIds.length);
  let lastSave = 0;
  await pool(exIds, async (exId) => {
    const r = await apiRaw('/api/books', `exercises/${exId}`);
    const val = r.json || { status: r.status, body: r.text };
    exBooks[exId].forEach(bid => { out.books[bid].exercises[exId] = val; });
    if (r.status !== 200) out.errors.push({ exercise: exId, status: r.status, body: r.text });
  }, (d, t) => {
    console.log(`Phase 2 (exercises): ${d}/${t}`);
    if (d - lastSave >= 150 && d < t) { lastSave = d; save('pikachu-export-partial.json'); console.log('Saved safety snapshot pikachu-export-partial.json'); }
  });

  save('pikachu-export.json');
  console.log('Saved pikachu-export.json · books:', Object.keys(out.books).length, '· exercises:', exIds.length, '· errors:', out.errors.length);
})();
