// Pikachu Books export — run in DevTools Console while signed in on
// https://pikachu-books.vercel.app/ (see README.md in this folder).
// Walks catalog -> books -> chapters -> exercises (+ reader manifests)
// via the same /api/books?path=... endpoints the app uses, then downloads
// everything as pikachu-export.json. Raw payloads are preserved verbatim.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  async function apiRaw(base, path) {
    const res = await fetch(`${base}?path=${encodeURIComponent(path)}`, { credentials: 'same-origin' });
    const text = await res.text();
    let json = null; try { json = JSON.parse(text); } catch {}
    return { status: res.status, json, text: json ? undefined : text.slice(0, 500) };
  }
  const out = { exportedAt: new Date().toISOString(), source: 'pikachu-books.vercel.app', catalog: null, books: {}, errors: [] };

  // 0) sanity: catalog must load (401 = not signed in in this tab)
  const cat = await apiRaw('/api/books', 'books');
  out.catalog = cat.json || { status: cat.status, body: cat.text };
  if (cat.status !== 200) {
    out.errors.push({ step: 'catalog', status: cat.status, body: cat.text });
    console.error('Catalog failed with HTTP', cat.status, '- are you signed in on this tab? The (failed) export was still saved.');
    save(); return;
  }
  const books = cat.json.books || [];
  console.log('Books found:', books.length);

  for (const b of books) {
    const id = b.id;
    const rec = { catalogEntry: b, detail: null, chapters: null, readerManifest: null, exercises: {} };
    for (const [key, base, path] of [
      ['detail', '/api/books', `books/${id}`],
      ['chapters', '/api/books', `books/${id}/chapters`],
      ['readerManifest', '/api/reader-books', `books/${id}`],
    ]) {
      const r = await apiRaw(base, path);
      rec[key] = r.json || { status: r.status, body: r.text };
      if (r.status !== 200) out.errors.push({ book: id, step: key, status: r.status, body: r.text });
      await sleep(200);
    }
    const exIds = new Set();
    for (const ch of (rec.chapters?.chapters || [])) for (const ex of (ch.exercises || [])) if (ex && ex.id) exIds.add(ex.id);
    let done = 0;
    for (const exId of exIds) {
      const r = await apiRaw('/api/books', `exercises/${exId}`);
      rec.exercises[exId] = r.json || { status: r.status, body: r.text };
      if (r.status !== 200) out.errors.push({ book: id, exercise: exId, status: r.status, body: r.text });
      done++; await sleep(200);
      if (done % 10 === 0) console.log(`  book ${id}: ${done}/${exIds.size} exercises`);
    }
    out.books[id] = rec;
    console.log(`Book ${id} done (${done} exercises)`);
    await sleep(300);
  }
  save();

  function save() {
    const blob = new Blob([JSON.stringify(out, null, 1)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'pikachu-export.json'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    console.log('Saved pikachu-export.json · books:', Object.keys(out.books).length, '· errors:', out.errors.length);
  }
})();
