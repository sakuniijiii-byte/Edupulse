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

⚠️ **Android Chrome cannot run these bookmarklets** — tapping one opens the
Bookmarks tab separately, so the `javascript:` code never executes inside
the target page (confirmed on-device). The bookmarklets remain useful on
desktop Chrome only. On Android, use the userscript route instead:

### Android route that works: Firefox + Tampermonkey

1. Install **Firefox** from the Play Store (your Chrome stays untouched;
   Firefox is only for this one-time export).
2. In Firefox: menu ☰ → **Add-ons** → search **Tampermonkey** → **Add** (+).
3. Open the raw script URL in Firefox:
   <https://raw.githubusercontent.com/sakuniijiii-byte/Edupulse/arena/fed6a605-edupulse/scripts/books-export/books-capture.user.js>
   Tampermonkey intercepts it — tap **Install**.
4. **Pikachu:** open <https://pikachu-books.vercel.app/> in Firefox, sign in
   with Google, tap the red **⬇ Export Pikachu questions** button
   (bottom-right). Progress shows on the button; downloads
   `pikachu-export.json`.
5. **EduVibe:** open <https://books.eduvibe.cc.cd/> in Firefox and tap the
   purple **⬇ Export FULL catalog + details** button (bottom-right). It
   walks every class×exam list page and fetches each book's detail
   in-browser (server-side fetches are Cloudflare-blocked; only a real
   browser session passes). Keep the tab open ~2 minutes while the button
   shows progress, then it downloads `eduvibe-full-capture.json`.
   In the same session, also manually open **one** book (e.g. *Botany Med
   Easy*) and its reader once — the recorder captures those real calls too;
   tap the amber **⬇ Save capture (N)** afterwards and upload both files
   if both were downloaded.
6. **Chapter lists (run once):** tap the teal **⬇ Fetch ALL chapter
   lists** button — it re-collects the book ids, auto-detects the working
   `/books/details` request format on the first book, then fetches every
   book's chapter list (~2–3 min, keep the tab open) and downloads
   `eduvibe-details-capture.json`. Upload that file too.

(The script source is [`books-capture.user.js`](./books-capture.user.js);
v2 progress bookmarklet: [`pikachu-bookmarklet-v2.txt`](./pikachu-bookmarklet-v2.txt).)

## After upload

The importer turns `eduvibe-capture.json` into `data/books-catalog.json`
(Books page library) and `pikachu-export.json` into Practice banks
(`data/<subject>-<chapter>-pikachu.json`), then the Books page links books
↔ chapters ↔ practice.

## 3. PW EduVibe Infinite Practice → `pw-infinite-practice-capture.json`

`pw.eduvibe.cc.cd` (the PW clone portal) renders every route — including
`/infinite-practice?batchId=…` — behind a mobile-number sign-in gate, and its
API signs requests (`x-request-signature`, `x-request-timestamp`,
`x-puzzle-nonce`) with a client-side key. Server-side fetching is therefore
not possible, and we do **not** forge those headers or route around them.
Instead the page's own responses are captured from a real browser session:

