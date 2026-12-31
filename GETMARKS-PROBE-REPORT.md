# GetMarks endpoint probe — is HC Verma listed under NEET UG?

- **Site probed:** `https://web.getmarks.app` (MARKS App web client) and its API `https://production.getmarks.app`
- **Date:** 2026-12-31
- **Method:** unauthenticated GET probes only; endpoint discovery from the
  public Next.js bundles served by the site itself (`/sw.js` precache
  manifest → page chunks). No login was attempted, no auth was bypassed,
  and no question content was downloaded.
- **Companion script:** `scripts/probe-getmarks.py` (stdlib-only; lists the
  catalogues below with *your own* Bearer token and flags title matches)

## TL;DR verdict

**HC Verma is demonstrably in MARKS' book ecosystem (public store
screenshots), but its current listing under NEET UG on the web client
still cannot be confirmed without a logged-in token.**

- Every web route (including `/neet-bookBundle` and `/textbook`)
  redirects unauthenticated visitors to `/login/`.
- Every catalogue API endpoint returns
  `401 {"success":false,"error":{"code":"authTokenError","message":"You are not logged in! Please login to get access."}}`
  without a Bearer token — including the book-list endpoint in which
  "HC Verma" would appear if present.
- There are exactly **two** NEET-relevant book catalogues in the web
  build where HC Verma would live if it is offered:

  1. **NEET Book Bundle** ("Must-Do Digital Books") — NEET-only book
     list at `GET /api/v4/neet/books`.
  2. **Textbook Solutions (TBS)** — sectioned book catalogue at
     `GET /api/v1/tbs/dashboard/details` → `/tbs/section/{sectionId}` →
     `/tbs/section/{sectionId}/book/{bookId}`. Note: `/api/v1/*`
     returned `404` on the production host in unauthenticated
     server-side probes (see caveats) — verify with a token.

- To get a definitive yes/no: run
  `GETMARKS_TOKEN=<your own Bearer token> python3 scripts/probe-getmarks.py`
  (see §6). It prints every book title in both catalogues and flags
  `verma` matches with their IDs and subjects/chapters.

Comparison point: EduPulse already carries **HC Verma Vol 2 only** —
16 chapters × exercises 1–4 in `data/physics-*-hc-verma-ex*.json`,
1,870 questions (`sourceId: hc-verma`, `sourceLabel: HC Verma Vol 2`).
If GetMarks' bundle includes Vol 1 (Mechanics, SHM, Fluids, Optics…),
those chapters are *not* in EduPulse's hc-verma files today (§7).

---

## 1. What the site is (observed architecture)

| Piece | Observation |
|---|---|
| Web host | `web.getmarks.app` — Next.js **pages-router** app on Vercel; PWA (`manifest.json`: "MARKS App - IIT JEE & NEET Prep App", standalone display) |
| Build ID | `DgSioHixVf-Z89RfPE73K` (from `/sw.js` precache entries `/_next/static/<buildId>/_buildManifest.js`) |
| Service worker | `/sw.js` — Workbox 6.5.3; its precache manifest enumerates **every page route and chunk file**, which is how the route inventory below was recovered |
| API host | `production.getmarks.app` — Express (`GET /` → `MARKS`) |
| API versions mounted | `/api/v4/*` and `/api/v3/*` answer with the auth middleware first (401 unauthenticated, any sub-path). `/api/v1/*` and `/api/v2/` (root) answered `404 notFoundError` unauthenticated |
| Auth | `Authorization: Bearer <token>` (Redux `user.token` in the web client); login via Google / phone-OTP flows (`/login`, `/login/phone-verification`, `/login/with-qrcode`, …). One page bundle also contains CryptoJS — token storage is not plaintext-obvious |
| `robots.txt` | Content-signals text only (1,248 bytes, no `User-agent:`/`Disallow:` lists); reserves EU Article 4 rights for ai-train/ai-input. This probe was limited to public status/JS/catalogue discovery |

Unauthenticated web behaviour (all → `/login/`, title
"Welcome to the new way to practice & learn - Marks"):

