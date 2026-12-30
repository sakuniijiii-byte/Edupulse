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

## Android (no DevTools console) — use the bookmarklets

Same captures, via tap-to-run `javascript:` bookmarks in Android Chrome:

| File | Bookmark name | Purpose |
|---|---|---|
| [`pikachu-bookmarklet.txt`](./pikachu-bookmarklet.txt) | `PK Export` | Full Pikachu walk + download (one tap) |
| [`eduvibe-recorder-bookmarklet.txt`](./eduvibe-recorder-bookmarklet.txt) | `EV Rec` | Start EduVibe recording |
| [`eduvibe-save-bookmarklet.txt`](./eduvibe-save-bookmarklet.txt) | `EV Save` | Stop + download `eduvibe-capture.json` |

Create each bookmark once: copy the file's single line → Chrome menu ⋮ →
**Bookmarks** → ⋮ → **Add new bookmark** → Name as above → URL field: paste →
**Save**. Run by opening the target site, then ⋮ → **Bookmarks** → tap the
bookmarklet (it executes in the current page).

- **Pikachu:** sign in with Google first, then tap **PK Export** and wait for
  the “Saved pikachu-export.json” alert (keep the tab in front; can take a
  few minutes for large libraries).
- **EduVibe:** tap **EV Rec** (alert “recorder ON”), browse (cohort filter,
  open a book, open the reader, scroll), then tap **EV Save**.

If tapping a bookmarklet does nothing on your device, say so — there's a
Termux-based fallback for the EduVibe catalog.

Notes:

- Bookmarklets only run when tapped **while on the target site's tab**
  (⋮ → Bookmarks → tap). Tapping them from the Bookmarks page does nothing.
- [`pikachu-bookmarklet-v2.txt`](./pikachu-bookmarklet-v2.txt) replaces v1:
  it shows a green progress bar and a start alert (v1 ran silently for
  minutes). Edit the existing `PK Export` bookmark's URL with the v2 line.
- **Userscript fallback** ([`books-capture.user.js`](./books-capture.user.js)):
  if Chrome refuses to run the bookmarklets even from a site tab, install
  Tampermonkey in Kiwi Browser (or Firefox Android), create a new script,
  paste this file, save — buttons then appear on both sites automatically.

## After upload

The importer turns `eduvibe-capture.json` into `data/books-catalog.json`
(Books page library) and `pikachu-export.json` into Practice banks
(`data/<subject>-<chapter>-pikachu.json`), then the Books page links books
↔ chapters ↔ practice.