- **Console route (desktop):** open
  <https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7>
  signed in (or via the gate's "instant access" if it unlocks the batch),
  paste [`pw-practice-recorder.js`](./pw-practice-recorder.js) into DevTools
  Console, let the questions load (scroll, answer one, open a solution),
  then run `__evSave()` → downloads `pw-infinite-practice-capture.json`.
- **Userscript route (Firefox + Tampermonkey, works on Android too):** install
  [`pw-practice-capture.user.js`](./pw-practice-capture.user.js), open the
  same URL, and tap **⬇ Save capture (N)** bottom-right. It also records
  failed resource loads (the lazy-chunk 429 that killed the page in an
  earlier attempt) and has a **⧉ Copy page text** fallback.

The recorder reads only responses the tab legitimately receives: no signing,
no header forging, no proxies, no replay.

**What the first capture revealed (guest session, batch `678b4cf5a3a368218a2b16e7`):**

- API host: `api.penpencil.cc.cd` (guest session works from a real browser).
- `GET https://api.penpencil.cc.cd/infinite-practice/subjects?batchId=678b4cf5a3a368218a2b16e7`
  → `data.subjects`: Botany, Chemistry, Zoology, Physics (NEET batch),
  `maxChapter: 106`, `multiLangEnabled: true`, `pyqEnabled: false`.
- Parse a capture with `node scripts/pw-practice-capture-parse.mjs <file>`
  → writes `data/pw-infinite-practice/<batchId>.json`.
- **Second capture** (`pw-infinite-practice-capture-2.json`, 2026-12-30):
  - `GET /infinite-practice/chapters?batchId=&subjectId=734chcfe…` → 22
    Botany chapters, each with `chapterId`, `classId`, `questionCount`
    (+ easy/medium/hard/PYQ split), `englishName`.
  - `POST /infinite-practice/start-test` → `{ _id: testId, questions: [10] }`;
    each question: `questionId`, `content` (HTML), `plainQuestionText`,
    `type`, `difficulty`, `typeTitle`, `chapterId/Name`, `subjectId/Name`,
    `options: [{text}]`.
  - `POST /infinite-practice/submit-question?testId=` → per-question answer:
    `options[].isCorrect`, `solution[].videoSolution.url`, `otherSolution`,
    `questionStatus`, `correctAnswerPercentage`.
  - The recorder logs response bodies only — the **request payloads** of
    `start-test` / `submit-question` were not captured, so the recorder
    (userscript v1.1 / console script) now also stores `reqBody`.
  - **Third capture** (`pw-infinite-practice-capture-3.json`) revealed the
    request payloads:
    - `POST /infinite-practice/start-test`
      `{"batchId":"…","exams":[],"examCategory":"…","testMode":"EXAM","questionsCount":10,"chapters":[{"chapterId":"…","classId":"…"}],"subject":"…","difficultyLevel":[1,2,3],"isReattempt":false,"language":"English"}`
    - `POST /infinite-practice/submit-question?testId=…`
      `{"questionId":"…","status":"ATTEMPTED","chapterId":"…","timeTaken":3,"questionNumber":1,"markedSolutions":[1],"difficulty":2,"type":1}`
    - Response of submit-question carries `options[].isCorrect`, `solution[].videoSolution.url`, `otherSolution`.
- **Crawl the batch bank from the userscript (v1.2):** open the practice
  page with guest access, tap **⬇ Crawl bank** (bottom-right). It prompts for
  tests per chapter (default 2), questions per test (default 10) and which
  subject (0 = all, 1-4 = Botany/Chemistry/Zoology/Physics), then walks
  subjects → chapters → start-test → submit-question one at a time (~250 ms
  pauses, retries on 5xx/429, stops on 401/403). **⬇ Save bank** downloads
  `pw-infinite-practice-bank.json` (partial or complete). The userscript
  v1.3 auto-downloads the bank when the crawl ends (and on error), so the
  only manual steps are: tap **⬇ Crawl bank**, wait, upload the file.

  **One-click mode (v1.6):** after the userscript is installed once, just open
  `https://pw.eduvibe.cc.cd/infinite-practice?batchId=678b4cf5a3a368218a2b16e7&epauto=1`
  — the script clicks the site's guest-access button itself, waits for the
  practice page, starts the crawl (1 test × 10 questions per chapter, all
  subjects) and auto-downloads `pw-infinite-practice-bank.json` when done.

  **Background running (v1.4):** the crawl keeps going if you switch tabs, but
  Firefox throttles background-tab timers (~1 s, then ~1/min after 5 min
  hidden) and may freeze/discard the tab under memory pressure. So: keep the
  tab visible with the screen on (the userscript requests a screen wake lock),
  or run it on a PC. Progress is checkpointed to localStorage every 10
  questions, and a later run resumes from it (deduped) instead of restarting.

**The API requires the site's signed requests (checked 2026-12-30):** a
headless-Chromium probe from Actions (`scripts/pw-api-probe-browser.mjs`,
result in `pw-practice-browser-probe.json`) got past Cloudflare's challenge
and received `403 {"error":"Request signature missing or invalid."}` from both
`subjects` and `chapters`. So the practice API validates `x-request-signature`
/ `x-request-timestamp` / `x-puzzle-nonce` (generated by the site's own JS
client) — no unsigned client can call it from any network. The userscript
v1.5 logs whether the page's `fetch` is app-wrapped (signed) or plain; if
plain, the crawl reports the signature error instead of silently failing.

**The batch's practice bank does not need the PW API (checked 2026-12-30):**
`scripts/map-pw-batch-chapters.mjs` maps the batch's 22 Botany chapters onto
EduPulse's existing practice banks (Allen / DR Ali / NK Sharma / Pikachu) —
all 22 map, ~25,608 questions are already in the app (e.g. Biological
Classification 953, Cell: The Unit of Life 1530, Molecular Basis of
Inheritance 1992, Morphology+Anatomy 2189, Diversity in the Living World
6071, Photosynthesis in Plants 1389). Output:
`data/pw-infinite-practice/678b4cf5a3a368218a2b16e7-bank.json`.

**Why a CI/GitHub-Actions capture cannot work (checked 2026-12-30):**
`.github/workflows/pw-practice-capture.yml` loads the page in headless
Chromium from a GitHub runner (see `scripts/pw-practice-capture.mjs`,
summaries in `pw-practice-capture-summary.json`). The page itself loads
fine, but the guest flow is served by `auth.penpencil.cc.cd`, which answers
the runner's datacenter IP with `HTTP 403 / cf-mitigated: challenge`
(`pw-practice-capture-curl-diag.txt`). The page's guest button therefore
fails with "Failed to fetch" (a blocked 403 surfaces as a CORS error in JS).
Guest access works from a normal phone/residential connection — the block is
Cloudflare IP reputation, not a broken feature. Capturing from CI would need
residential proxies or challenge-solving, which we do not do.