- `/`, `/neet-bookBundle`, `/textbook`, `/sitemap.xml` (404 → login),
  and legacy links such as `/cpyqb/chapter/67fdff55378e1624ea7b6a4a`
  (publicly shared in 2025) and `/cpyqb/subject/6807d2ad647479b8e8696479`.

## 2. The two catalogues where HC Verma would appear

### A. NEET Book Bundle — the NEET UG catalogue

Web routes (from `/sw.js` precache + page chunks):

- `/neet-bookBundle` — grid titled **"Must-Do Digital Books"**
  (fallback title in code), books sorted by `position`, cover =
  `banner[light|dark]`, `isComingSoon` books toast "Coming Soon!".
- `/neet-bookBundle/{bookId}` — book page; sidebar = subjects fetched
  from the API + a generated "Progress" (home) tab.
- `/neet-bookBundle/question/{questionId}?bookId={bookId}` — question
  view (`examTitle: "NEET"`, `bucketTitle: "Books Bundle"` in its
  analytics payload).
- `/neet-bookBundle/{bookId}/bookmark` — bookmarked questions of a book
  (back-navigation target in the question page).

API (all Bearer, base `https://production.getmarks.app/api/v4`):

| Endpoint | Used by | Response shape (from client code) |
|---|---|---|
| `GET /neet/books` | listing page | `{success, data:{module:{title}, books:[{_id, title, banner:{light,dark}, position, isComingSoon}]}}` |
| `GET /neet/books/{bookId}/subjects` | book page | `data:{module, book:{title,…}, subjects:[{_id, title, icon, position}]}` |
| `GET /neet/progress/books/{bookId}` | book progress tab | `data:{stats:{totalAttempted,totalQuestions,correct,incorrect,…}, subjects:[…]}` |
| `GET /neet/analysis/weekly?module=booksBundle&moduleId={bookId}&difficultyLevel=…&startMonth=…&endMonth=…&forceRefresh=true` (and `/monthly`) | progress charts | per-subject/period analysis |
| `GET /neet/subject/{subjectId}/chapter/{chapterId}/module/{moduleId}/questionset/{questionSetId}/questions?platform=web&limit=&offset=` | question page "load more" | `data:{questions:[…]}` — the chapter object from the list above carries `neetModuleId` + `neetQuestionSetId` |
| `GET /questions/{questionId}` | question page | `data:{question:{…}}` |

The subject view inside a book receives the prop
`Module: "booksBundle&moduleId={bookId}"`, i.e. chapter/question
fetching reuses the generic NEET endpoints with
`module=booksBundle&moduleId=…` appended (same pattern as the
`ncertBasedQs` / `levelTwoQs` modules in the central registry, §3).
This component is webpack module **43759** in chunk
`6190-7267fb75f6f847df.js` (located and verified 2026-12-31, round 2):
it fetches filters from `/neet/subject/{id}/filters?module=…`, then
the chapter list from
`/neet/subject/{id}?{filters}&platform=web&limit=25&offset=0&module=booksBundle&moduleId={bookId}`
(paginated, 25 per page; `data.chapters.{data,total,showing}`), and
on chapter click requires the chapter object's `neetModuleId` +
`neetQuestionSetId` before calling the questionset endpoint. The
probe script in §6 uses the book endpoints plus this chapter list
(titles/counts only) for matches.

### B. Textbook Solutions (TBS)

Web routes: `/textbook`, `/textbook/{sectionId}`,
`/textbook/{sectionId}/{bookId}`, `/textbook/{sectionId}/{bookId}/{chapterId}`,
`/textbook/{sectionId}/{bookId}/{chapterId}/{questionId}`,
`/textbook/{sectionId}/{bookId}/bookmarks`.

API in the web JS (base `https://production.getmarks.app/api/v1`, Bearer):

