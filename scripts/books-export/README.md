# Books sources — browser exports

Three companion sources feed the EduPulse **Books** page. Two gate their
data (Pikachu: Google sign-in; EduVibe: Cloudflare bot wall on its API host),
and the third (MARKS) is behind a login wall, so all data is captured from a
signed-in/accessible browser session and imported here. Nothing is scraped
server-side.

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

## 3. MARKS (getmarks.app) — books + chapterwise PYQs

Third source: **MARKS / MathonGo** (`https://web.getmarks.app`), a NEET/JEE
question bank behind a phone-login wall. Full endpoint inventory, probe log
and confidence ratings live in
[`docs/getmarks-books-questions-endpoints.md`](../../docs/getmarks-books-questions-endpoints.md).
All MARKS APIs require `Authorization: Bearer <jwt>`; unauthenticated requests
land on the `/login/` page, so nothing can be fetched server-side.

**Live status (2026-12-31, GitHub Actions run — `docs/getmarks-probe/`):** the JSON API is
**not** on `web.getmarks.app` (that host answers `/api/*` with a 404 HTML fallback page) —
the SPA calls **`https://production.getmarks.app/api/v1..v4`** cross-origin. Unauthenticated
calls return `401 {"success":false,"error":{…,"message":"You are not logged in! Please login to get access."}}`;
non-existent routes return `404 …"Can't find … on this server!"`. The export scripts below already
target that host. Two endpoints from the earlier research are **dead** on the API host
(`/api/v1/tbs/dashboard/details`, `/api/v1/tbs/last-seen-books` → 404), so the Textbook
Solutions part of the walk is best-effort.

Two artifacts come out of a session here:

| File | What it is |
|---|---|
| `getmarks-export.json` | Books list (`/api/v4/neet/books`), per-book subjects, Textbook dashboards, cpyqb exam→subject→chapter maps, and **every chapter's questions** (`/api/v3/cpyqb/chapters/{id}/questions`, paginated) |
| `getmarks-capture.json` | Raw recorder log of `/api/*` calls you made while browsing (fetch + XHR, bodies kept, `auth` flag only) |

### Known ids (from the endpoint research)

| Kind | Id | Notes |
|---|---|---|
| cpyqb exam | `615f0e999476412f48314daf` | JEE Main (also `61a8a124e8ce0dc8a5c62d2c` BITSAT, `616059730283de43c87e3e22` NEET) |
| cpyqb subject | `615f0c729476412f48314dab` Physics · `615f0d109476412f48314dad` Chemistry · `615d70e621450b3f267390c8` Maths |
| cpyqb chapter | `6160239d176977e9a4bf6528`, `61602410850888466138f07e` | 24-hex ObjectIds |
| neet module | `68942eb7e8ab0dbd011ad7db` Bio XI-1 · `68942eace8ab0dbd011ac238` Physics XI-1 · `68942eafe8ab0dbd011accdf` Chem XI-1 | NCERT Question Bank modules (`68a2be9d…` family) |

Expected shapes (see the endpoints doc §4/§5 for the full tables):

- `GET /api/v4/neet/books` → `{data:{module:{title}, books:[{_id,title,position,banner:{light,dark},isComingSoon}]}}`
- `GET /api/v4/neet/books/{bookId}/subjects` → `{data:{module,book,subjects:[{_id,title,shortLabel,icon,position,hasNewBadge}]}}`
- `GET /api/v3/cpyqb/chapters/{chapterId}/questions?limit=300&offset=N` →
  `{success,count,filters:{limit,offset,sortBy,isHideOutOfSyllabus,isShowAllQs},data:[{_id,isAttempted,evalStatus,lastPractised,title:{text},questionType,previousYear,yearsAppeared:[{title}],hasVideoSolution,videoSolution:{videoId,provider}}]}`

### Desktop — userscript (recommended)

