// Download EduVibe book covers (static.pw.live) and self-host them as
// small JPEGs in images/books/<bookId>.jpg (max width 320, quality 72).
// Runs in GitHub Actions (.github/workflows/books-covers.yml) because the
// sandbox cannot reach static.pw.live. build-books-catalog.mjs then points
// coverImage at the local file when it exists.
import fs from 'node:fs';
import sharp from 'sharp';

const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';
const cat = JSON.parse(fs.readFileSync('data/books-catalog.json', 'utf8'));
fs.mkdirSync('images/books', { recursive: true });

const CONC = 6;
async function pool(items, worker) {
  let idx = 0;
  const runners = [];
  const n = Math.max(1, Math.min(CONC, items.length || 1));
  for (let w = 0; w < n; w++) runners.push((async () => {
    while (idx < items.length) { const cur = items[idx++]; await worker(cur); }
  })());
  await Promise.all(runners);
}

let ok = 0, skipped = 0;
const failed = [];
const todo = cat.books.filter(b => b.coverImage);
console.log('covers to process:', todo.length);

await pool(todo, async (b) => {
  const dest = `images/books/${b.id}.jpg`;
  if (fs.existsSync(dest)) { skipped++; return; }
  let lastErr = null;
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      const r = await fetch(b.coverImage, {
        headers: { 'User-Agent': UA, 'Referer': 'https://books.eduvibe.cc.cd/', 'Accept': 'image/avif,image/webp,image/*,*/*;q=0.8' },
        signal: AbortSignal.timeout(30000),
      });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const buf = Buffer.from(await r.arrayBuffer());
      await sharp(buf).resize({ width: 320, withoutEnlargement: true }).jpeg({ quality: 72 }).toFile(dest);
      ok++;
      lastErr = null;
      break;
    } catch (e) { lastErr = e; }
  }
  if (lastErr) failed.push({ id: b.id, url: b.coverImage, error: String(lastErr && lastErr.message || lastErr) });
});

const status = { at: new Date().toISOString(), total: todo.length, ok, skipped, failed: failed.length, failures: failed };
fs.writeFileSync('images/books/_status.json', JSON.stringify(status, null, 1));
console.log('DONE ok:', ok, 'skipped:', skipped, 'failed:', failed.length);
for (const f of failed.slice(0, 10)) console.log(' FAIL', f.id, f.error);