| Endpoint | Response shape (from client code) |
|---|---|
| `GET /tbs/dashboard/details` | `data` = sections[] `{_id, title, books[]}` |
| `GET /tbs/dashboard/last-seen-books` | `data:{lastSeenBooks[]}` |
| `GET /tbs/section/{sectionId}?{class,subject,…filters}` | `data:{_id, title, count, books:[{bookId:{_id, fullName, coverImage, description}}]}` |
| `GET /tbs/section/filters` | filter definitions (`data`) |
| `GET /tbs/section/{sectionId}/book/{bookId}` | `data` = book `{fullName, …, chapters[]}` (chapter payload then drives the chapter/question pages client-side) |

This is the other plausible home for "HC Verma in a NEET UG
**section/category**": sections are titled categories, and the section
page filters books by class/subject. **Caveat:** in unauthenticated
server-side probes every `/api/v1/tbs/*` path returned
`404 {"success":false,"error":{"type":"notFoundError","message":"Can't find /api/v1/tbs/… on this server!"}}`
while `/api/v3/*` and `/api/v4/*` returned 401. That suggests the v1
TBS mount is absent/deprecated on `production.getmarks.app` right now
(the web chunks still call v1), or that it only answers to
browser-originated requests with a token. The probe script records the
v1 status and also tries `/api/v4/tbs/dashboard/details` once, so a
token holder can tell which case applies.

## 3. Other NEET-relevant endpoints found in the same bundles

Central module registry (`pages/index-*.js`, module 43893) — base
`https://production.getmarks.app/api/v4`:

- PYQ Bank / CPYQB: `GET /cpyqb/exam/{examId}?platform=web`,
  `/cpyqb/exam/{examId}/subject/{subjectId}?{filters}`,
  `…/subject/{subjectId}/filters`,
  `…/subject/{subjectId}/chapter/{chapterId}?platform=web`,
  `…/chapter/{chapterId}/questions?{params}`, `…/topics`, `…/buckets`,
  `…/topic/{topicId}/questions`, `…/revision-zones/questions?zone=…`,
  `/cpyqb/exam/{examId}/progress?platform=web`, `…/analysis?…`
- NEET (NCERT-based / Level-2 modules, same registry):
  `GET /neet/subjects?module={ncertBasedQs|levelTwoQs}`,
  `GET /neet/subject/{subjectId}?{params}&module=…`,
  `GET /neet/subject/{subjectId}/filters?module=…`,
  `GET /neet/ncert/subject/{subjectId}/chapter/{chapterId}/modules`,
  `GET /neet/subject/{s}/chapter/{c}/module/{m}/questionset/{qs}/questions?platform=web`,
  `GET /neet/analysis/weekly|monthly?module=…`,
  `GET /neet/progress/{ncertBasedQs|allQsBank|practicePYQs|books/{bookId}}`
- NEET dashboard: `GET /api/v4/neet/dashboard?platform=web`
- Dashboard/premium: `GET /api/v3/dashboard/platform/web`,
  `GET /api/v3/marks-premium/platform/web`,
  `GET /api/v4/marks-premium/platform/web?courseId=…`
- MARKS Selected: `GET /api/v4/marks-selected/dashboard`,
  `GET /api/v4/marks-selected/exam/{examId}/module/{moduleId}/subjects?platform=web`, …`/subjects/{subjectId}/chapters…`, …`/topics…`
- Misc: `POST /api/v4/html-banners/{itemId}/dismiss`,
  `PATCH /api/v4/user/me` (question settings),
  `POST /api/v2/vs/question/{questionId}/video/{videoId}/play`,
  `GET /api/v2/questions/{questionId}/attempt/insight`

Current PYQ web routes are `/cpyqbV3/…` and `/pyq-bank/…`; plain
`/cpyqb/…` routes do not appear in the inspected `_buildManifest`
slices (legacy back-navigation strings remain in shared layout code).

## 4. Unauthenticated probe log (2026-12-31)

Web host (direct fetch; API rows via a reader proxy that preserves the
upstream status code and body, because a plain fetch discards non-2xx
bodies):