1. Install Tampermonkey, then open
   [`getmarks-capture.user.js`](./getmarks-capture.user.js) and accept the install
   (raw URL once this branch is pushed to GitHub:
   <https://raw.githubusercontent.com/sakuniijiii-byte/Edupulse/arena/3f5bb551-edupulse/scripts/books-export/getmarks-capture.user.js>).
2. Open <https://web.getmarks.app/> and **sign in** (phone OTP).
3. Three buttons appear bottom-right:
   - **⬤ GM Recorder** — logs every `/api/*` JSON response while you browse
     (books, TBS chapters, cpyqb practice pages). Tap **⬇ GM Save capture**
     to download `getmarks-capture.json`.
   - **⬇ GM Export books + PYQs** — one-tap walk: books → subjects →
     textbook dashboards → cpyqb exams → subjects → chapters → **all
     chapterwise PYQs** (300/page, 6 parallel workers, safety snapshot
     `getmarks-export-partial.json` every 100 chapters). Downloads
     `getmarks-export.json` with a `stats` block. Keep the tab open.
   - The token is read from `localStorage`/`sessionStorage`; if absent it
     prompts once. **The token value is never written into either file.**

### DevTools console (no userscript)

Paste [`getmarks-export.js`](./getmarks-export.js) into the Console on a
signed-in `web.getmarks.app` tab (same walk as the userscript Export button;
logs progress per 10 chapters, downloads `getmarks-export.json`).

### Android (no DevTools console)

Bookmarklets, same pattern as §2:

| File | Bookmark name | Purpose |
|---|---|---|
| [`getmarks-bookmarklet.txt`](./getmarks-bookmarklet.txt) | `GM Rec` | Start `/api/*` recording |
| [`getmarks-save-bookmarklet.txt`](./getmarks-save-bookmarklet.txt) | `GM Save` | Download `getmarks-capture.json` |

⚠️ Android **Chrome** can't run `javascript:` bookmarklets (see §2). Use
**Firefox + Tampermonkey** and install the userscript instead, then tap
**⬇ GM Export books + PYQs** — that's the only route that produces the full
PYQ file on a phone.

### Searching what the public crawl contains

```bash
node scripts/getmarks-public-search.mjs verma            # 0 hits — MARKS public = exam PYQs only
node scripts/getmarks-public-search.mjs photoelectric    # hits in the NEET crawl
node scripts/getmarks-public-search.mjs "hc verma" --banks   # searches data/*.json too
```

(`--banks` also scans every `data/*.json` bank, which is how the 64 existing
`*-hc-verma-ex*.json` banks — 1870 HC Verma questions, already in the repo from
an earlier import — show up. MARKS's own public pages contain none of them;
its Books module `/api/v4/neet/books` is token-gated.)

### No-login route — public question pages → practice banks (no token at all)

Everything above needs your session. There is also an **anonymous** route: MARKS
publishes one server-rendered page per question at
`https://www.getmarks.app/exams/questions/<slug>-<24hexId>` with the stem, the four
options, the correct option, the worked solution and the breadcrumb
`Q22 / 85 · NEET 2021 · Physics · Electrostatics · Electric Dipole`. No login, no token.

`.github/workflows/getmarks-public.yml` crawls those pages breadth-first from chapter
listing seeds (`/exams/neet-chapter-wise-pyq/<subject>/<chapter>`) and builds EduPulse banks:

```bash
gh workflow run getmarks-public.yml --ref arena/3f5bb551-edupulse -f max=1200 -f listings=60
# then, locally (no crawl needed):
node scripts/build-getmarks-banks.mjs --src docs/getmarks-public/public-questions.json --out data \
  --min 5 --max-chapters 120 --max-questions 8000 --max-questions-jee 14000 --prune
node scripts/generate-practice-bank-index.mjs --write
```

The crawl is no longer breadth-first from seeds: `robots.txt` → `/exams/sitemap.xml` →
`/exams/sitemaps/sitemap-questions-neet.xml` lists **6,997 NEET question URLs**, and the
chapter listing pages carry **every** question id of a chapter in their flight payload
(50 rendered links, 85 ids for electrostatics, 406 for JEE Main current electricity), so
the workflow feeds `--urls-file <sitemap>` + `--seeds <NEET chapter listings>` +
`--resume <crawl.json>` + `--concurrency 6` into
[`scripts/getmarks-public-questions.mjs`](../getmarks-public-questions.mjs).

JEE Main works the same way: it has no questions sitemap, but its 99 chapter listing
pages carry the chapter's ids in the flight payload and `/exams/questions/<id>` serves them
(header `Q406 / 406 · JEE Main 2002 · Physics · Current Electricity · …`). The workflow
crawls `docs/getmarks-public/seeds-jee-main-chapters.txt` with `--resume` and the bank builder
splits by exam family (`exam` starting with `JEE` → `data/<subject>-<chapter>-getmarks-jee.json`,
`sourceId:"getmarks-jee"`), so NEET and JEE banks never mix. **17,890 JEE Main questions →
65 banks / 8,808 questions** (201 papers, 2002–2026).

Last run: 25,126 pages → **20,581 parsed, 0 errors** → **NEET 103 banks / 7,027 questions**
+ **JEE Main 65 banks / 8,808 questions** = **168 banks / 15,835 questions**
(`data/<subject>-<chapter>-getmarks.json`, schema identical to the Pikachu banks:
`q`, `o[]`, `a` 1-based, `s` solution, `exam`, `topic`, `url`, plus `images[]` for the
figure questions). Raw crawl: `docs/getmarks-public/public-questions.json` (slim, 8.8 MB).
Only `www.getmarks.app` is fetched (250 ms gap, GET only); the authenticated API is never touched.

### No-login route #2 — the ncert-book static dataset (NCERT line → PYQ)

`www.getmarks.app/ncert-book/<class>/<subject>/<chapter>` is a pre-rendered static site.
Its loader payload names `/ncert-book/content/<subject>/<slug>.<hash>.json` — an anonymous
82 KB file with `DATA` (full question: stem, options **with correctness flags**, worked
solution, paper, year) **and `r[]`, the sentence→line→question mapping** (`l:["11-01-p7-L05",…]`,
`m:"EXACT"|"PARAPHRASE"|"TABLE_OR_FIGURE"|"COMBINED"`), plus `PAR`/`SEN`/`FIGS`/`SMP`.

```bash
node scripts/getmarks-ncert-content.mjs \
  --sitemap docs/getmarks-public/probe/r4/sitemaps/www-getmarks-app-ncert-book-sitemap-xml.txt \
  --out docs/getmarks-public/ncert-book --banks data --min 5 --max-chapters 90
```

70 chapters → **9,467 unique questions** (NEET 4,620 + JEE Main 4,847, 2002–2026),
16,318 NCERT lines mapped, **77 `data/*-ncertbook.json` banks / 8,352 questions**
(`sourceId:"getmarks-ncertbook"`, each question has `ref:"11-01-p7-L05 11-01-p7-L06"`
and `topic` = the NCERT sentence it was asked from). Physics is **not** in ncert-book.
Artifacts: `docs/getmarks-public/ncert-book/{questions,sentence-map,summary}.md|json`,
`docs/getmarks-public/ncert-book/content/*.json`.

### No-login route #3 — probing around the questions

[`scripts/getmarks-public-probe.mjs`](../getmarks-public-probe.mjs) sweeps the public
surface: the three sitemaps, paper pages, chapter listings, the UPSC section, the CDN,
and ~150 guessed URLs (rounds 2–5 in `docs/getmarks-public/probe-guesses-r{2,3,4,5}.txt`,
results in `docs/getmarks-public/probe/r*/probe-guesses.md`). It answers questions like
"does `/exams/neet` exist?" (no), "is there a JEE question page?" (yes, same route),
"are question figures public?" (yes, `cdn-question-pool.getmarks.app/…png`), "is there any
other anonymous API?" (no — still just `/api/v1/content/examCategory` and
`/api/v1/version/update`; everything else 401/404).

