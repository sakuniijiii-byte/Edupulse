# Books sources — browser exports

Two companion sites will feed the EduPulse **Books** page. Both gate their
data (Pikachu: Google sign-in; EduVibe: Cloudflare bot wall on its API host),
so the data is captured from a signed-in/accessible browser session and
imported here. Nothing is scraped server-side.

## 1. Pikachu Books questions → `pikachu-export.json`

1. Open https://pikachu-books.vercel.app/ and **sign in with Google**.
2. Open DevTools Console (F12 → Console). If Chrome asks to allow pasting,
   type `allow pasting` first.
3. Paste the contents of [`pikachu-export.js`](./pikachu-export.js) and press Enter.
4. Let it run — it logs progress per book/exercise (a few minutes is normal).
   It downloads **`pikachu-export.json`** when done.
5. Upload that file here.

What it captures: the book catalog, per-book detail, per-book chapter lists
(with exercise ids), reader manifests, and the full payload of every
exercise (sections → questions). Failures are recorded under `errors`
instead of stopping the run.

## 2. EduVibe Books catalog → `eduvibe-capture.json`

1. Open https://books.eduvibe.cc.cd/ (no sign-in needed).
2. Open DevTools Console, paste [`eduvibe-recorder.js`](./eduvibe-recorder.js), Enter.
   You should see “EduVibe recorder ON”.
3. **Browse the site for ~1–2 minutes** so the recorder sees real calls:
   - change cohort filters (e.g. Class 11 + NEET) and/or run a search;
   - open any book to its details page;
   - open the reader for one chapter;
   - scroll / load more of the catalog if you can.
4. Back in the Console run: `__evSave()` — it downloads **`eduvibe-capture.json`**.
5. Upload that file here.

What it captures: every JSON/text response the app receives (URL, status,
body), which reveals the catalog endpoint, pagination parameters, book
detail shape, and the reader/PDF URL pattern. Non-text responses (PDFs,
images) are noted by URL only.

## After upload

The importer turns `eduvibe-capture.json` into `data/books-catalog.json`
(Books page library) and `pikachu-export.json` into Practice banks
(`data/<subject>-<chapter>-pikachu.json`), then the Books page links books
↔ chapters ↔ practice.