| Request | Result |
|---|---|
| `GET web.getmarks.app/` , `/login/` | 200 login page ("Welcome to the new way to practice & learn - Marks") |
| `GET web.getmarks.app/neet-bookBundle` | → `/login/` |
| `GET web.getmarks.app/textbook` | → `/login/` |
| `GET web.getmarks.app/cpyqb/chapter/67fdff55378e1624ea7b6a4a` | → `/login/` |
| `GET web.getmarks.app/robots.txt` | 200, content-signals only (1,248 B) |
| `GET web.getmarks.app/manifest.json` | 200 PWA manifest |
| `GET web.getmarks.app/sw.js` | 200 Workbox precache manifest → route/chunk inventory, build `DgSioHixVf-Z89RfPE73K` |
| `GET web.getmarks.app/sitemap.xml` | 404 → `/login/` (no sitemap) |
| `GET production.getmarks.app/` | 200 `MARKS` (Express) |
| `GET /api/v4/` | 401 `authTokenError` |
| `GET /api/v4/neet/books` | **401 `authTokenError` — "You are not logged in! Please login to get access."** |
| `GET /api/v4/neet/books/000000000000000000000000/subjects` | 401 (auth runs before ID lookup; dummy ID used only to confirm auth-first behaviour) |
| `GET /api/v4/neet/dashboard?platform=web` | 401 |
| `GET /api/v4/neet/subjects?module=booksBundle` | 401 |
| `GET /api/v4/tbs/dashboard/details` | 401 (auth-first; route existence inconclusive unauthenticated) |
| `GET /api/v3/dashboard/platform/web` | 401 |
| `GET /api/v1/`, `/api/v1/tbs/dashboard/details`, `/api/v1/tbs/dashboard/last-seen-books`, `/api/v1/tbs/section/filters` | 404 `notFoundError` — "Can't find … on this server!" |
| `GET /api/v2/` | 404 `notFoundError` (root only; v2 sub-routes exist in JS) |

Round-2 probes (2026-12-31, deep catalogue pass):

| Request | Result |
|---|---|
| `GET web.getmarks.app/_next/data/<buildId>/neet-bookBundle.json` , `…/textbook.json` | fetch failed (login redirect / non-2xx) — no public page-props payload |
| `GET tracker.getmarks.app/` , `/exams` | 200 SPA shell ("Marks Tracker"; "Please select your exam") — no server-rendered catalogue |
| `GET tracker.getmarks.app/sw.js` , `/manifest.json` , `/robots.txt` | same SPA catch-all shell (no precache manifest to mine) |
| `GET prod-tracker-api.getmarks.app/` , `/api/tracker/exams` | unreachable from sandbox (DNS `gaierror`); direct fetch failed |
| DNS: `tracker.getmarks.app` | resolves (66.33.60.193); `tracker-api`/`api-tracker`/`prod-tracker`/`trackerapi.getmarks.app` do not |
| `GET www.getmarks.app/` (marketing) | 200 hero ("The IIT JEE & NEET Prep App", 1M+ downloads, Play link) — no book list |
| Google Play listing `com.scoremarks.marks` | 8 unique screenshots; APKPure v1.9.8 changelog announces "MARKS Digital Books" |

Public web search found no indexed GetMarks page for HC Verma
(`site:web.getmarks.app` returns only the homepage) — consistent with
the catalogue being login-walled rather than public.

## 5. So, is HC Verma in the NEET UG category?

**Proven in public, unproven on web — split verdict.** What is proven:

1. **HC Verma is in MARKS' book ecosystem.** Current Play Store /
   Indus Appstore screenshots show *Concepts of Physics* — H C Verma
   as the first cover in the Digital Book Tracking "Books" row
   (§2C), and APKPure's v1.9.8 changelog announces the "MARKS Digital
   Books" feature. This is no longer mere plausibility.
2. If HC Verma is offered for NEET UG on web, it will be returned by
   `GET /api/v4/neet/books` (title + `_id` + banner) under the NEET
   Book Bundle catalogue, and/or as a `bookId.fullName` inside a TBS
   section (`/api/v1/tbs/section/{sectionId}`).
3. Neither web list is readable unauthenticated (401 / 404 above),
   no `_next/data` payload, sitemap, tracker-app shell, or indexed
   URL exposes a live web `bookId` for it, and the screenshot itself
   is marketing imagery for a feature then marked "to be released
   soon". Run §6 for the definitive web list.