```bash
node scripts/getmarks-public-probe.mjs --out docs/getmarks-public/probe/r6 \
  --guesses-file docs/getmarks-public/probe-guesses-r6.txt --save-html docs/getmarks-public/probe/r6/html
```

### CI route — no browser, no token (GitHub Actions)

`.github/workflows/getmarks-probe.yml` runs the probe **and** a bundle recon on a
GitHub-hosted runner (real egress, no token needed), then commits
`docs/getmarks-probe/live-{probe,chunks}.{json,md}` and uploads the `getmarks-probe`
artifact:

```bash
gh workflow run getmarks-probe.yml --ref arena/3f5bb551-edupulse -f suite=all
gh run watch            # then read docs/getmarks-probe/ after `git pull`
```

What it does: DNS/header check → `scripts/getmarks-recon.mjs` (downloads every chunk in
`_buildManifest.js`, extracts API hosts + `"".concat(base,"/path")` call sites) → no-auth
probe of the API host and of `web.getmarks.app` → optional probe with the `GETMARKS_TOKEN`
repo secret (`-f token_mode=true`; the token is never printed, saved, or committed).

### CLI probe (no browser)

[`scripts/getmarks-probe.mjs`](../getmarks-probe.mjs) hits the endpoint table
with Node's built-in fetch and prints status / content-type / a compact JSON
shape per call (`--list`, `--json`, `--save <dir>`, `--suite books|questions|all`).

```bash
# default base is https://production.getmarks.app (the API host)
GETMARKS_TOKEN='<jwt>' node scripts/getmarks-probe.mjs --suite all \
  --exam 615f0e999476412f48314daf \
  --subject 615f0c729476412f48314dab \
  --chapter 6160239d176977e9a4bf6528 \
  --save ./getmarks-probe-out --summary probe-summary.md

# bundle recon: hosts + call sites from the shipped JS (no token)
node scripts/getmarks-recon.mjs --out ./getmarks-recon-out
```

Run it on your machine — the research sandbox has no egress to
`web.getmarks.app`. `--no-auth` confirms the login wall (expect 401/403).
Exit codes: `0` ok · `2` 401/403 with token · `3` transport errors.

## After upload

The importer turns `eduvibe-capture.json` into `data/books-catalog.json`
(Books page library) and `pikachu-export.json` into Practice banks
(`data/<subject>-<chapter>-pikachu.json`), then the Books page links books
↔ chapters ↔ practice.

For MARKS: `getmarks-export.json` → books/chapters for the Books page and
`data/<subject>-<chapter>-getmarks.json` banks (same shape as the Pikachu
importer output; see the mapping table in the endpoints doc §8). Nothing is
uploaded automatically — you upload the downloaded JSON here.