## 6. Confirm it yourself (1 minute, your own token)

The sandbox used for this probe cannot reach `production.getmarks.app`
directly (egress allowlist), which is why live responses above were
captured via fetch/reader proxies. On your own machine:

```bash
# 1) Log in at https://web.getmarks.app in your browser.
# 2) DevTools → Network tab → reload a page → open any request to
#    production.getmarks.app → copy the "Authorization: Bearer …" value.
# 3) Run (token via env only — never commit it, never paste it in chat):
GETMARKS_TOKEN='…' python3 scripts/probe-getmarks.py
#    → lists every NEET Book Bundle title, then subjects/progress/
#      chapter titles+counts for matches; then TBS sections/books/
#      chapter names for matches.
#    → prints FOUND / NOT FOUND / INCONCLUSIVE verdict.
# Optional: --output report.json, --search <term>, --no-auth (replays §4).
```

Script guarantees (verified against a local stub server, since the
sandbox cannot call the live API): GET-only; no question bodies are
printed or written (TBS book payloads are redacted to metadata +
chapter names/counts); the token is never printed or saved; 401/404
responses are reported verbatim with guidance instead of crashing.
Note the stub test validates script *logic* only — the live yes/no
comes from step 3 on your network.

## 7. Comparison with EduPulse's existing HC Verma data

`data/physics-*-hc-verma-ex{1..4}.json` in this repo (derived
2026-12-31): **64 files = 16 chapters × 4 exercises, 1,870 questions**,
`sourceLabel: "HC Verma Vol 2"`, `sourceId: "hc-verma"`:

Alternating Current · Atoms · Current Electricity · Dual Nature of
Radiation and Matter · Electric Charges and Fields · Electromagnetic
Induction · Electromagnetic Waves · Electrostatic Potential and
Capacitance · Kinetic Theory of Gases · Magnetism and Matter · Moving
Charges and Magnetism · Nuclei · Relativity · Semiconductor
Electronics · Thermal Properties of Matter · Thermodynamics.

There is also `hc_verma_vol2_ALL_FILES.zip` at the repo root. No
Vol 1 / Class-11-mechanics HC Verma files exist under the
`*hc-verma*` naming — so *if* §6 shows GetMarks lists a complete
Concepts of Physics (Vol 1 + Vol 2), the gap vs. EduPulse today is
Vol 1's chapters. Importing anything from GetMarks would still need
the usual source-review gates in `AGENTS.md` /
`Enhanced PDF Extraction & Figure Cropping Master Prompt.md` — this
probe only establishes *where the catalogue is*, not a licence or a
content pipeline.

## 8. Limitations & caveats

- **v4 auth masking:** `/api/v4/*` returns 401 for *any* path
  unauthenticated, so existence of individual v4 sub-routes cannot be
  confirmed/denied without a token. Endpoints listed in §2–§3 are
  confirmed *in client code*, not by successful unauthenticated calls.
- **v1 TBS 404:** observed via server-side (reader-proxy) requests
  without browser `Origin`/token. A logged-in browser may still reach
  TBS via v1, a rewrite, or the mobile app's client. The script
  distinguishes these cases when run with a token.
- **Chunk hashes rotate** on every deploy. To re-derive routes after a
  redeploy: fetch `/sw.js`, read the new
  `/_next/static/<buildId>/_buildManifest.js` precache entry, then the
  page chunks for `neet-bookBundle`, `textbook`, and `index`.
- **Sandbox egress:** this environment can only reach
  github/npm/pypi directly from bash; GetMarks was probed with the
  fetch/reader tools. `scripts/probe-getmarks.py` is meant to run
  where direct HTTPS to `production.getmarks.app` works.
- **Scope:** catalogue/metadata discovery only. No accounts were
  created, no tokens were guessed or reused, no rate-limit stress was
  applied (one GET per endpoint), and no question content was fetched.

## 9. Files added by this probe

- `GETMARKS-PROBE-REPORT.md` — this report.
- `scripts/probe-getmarks.py` — reusable catalogue probe (see §6);
  tested locally against a stub API (found/redaction/401 paths pass).
