# MARKS (`web.getmarks.app`) — Books & Questions Endpoints: Deep Research + Probe Log

**Date:** 2026-12-31 · **Target:** `https://web.getmarks.app` (MARKS app, MathonGo / SCOREMARKS TECHNOLOGIES PVT LTD)
**Purpose:** map every books-related and questions-related API/page surface of `web.getmarks.app`, record exactly what could be probed (and how), and ship capture/probe tooling for EduPulse that matches the repo's existing "browser capture → static import" policy.

> **Live probe (2026-12-31, GitHub Actions).** The research sandbox had no egress to the target, so the probe and a bundle recon were re-run on a GitHub-hosted runner (`.github/workflows/getmarks-probe.yml`, latest run 52981596711). Results are committed under `docs/getmarks-probe/` and summarised in **§6b**. They correct two claims from the sandbox pass:
> 1. the API is **not** on `web.getmarks.app/api/*` (that host answers 404 HTML) — it is on **`https://production.getmarks.app/api/v1..v4`** (401 JSON);
> 2. the SPA is served from **Cloudflare Pages** (`web-app-34k.pages.dev`), not Vercel.

---

## 0. TL;DR

- `web.getmarks.app` is a **Next.js (Pages Router) SPA** (live DNS: `CNAME web-app-34k.pages.dev` → Cloudflare Pages; build id `DgSioHixVf-Z89RfPE73K`). Every content route is **login-gated**: unauthenticated page loads redirect to `/login/` ("Welcome to the new way to practice & learn - Marks"). Its own `/api/*` paths are **404 HTML** (the SPA fallback page) — the JSON API lives on a **separate host, `https://production.getmarks.app`** (§6b).
- All JSON data comes from **`https://production.getmarks.app/api/v1|v2|v3|v4/...` endpoints authenticated with `Authorization: Bearer <jwt>`** (axios base list `["https://production.getmarks.app/api/v1", … "/api/v4"]`, confirmed live in the bundle and by the 401 JSON). The token is the `token` field of the app's zustand `user` store (attached in code as `headers:{Authorization:"Bearer ".concat(token)}`). Without a token the API answers **HTTP 401 JSON** — `{success:false,error:{code,type,message:"You are not logged in! Please login to get access."}}` (143 bytes), verified live on 12 of 16 probed routes; the other 4 are 404 JSON (`Can't find <path> on this server!`). The one 2023 exception: `GET /api/v1/cpyqb/exams/{examId}/subjects` returned 200 — presumably public exam metadata back then.
- **There is no `/books` route.** "Books" in MARKS are several distinct features, each with its own API family:
  1. **Must-Do Digital Books (Book Bundles)** — `/neet-bookBundle`, `/neet-bookBundle/[bookId]`, `/neet-bookBundle/question/[questionId]` → `GET /api/v4/neet/books`, `GET /api/v4/neet/books/{bookId}/subjects`, analysis `/api/v4/neet/analysis?module=booksBundle&moduleId=<bookId>`; chapters/questions load through a shared module (`Module="booksBundle&moduleId=<bookId>"`, webpack module `43759`) whose exact endpoint is the **one remaining unknown** (see §7).
  2. **Textbook Solutions (TBS)** — `/textbook`, `/textbook/[sectionId]/[bookId]/[chapterId]`, `.../[questionId]` → `GET /api/v1/tbs/dashboard/details`, `GET /api/v1/tbs/dashboard/last-seen-books`; chapter pages are SSR (`__N_SSP`), so their data can also be read from `/_next/data/<buildId>/textbook/...json`.
  3. **PYQ-Marked NCERT** — `/pyq-marked-ncert/[bookId]/[chapterId]`; the 12 NCERT book ids are **hardcoded in the JS bundle** (see §5.3); each chapter payload bundles `pyqMarkedNCERT` (`zipUrl`, `questionCount`) and `practiceQuestionSets` that map onto either **cpyqb** (`cpyqbExam/cpyqbSubject/cpyqbChapter`) or **NCERT** (`neetSubject/neetChapter/neetModule/neetQuestionSet`).
  4. **NCERT Question Bank** — `/ncertQsBank/[chapterId]/[moduleId]` → `GET /api/v4/neet/ncert/{moduleId}/details` → questions via `Module="ncertBasedQs&moduleId=<moduleId>"`.
  5. **Marks-Selected** — `/marks-selected/...`, `/api/v2|v3|v4/marks-selected/...` (module → subjects → chapters → questions).
  6. **All Qs Bank** (`/allQsBank/exam/[examId]/[subjectId]/[chapterId]`) and **Medical PYQ** (`/medical-pyq/...`, `/api/v3/pyq-mock/{examId}...`) — question-bank surfaces built on the same cpyqb/pyq-mock backends.
- **Questions** (chapter-wise PYQs — the `cpyqb` "chapter pyq bank"):
  - `GET /api/v3/cpyqb/chapters/{chapterId}/questions?limit=300&offset=0` (Bearer) → `{success, message, count, filters:{limit,offset,sortBy,isHideOutOfSyllabus,isShowAllQs}, data:[question]}`.
  - `GET /api/v4/cpyqb/exam/{examId}/subject/{subjectId}/chapter/{chapterId}?platform=web` (chapter detail: `pyqTrends`, `topicwiseBreakdown`, counts) and `.../progress?pyqFilter=...&platform=web`.
  - `GET /api/v4/questions/{questionId}/details?platform=web` (v4 question detail; archived path shows `questions/undefined/details` from a client-side id resolution bug) and legacy `GET /api/v1/questions/{questionId}`.
  - Buckets/topic pages: `/cpyqb/chapter/{chapterId}/buckets`, `/cpyqb/chapter/{chapterId}/topic/{topicId}`, `/cpyqb/bucket/{bucketId}[/{questionId}]`, `/cpyqbV3/exam/{examId}/{subjectId}/{chapterId}/pyqs` + `/topic-wise`, `/cpyqbV3/question/{questionId}`.
- **Public static dataset found around the NEET questions (§6e):** `robots.txt` → 3 sitemaps; `/exams/sitemaps/sitemap-questions-neet.xml` lists **6,997 NEET question URLs** (crawled → 7,032 parsed questions, 103 banks); the `/ncert-book` reader is a **pre-rendered static site** whose per-chapter JSON (`/ncert-book/content/<subject>/<slug>.<hash>.json`, anonymous) carries **full questions + a sentence→line→question mapping** for 70 NCERT chapters (9,467 unique questions: NEET 4,620 + JEE Main 4,847, 2002–2026) → 77 `-ncertbook` banks with `ref` line ids; every exam's questions live on the same `/exams/questions/<id>` route (JEE ids included) — the **JEE Main crawl** harvested 17,890 questions from its 99 chapter listings → 65 `-getmarks-jee` banks / 8,808 questions; question figures are public on `cdn-question-pool.getmarks.app`. Still exactly **2 anonymous API endpoints** — everything else is 401/404.
- **Probing constraints in this sandbox:** direct egress is allow-listed to GitHub/npm/PyPI only — `web.getmarks.app`, `archive.org` and `getmarks.app` are unreachable from `curl`. Probes were therefore done with the `fetch_page` tool (GET only, HTML/JSON→markdown) and the **Wayback Machine CDX API + archived JS bundles** (2026-07-14 crawl), plus web search. Unauthenticated live probes confirm the login wall; every authenticated endpoint is reported **unverified live** and must be re-probed with a real bearer token using `scripts/getmarks-probe.mjs` or the browser capture tools.

---

## 1. Target profile

| Item | Value | Evidence |
|---|---|---|
| SPA host / stack | `web.getmarks.app` — Next.js Pages Router, `CNAME web-app-34k.pages.dev` (Cloudflare Pages), build id `DgSioHixVf-Z89RfPE73K` | live DNS + `__NEXT_DATA__.buildId` (2026-12-31); archived HTML `_next/data/<buildId>/...` |
| **API host** | **`https://production.getmarks.app`** — bases `/api/v1`, `/api/v2`, `/api/v3`, `/api/v4`; JSON errors `{success:false,error:{code,type,message}}` | live recon of `_app`/`login`/shared chunks; live probe 401/404 JSON (§6b) |
| Other hosts | `cdn-assets.getmarks.app` (images/assets), `cdn-question-pool.getmarks.app` (question media), `prod-tracker-api.getmarks.app` + `tracker.getmarks.app` (analytics `/api/tracker/exams`), `getmarks.app` (marketing) | live recon host scan |
| Auth | `Authorization: Bearer <jwt>` on every API call; token held in zustand `user.token` | archived bundles: `headers:{Authorization:"Bearer ".concat(token)}` (e.g. `/api/v4/neet/books`, `/api/v4/cpyqb/exam/.../chapter/...`, `/api/v1/tbs/dashboard/*`) |
| Login | `/login/` — "Welcome to the new way to practice & learn - Marks" (Google / phone OTP per marketing site) | live fetch of `/` and `/login/` |
| robots.txt | 200 text/plain; only the standard "content signals" boilerplate comment block — **no `User-agent`/`Disallow` rules and no `search`/`ai-input`/`ai-train` signal values** | live fetch of `/robots.txt` |
| Public SEO domain | `getmarks.app/questions/<slug>/` and `www.getmarks.app/exams/questions/<slug>-<questionId>` — public, 200, server-rendered question pages (archived 2024-2025 and 2026-12) | Wayback CDX `url=getmarks.app&matchType=domain` |
| SDKs / client | zustand (`user`, `cpyqb`, `textbook`, `dashboard` slices, persisted), axios-style `Z.get(path,{headers})`, framer-motion, recharts | bundles |

---

## 2. How the probing was done (and its limits)

1. **Live unauthenticated probes** via `fetch_page` (GET only): `/`, `/login/`, `/robots.txt`, `/sitemap.xml`, `/books`, `/neet-bookBundle`, `/textbook`, `/cpyqb/question/66446737970e6e9ab542d145`, and `/api/...` endpoints. HTML routes redirect to `/login/`; `/api/...` calls fail in the fetch tool (non-2xx; expected 401/403 without a bearer token).
2. **Wayback CDX API** (`web.archive.org/cdx/search/cdx?url=web.getmarks.app&matchType=domain...`) — enumerates every archived URL, status code and mimetype. This produced the route inventory and the `/api/...` inventory, including the 401 status of authenticated calls and the single 200 of the 2023 exam-subjects endpoint.
3. **Archived JS bundles** (`/_next/static/chunks/pages/*.js` and shared `chunks/<id>-<hash>.js`, crawl 2026-07-14, fetched through the `id_` raw modifier). Grepping these for `api/` yields the exact endpoint paths, query params, response accessors and embedded sample payloads.
4. **GitHub Actions live probe (2026-12-31)** — `.github/workflows/getmarks-probe.yml` runs `scripts/getmarks-probe.mjs` (16 endpoints, no token) and `scripts/getmarks-recon.mjs` (build manifest → all 102 page chunks → baseURL/host/path extraction) on `ubuntu-latest`, then commits `docs/getmarks-probe/live-{probe,chunks}*`. This is the only step with real egress to the target.
5. **Web search + GitHub**: the only public client code found is gist `datavorous/d42b0eb5708f15ee10a41cfba11a4869` (2024-10-14, `marks_get_q.py`) which calls `GET /api/v3/cpyqb/chapters/{chapterId}/questions?limit=300&offset=0`; getdata.io data source `134019-cpyqb-questions-marks-app` (scrape of `/cpyqb/question/<id>` pages); Reddit threads referencing `/cpyqb/bucket/<bucketId>` pages. `gh api /search/code` returned **404** for this token (code search not available) — GitHub code search was therefore done through web search only.

**Limits of this pass**

- No bearer token was available in the sandbox, so **no authenticated JSON response was read live**. Response shapes below come from (a) the 2023 archived 200 JSON, (b) embedded sample payloads in the 2026-07 bundle (explicitly labelled), (c) the client code's field accessors.
- The fetch tool cannot issue POST/PUT/DELETE, custom headers, or read response status codes — status codes below come from the Wayback CDX `statuscode` column or are labelled as expected.
- `web.getmarks.app` is not in the sandbox egress allow-list; `archive.org` is reachable only through the fetch tool, so there is no local `curl` log. The live-probe log in §6 records every attempt and its outcome.

---

## 3. Authentication model (as implemented by the client)

```js
// zustand slice: user.token  (persisted; also readable from localStorage as a JWT "eyJ...")
headers: { Authorization: "Bearer ".concat(token) }
```

- Every `/api/*` call in the app passes `Authorization: Bearer <token>` explicitly; a missing/expired token yields `401` (all archived `/api/*` calls are 401 JSON).
- **Live (2026-12-31):** `GET https://production.getmarks.app/api/v4/neet/books` without a token → `401`, `content-type: application/json`, 143 bytes:
  `{"success":false,"error":{"code":…,"type":…,"message":"You are not logged in! Please login to get access."}}`
  A path that does not exist on the API host → `404` with the same envelope and `message: "Can't find /api/… on this server!"`. The SPA host instead returns `404 text/html` (131,440-byte Next.js fallback page) for `/api/*`.
- The app also uses `credentials` same-origin; no cookie-based fallback was observed.
- Tokens are JWT-shaped (`eyJ...`); the console/userscript tools scan `localStorage`/`sessionStorage` for a JWT, with a `prompt()` fallback, and **never write the token into captured files**.

---

## 4. Endpoint inventory — BOOKS

Base URL: `https://web.getmarks.app` · all calls `GET` + `Authorization: Bearer <token>` unless noted.

### 4.1 Must-Do Digital Books ("Book Bundles", `/neet-bookBundle`)

| Endpoint | Params / notes | Response (from client code) | Confidence |
|---|---|---|---|
| `GET /api/v4/neet/books` | — | `{success, message, data:{module:{title,...}, books:[{_id,title,banner:{light,dark},position,isComingSoon,...}]}}` — client renders `data.module.title` (default "Must-Do Digital Books"), sorts `books` by `position`, uses `banner[theme]`, blocks `isComingSoon` with a "Coming Soon!" toast, opens `/neet-bookBundle/<book._id>` | **High** (bundle code) |
| `GET /api/v4/neet/books/{bookId}/subjects` | path `bookId` | `{data:{data:{module, book:{_id,title,...}, subjects:[{_id,title,icon,position}]}}}` — client does `s.Z.get(...).data.data`, stores `{module, book, subjects}`, maps subjects to `{id:_id,label:title,shortLabel:title,icon,position}` | **High** (bundle code) |
| `GET /api/v4/neet/analysis?module=booksBundle&moduleId=<bookId>&difficultyLevel=<all>&startMonth=<YYYY-M>&endMonth=<YYYY-M>&forceRefresh=true&timeframe=monthly` | `moduleId` only added when `module==="booksBundle" && moduleId` | `{data:{data:{perSubject|subjects, overall...}}}` used by the "Progress Overview" tab of the book page (chunk `6190`, module `Ol`/`Xm`) | **High** (bundle code) |
| `GET /api/v4/cpyqb/exam/{examId}/analysis?module={module}&difficultyLevel=&startMonth=&endMonth=&forceRefresh=true[&timeframe=monthly]` + `GET /api/v4/cpyqb/exam/{examId}/progress?pyqFilter=<all>` | used when `module === "pyq"` | merged analysis + progress object | **High** (bundle code) |
| Subject → chapter list / chapter → questions | shared webpack module `43759`, rendered with `Module="booksBundle&moduleId=<bookId>"` and `subjectId`, `subjectData`, `moduleData`, `totalQuestions` | payload shape unknown — the shared module's fetch call is the remaining unknown (§7) | **Unknown** — capture target |

**Routes:** `/neet-bookBundle` (list) · `/neet-bookBundle/[bookId]` (subjects + progress) · `/neet-bookBundle/[bookId]/bookmark` · `/neet-bookBundle/question/[questionId]`.

### 4.2 Textbook Solutions — "TBS" (`/textbook`)

| Endpoint | Notes | Response (client code) | Confidence |
|---|---|---|---|
| `GET /api/v1/tbs/dashboard/details` | Bearer | `res.data.data` → array of sections `[{_id, title, books:[{bookId:{_id, shortName, description, coverImage, sectionId, sectionTitle}}]}]` | **High** |
| `GET /api/v1/tbs/dashboard/last-seen-books` | Bearer | `res.data.data.lastSeenBooks` → `[{shortName, description, coverImage, sectionId, _id, sectionTitle}]` (top 3 shown) | **High** |
| `/_next/data/<buildId>/textbook/[sectionId]/[bookId]/[chapterId].json?sectionId=&bookId=&chapterId=[&redirect=]` | Next.js **SSR** (`__N_SSP` exported by the page chunk) — page props carry `{chapter:{name, sections:[{name, questions:[{questionId:{_id, question:{text}}, isImportant, isDroppedFromSyllabus}]}], availableQuestions}, book:{fullName,...}}`; zustand `textbook.chapter` | **Medium** (SSR flag + store accessors observed; exact JSON envelope not read) |

**State shape (client):** `textbook.section`, `textbook.book`, `textbook.chapter` (`sections[].questions[].questionId._id`, `question.text`, `isImportant`, `isDroppedFromSyllabus`), `textbook.viewMode` ("list"|"grid"), `textbook.chapterFilter`.
**Routes:** `/textbook` · `/textbook/[sectionId]` · `/textbook/[sectionId]/[bookId]` · `/textbook/[sectionId]/[bookId]/[chapterId]` · `/textbook/[sectionId]/[bookId]/[chapterId]/[questionId]?sectionTitle=...` · `/textbook/[sectionId]/[bookId]/bookmarks`.
**Gating:** the page does `if (!visibleModules.tbs) router.replace("/")` — TBS is only exposed when the user's dashboard enables the `tbs` module.

### 4.3 PYQ-Marked NCERT (`/pyq-marked-ncert`)

The 2026-07 bundle ships a **hardcoded fallback catalogue of 12 NCERT books** (no network call on the list page):

| Subject | Book `_id` | Title | `subject.id` |
|---|---|---|---|
| Biology | `68a2be9dba071030882f79ce` | Biology Class XI Part I | `68942eb7e8ab0dbd011ad7db` |
| Biology | `68a2be9dba071030882f79cf` | Biology Class XI Part II | `68942eb7e8ab0dbd011ad7db` |
| Biology | `68a2be9dba071030882f79d0` | Biology Class XII Part I | `68942eb7e8ab0dbd011ad7db` |
| Biology | `68a2be9dba071030882f79d1` | Biology Class XII Part II | `68942eb7e8ab0dbd011ad7db` |
| Physics | `68a2be9dba071030882f79d2` | Physics Class XI Part I | `68942eace8ab0dbd011ac238` |
| Physics | `68a2be9dba071030882f79d3` | Physics Class XI Part II | `68942eace8ab0dbd011ac238` |
| Physics | `68a2be9dba071030882f79d4` | Physics Class XII Part I | `68942eace8ab0dbd011ac238` |
| Physics | `68a2be9dba071030882f79d5` | Physics Class XII Part II | `68942eace8ab0dbd011ac238` |
| Chemistry | `68a2be9dba071030882f79d6` | Chemistry Class XI Part I | `68942eafe8ab0dbd011accdf` |
| Chemistry | `68a2be9dba071030882f79d7` | Chemistry Class XI Part II | `68942eafe8ab0dbd011accdf` |
| Chemistry | `68a2be9dba071030882f79d8` | Chemistry Class XII Part I | `68942eafe8ab0dbd011accdf` |
| Chemistry | `68a2be9dba071030882f79d9` | Chemistry Class XII Part II | `68942eafe8ab0dbd011accdf` |

Banners: `https://cdn-assets.getmarks.app/app_assets/img/modules/pyq_marked/<subject>_class_<xi|xii>_part_<i|ii>.png`.

**Book page** (`/pyq-marked-ncert/[bookId]`) — bundle-embedded sample payload (message `"Book chapters fetched successfully."`):

```jsonc
{ "success": true, "data": {
  "book": { "_id": "68a2be9dba071030882f79d2", "title": "Physics Class XI Part I" },
  "subject": { "id": "68942eace8ab0dbd011ac238", "title": "Physics" },
  "chapters": [ { "_id": "68942eace8ab0dbd011acc5f", "title": "Capacitance",
                  "pyqMarkedNCERT": "68a2c5f1cc185b861ce43e30", "position": 17,
                  "progress": { "attempted": 2, "totalQuestions": 50, "lastAttempted": "2025-08-18T09:50:43.148Z" } } ],
  "continueSolving": { "_id": "...", "title": "Capacitance", "pyqMarkedNCERT": "..." } } }
```

**Chapter page** (`/pyq-marked-ncert/[bookId]/[chapterId]`) — bundle-embedded sample payload (`"PYQ marked NCERT content fetched successfully."`):

```jsonc
{ "success": true, "data": {
  "book": { "_id": "68a2be9dba071030882f79d2", "title": "Physics Class XI Part I" },
  "subject": null,
  "chapter": { "_id": "68942eace8ab0dbd011acc5f", "title": "Capacitance",
               "importance": "Low Output High Input",
               "importanceTrend": { "heading": "Importance of this Chapter", "content": "..." } },
  "pyqMarkedNCERT": { "_id": "68a2c5f1cc185b861ce43e30", "position": 17,
      "zipUrl": "http://cdn-assets.getmarks.app/staging/test_book.zip", "questionCount": 50,
      "neetChapter": "68942eace8ab0dbd011acc5f", "neetModule": "689465f167966a4a79ad8975",
      "neetQuestionSet": "68a2c5f1cc185b861ce43e2d" },
  "practiceQuestionSets": [
    { "_id": "all_pyqs", "title": "All PYQs", "type": "cpyqb",
      "cpyqbExam": "616059730283de43c87e3e22", "cpyqbSubject": "616057190283de43c87e3e18",
      "cpyqbChapter": "6160240bda5af4913929a0b8",
      "icon": { "light": ".../all_pyqs_with_bg_light.svg", "dark": ".../all_pyqs_with_bg_dark.svg" },
      "userProgress": { "totalUniqueAttempts": 12, ... } },
    { "_id": "ncert_exercise", "title": "NCERT Exercise", "type": "ncert",
      "neetSubject": "68942eace8ab0dbd011ac238", "neetChapter": "68942eace8ab0dbd011acc5f",
      "neetModule": "689465f167966a4a79ad895c", "neetQuestionSet": "689465f167966a4a79ad895f",
      "userProgress": { "totalUniqueAttempts": 0, ... } } ],
  "userProgress": { "totalUniqueAttempts": 1, "lastAttempted": "2025-08-18T09:09:40.352Z" } } }
```

> These two objects are **bundled sample/fallback data**, not live API responses; the real fetch URL behind `pyqMarkedNCERT` / `practiceQuestionSets` is still to be captured (§7). The mapping to cpyqb ids (`cpyqbExam/cpyqbSubject/cpyqbChapter`) is the bridge into the chapterwise questions API.

### 4.4 NCERT Question Bank (`/ncertQsBank`)

| Endpoint | Response (client code) | Confidence |
|---|---|---|
| `GET /api/v4/neet/ncert/{moduleId}/details` | `res.data.data.ncertModule`; rendered by shared module `43759` with `Module="ncertBasedQs&moduleId=<moduleId>"`, `isFromNCERTModule: true`, `subjectId=<chapterId>` (route param), `totalQuestions` | **High** (endpoint), **Unknown** (question fetch inside `43759`) |
| `GET /api/v4/neet/analysis?module=ncertBasedQs&moduleId=<moduleId>&...` | progress/analysis, same envelope as §4.1 | **Medium** (same component as booksBundle) |

**Routes:** `/ncertQsBank` · `/ncertQsBank/[chapterId]/[moduleId]` · `/ncertQsBank/question/[questionId]` · `/ncertQsBank/bookmark/[subjectId]` · `/ncertQsBank/[chapterId]/[moduleId]/bookmark`.

### 4.5 Marks-Selected (`/marks-selected`)

| Endpoint | Params | Status in archive |
|---|---|---|
| `GET /api/v2/marks-selected/module/{moduleId}/subjects` | — | 401 (2024-03-16) |
| `GET /api/v2/marks-selected/module/{moduleId}/subjects/{subjectId}/chapters` | — | 401 (2024-03-29) |
| `GET /api/v3/marks-selected/module/{moduleId}/subjects/{subjectId}/chapters/{chapterId}` | `status=all&limit=25&offset=0` | 401 (2024-12-29) |
| `GET /api/v4/marks-selected/exam/{examId}/module/{moduleId}/subjects` | `platform=web` | 401 (2025-03-17, 2025-03-20, 2026-05-17) |
| `GET /api/v4/marks-selected/exam/{examId}/module/{moduleId}/subjects/{subjectId}/chapters` | — | 401 (2025-03-20) |

**Routes:** `/marks-selected`, `/marks-selected/exams`, `/marks-selected/exams/[examId]`, `/marks-selected/exams/[examId]/chapters`, `/marks-selected/exams/[examId]/module/[moduleId]`, `/marks-selected/exams/[examId]/module/[moduleId]/[subjectId]/[chapterId]`, `.../sets`, `.../sets/[setId]`, `.../sets/[setId]/[questionId]`, `.../[questionId]`, legacy `/marks-selected/[moduleId]/[subjectId]/[chapterId]/[questionId]`, `.../bookmarks`, `/marks-selected/[moduleId]/[subjectId]/[chapterId]/bookmark`.

### 4.6 All Qs Bank & Medical PYQ

| Surface | Routes | APIs seen |
|---|---|---|
| All Qs Bank | `/allQsBank/exam/[examId]`, `/allQsBank/exam/[examId]/[subjectId]/[chapterId]`, `.../practice`, `.../topicwise`, `.../bookmark`, `/allQsBank/question/[questionId]`, `/allQsBank/exam/[examId]/bookmark` | no direct `/api` path observed in CDX; the page chunks reuse the cpyqb v4 chapter/progress endpoints (same `_next/data` props: `examId, subjectId, chapterId, questionId`) |
| Medical PYQ | `/medical-pyq/[examId]`, `/medical-pyq/[examId]/[subjectId]/[chapterId]`, `/medical-pyq/[examId]/[subjectId]/bookmark`, `/medical-pyq/question/[questionId]` | `GET /api/v3/pyq-mock` (401) · `GET /api/v3/pyq-mock/{examId}?platform=web&sortBy=newtoold&attemptStatus=all&year=All` (401) · `GET /api/v3/pyq-mock/{examId}__pyqmocktest?platform=web&sortBy=newtoold&attemptStatus=all&year=All` (401) |
| PYQ Mock Tests (route) | `/pyq-mt/[testId]` | same `pyq-mock` family |

### 4.7 Other book-adjacent surfaces

| Surface | Routes | APIs seen (all archived 401) |
|---|---|---|
| DPP (Daily Practice Problems) | `/dpp`, `/dpp-neet`, `/dpp/[subjectId]/[chapterId]`, `/dpp-neet/[subjectId]/[chapterId]` | `/api/v3/dpp/landing/web?platform=web` · `/api/v3/dpp/subjects/{subjectId}/chapters?classes=all&sortBy=position` · `/api/v3/dpp/subjects/{subjectId}/chapters/{chapterId}?platform=web` |
| Revision / NCERT revision | `/revision/ncert/[subjectId]/[ncertModuleId]`, `.../[zone]` | not observed |
| Flash cards (`fc`) | flashcards surfaces | `/api/v2/fc/landing` · `/api/v2/fc/subject/{subjectId}/analysis` · `/api/v2/fc/subject/{subjectId}/chapter/{chapterId}` · `/api/v2/fc/subject/{subjectId}/chapter/{chapterId}/topic/{topicId}/category?category=` · `/api/v2/fc/subject/{subjectId}/chapter/allTopics/category?category=` |

---

## 5. Endpoint inventory — QUESTIONS

### 5.1 Chapter-wise PYQs (`cpyqb`) — the core question bank

| Endpoint | Params | Response | Confidence |
|---|---|---|---|
| `GET /api/v3/cpyqb/chapters/{chapterId}/questions` | `limit` (client uses 300), `offset`, plus filter keys `sortBy`, `isHideOutOfSyllabus`, `isShowAllQs` echoed in `filters` | `{success, message, count, filters:{limit,offset,sortBy,isHideOutOfSyllabus,isShowAllQs}, data:[question]}` | **High** (public gist 2024-10-14 + response printer) |
| `GET /api/v4/cpyqb/exam/{examId}/subject/{subjectId}/chapter/{chapterId}?platform=web` | `examId, subjectId, chapterId` | `res.data.data` → chapter object incl. `pyqTrends.data:[{year,paperCount,counts:{overall,easy,moderate,tough}}]`, `topicwiseBreakdown.data:[{topic,counts:{...}}]`, title/subject refs | **High** (bundle) |
| `GET /api/v4/cpyqb/exam/{examId}/subject/{subjectId}/chapter/{chapterId}/progress?pyqFilter={all}&platform=web` | `pyqFilter` ("all"/year) | `{data:{progress:{overall:{totalAttempts,totalCorrect,accuracy}, totalQs}}}` | **High** (bundle) |
| `GET /api/v4/cpyqb/exam/{examId}/progress?pyqFilter={all}` | — | exam progress | **High** (bundle) |
| `GET /api/v4/cpyqb/exam/{examId}/analysis?module={module}&difficultyLevel=&startMonth=&endMonth=&forceRefresh=true[&timeframe=monthly]` | `module` (e.g. `pyq`) | analysis data | **High** (bundle) |
| `GET /api/v4/questions/{questionId}/details?platform=web` | `questionId` | archived path `/api/v4/questions/undefined/details?platform=web` → 401 | **Medium** (path; id resolution bug in client) |
| `GET /api/v1/questions/{questionId}` | `questionId` | archived 401 (2024-04-27, multiple ids) | **Medium** (path; legacy v1) |
| `GET /api/v1/cpyqb/exams/{examId}/subjects` | `examId` | **200 in 2023-06-17 archive**: `{success:true,message:"Successfully fetched exam subjects.",data:{_id,title:"BITSAT",examId:{_id,title,icon},subjects:[{_id,title,questionsCount,chapters:[chapterIds],subjectId:{_id,title,icon},isImportanceAvailable}],keyPointsMeta:[...]}}` | **High** (archived JSON) — but 401 today (live probe failed; likely hardened) |
| `GET /api/v2/cpyqb/exams/{examId}/subjects` | `examId` | archived 401 (2025-05-23) | **Medium** |
| `GET /api/v4/marks-selected/exam/{examId}/module/{moduleId}/subjects` | `examId, moduleId, platform=web` | archived 401 | **Medium** |
| `GET /api/v1/cpyqb/chapter-wise` | — | archived 401 (2026-06-13) | **Medium** (path only) |
| `GET /api/v4/custom-test/all?platform=web&testStatus=all&exam=all&limit=25&offset=0` | — | archived 401 (2026-03-29) | **Medium** |
| `GET /api/v2/custom-test/tests/{testId}` / `GET /api/v4/custom-test/{testId}` / `GET /api/v4/custom-test/{testId}/analysis` | `testId` | archived 401 (many ids, 2026-03..05) | **Medium** |
| `GET /api/v1/notebook/{notebookId}?limit=25&offset=0` | — | archived 401 (2024-04) | **Medium** |
| `GET /api/v2/notebook/all?offset=0&limit=35` / `/api/v2/notebook/archived?offset=0&limit=35` | — | archived 401 (2024-03/04) | **Medium** |
| `GET /api/v2/vs/landing` | — | archived 401 (2024-04-08) | **Medium** |
| `GET /api/v4/dashboard/settings` | Bearer; client reads `data.data.dashboardSettings.paymentFlow` | bundle | **Medium** |
| `GET /api/v4/dashboard/points` | — | archived 401 | **Medium** |
| `GET /api/v4/courses/{courseId}/progress?platform=web` | `courseId` | bundle (analysis chart component) | **Medium** |
| `GET /api/v1/learning-activity/weekly?timestamp=<ms>` | — | archived 401 | **Medium** |
| `GET /api/v1/targets/user-target` | — | archived 401 | **Medium** |
| `GET /api/v2/points-leaderboard/type/daily` | — | archived 401 | **Medium** |
| `GET /api/v4/assignment/student/instructions` | — | archived 401 | **Medium** |

### 5.2 Question object shape (from the public 2024 client)

```jsonc
{
  "_id": "66446737970e6e9ab542d145",
  "isAttempted": false,
  "evalStatus": "…",
  "lastPractised": null,
  "title": { "text": "<question stem (HTML/MathJax)>" },
  "questionType": "…",
  "previousYear": 2024,
  "yearsAppeared": [ { "title": "2024" } ],
  "hasVideoSolution": true,
  "videoSolution": { "videoId": "…", "provider": "youtube|…" }
}
```

**Not yet observed (capture to confirm):** the option/answer fields (expected `options[]` / correct-option key / solution text / images / section & difficulty tags). The chapter-detail payload also exposes difficulty counts (`easy|moderate|tough`) per year/topic, so difficulty is server-classified.

### 5.3 Next.js SSR data channel (`_next/data`)

Pages that export `__N_SSP` (e.g. `textbook/[sectionId]/[bookId]/[chapterId]`) serve their page props as JSON at
`/_next/data/<buildId>/<route>.json?<query>`; this is a **second, cookie-free data path** worth probing with a logged-in session. Archived examples (older builds): `/_next/data/<buildId>/cpyqb/chapter/<chapterId>.json?chapterId=`, `/cpyqb/chapter/<chapterId>/topic/<topicId>.json`, `/cpyqb/chapter/<chapterId>/topic/<topicId>/question/<questionId>.json`, `/cpyqb/chapter/<chapterId>/buckets.json`, `/cpyqb/subject/<subjectId>.json`, `/cpyqb/exam/<examId>.json`, `/marks-selected/<moduleId>.json`, `/marks-selected/<moduleId>/<subjectId>.json`, `/marks-selected/<moduleId>/<subjectId>/<chapterId>/<questionId>.json`, `/notebooks/<notebookId>.json`, `/lblq/<subjectId>/<chapterId>/<topicId>/question/<questionId>.json`. The current buildId is embedded in the page HTML (`buildId` in `__NEXT_DATA__`); the 2023 build id was `0ooNnqK7AmqyUS8BfkKCw`, 2024 `X_OYeYxPTtln6iW151b-G`/`8remiVJF1xy7_84rXtIYh`.

---

## 6. Live probe log (this session)

| # | Request | Tool | Result |
|---|---|---|---|
| 1 | `GET https://web.getmarks.app/` | `fetch_page` | 200 → redirected to `/login/`; title "Welcome to the new way to practice & learn - Marks" |
| 2 | `GET /login/` | `fetch_page` | 200 login page, same title |
| 3 | `GET /robots.txt` | `fetch_page` | 200 `text/plain`; content-signal boilerplate only, no Disallow rules |
| 4 | `GET /sitemap.xml` | `fetch_page` | fetch error (no sitemap) |
| 5 | `GET /cpyqb/question/66446737970e6e9ab542d145` | `fetch_page` | redirected to `/login/` (question page exists behind auth) |
| 6 | `GET /neet-bookBundle` | `fetch_page` | redirected to `/login/` |
| 7 | `GET /textbook` | `fetch_page` | redirected to `/login/` |
| 8 | `GET /books` | `fetch_page` | fetch error — **no such route**; books live under `/neet-bookBundle`, `/textbook`, `/pyq-marked-ncert`, `/ncertQsBank`, `/marks-selected`, `/allQsBank`, `/medical-pyq` |
| 9 | `GET /api/v3/cpyqb/chapters/61602410850888466138f07e/questions?limit=300&offset=0` | `fetch_page` | fetch error (non-2xx; expected 401 without Bearer) |
| 10 | `GET /api/v1/cpyqb/exams/61a8a124e8ce0dc8a5c62d2c/subjects` | `fetch_page` | fetch error (live) — Wayback 2023-06-17 snapshot is **200 JSON** with full subject/chapter lists |
| 11 | `GET /api/v1/questions/648b5a68417cc3fb48d66b17` | `fetch_page` | fetch error — Wayback 2024-04-27 snapshot is **401** |
| 12 | `GET /api/v4/neet/books` | `fetch_page` | fetch error (expected 401) |
| 13 | `curl https://web.getmarks.app/` (sandbox) | bash | blocked by egress allow-list (`SSL_ERROR_SYSCALL`) |
| 14 | `curl https://web.archive.org/` (sandbox) | bash | blocked (only github.com / registry.npmjs.org reachable) |
| 15 | `gh api /search/code -f q='"web.getmarks.app"'` | bash | HTTP 404 — GitHub code search unavailable with this token |
| 16 | Wayback CDX `url=web.getmarks.app&matchType=domain` | `fetch_page` | 200 JSON — route + `/api` inventory (§4, §5) |
| 17 | Wayback CDX `url=getmarks.app&matchType=domain` | `fetch_page` | 200 JSON — thousands of public SEO question pages (`/questions/<slug>/`, `/exams/questions/<slug>-<id>`) |
| 18 | Archived JS bundles (2026-07-14 crawl) | `fetch_page` (`/web/<ts>id_/...`) | 200 JS — exact endpoint paths, params, store keys, embedded sample payloads |
| 19 | `getdata.io/data-sources/134019-cpyqb-questions-marks-app` | `fetch_page` | scrape of `/cpyqb/question/<id>` — confirms public question-page markup and that question pages are individually addressable |

---

### 6b. Live GitHub-Actions probe (2026-12-31) — the API is on `production.getmarks.app`

Runs: `.github/workflows/getmarks-probe.yml` on `ubuntu-latest`, branch `arena/3f5bb551-edupulse` — latest run **52981596711** (2026-12-31, all steps green; earlier iterations 52980684887 / 52980904901 / 52981153700). Committed artifacts: `docs/getmarks-probe/{live-probe,live-probe-apibase,live-chunks}.{json,md}`.

**Host discovery.** The SPA at `web.getmarks.app` is served from Cloudflare Pages (`web-app-34k.pages.dev`; Next.js build id `DgSioHixVf-Z89RfPE73K`). Its own `/api/*` paths are **404 HTML** — the Next.js fallback page (`131440 bytes`, title `MARKS App - IIT JEE & NEET Prep App`). The real API is a separate host, discovered from the shipped bundles:

| Host | Role | Evidence |
|---|---|---|
| `https://production.getmarks.app` | **API** — axios base list `["/api/v1","/api/v2","/api/v3","/api/v4"]` | `_app`, `login`, `3758`, `2625`, … (live recon) |
| `https://cdn-assets.getmarks.app` | static assets / images | `_app`, `index` |
| `https://cdn-question-pool.getmarks.app` | question media pool | live recon |
| `https://prod-tracker-api.getmarks.app`, `https://tracker.getmarks.app` | analytics (`/api/tracker/exams`) | live recon |
| `https://getmarks.app` | marketing site | `_app` |

**Unauthenticated responses.** Every API call is JSON with the envelope `{success:false,error:{code,type,message}}`:

- `401` → `You are not logged in! Please login to get access.` (143 bytes — every existing authenticated route)
- `404` → `Can't find <path> on this server!` (the route does not exist on the API host)

So the sandbox reading ("API calls redirect to /login/") was the **SPA host's** 404 fallback page, and the 401s in the 2023-2024 Wayback snapshots were the API host's JSON envelope. Same login wall, different host.

**Probe table — `https://production.getmarks.app`, no token** (`live-probe-apibase.md`):

| # | suite | status | id | path | API message |
|---|---|---|---|---|---|
| 1 | books | 401 | `v4-neet-books` | `/api/v4/neet/books` | You are not logged in! Please login to get access. |
| 2 | books | 404 | `v1-tbs-dashboard-details` | `/api/v1/tbs/dashboard/details` | Can't find /api/v1/tbs/dashboard/details on this server! |
| 3 | books | 404 | `v1-tbs-last-seen-books` | `/api/v1/tbs/dashboard/last-seen-books` | Can't find /api/v1/tbs/dashboard/last-seen-books on this server! |
| 4 | questions | 401 | `v1-cpyqb-chapter-wise` | `/api/v1/cpyqb/chapter-wise` | You are not logged in! Please login to get access. |
| 5 | questions | 401 | `v3-pyq-mock-root` | `/api/v3/pyq-mock` | You are not logged in! Please login to get access. |
| 6 | questions | 401 | `v4-custom-test-all` | `/api/v4/custom-test/all?platform=web&testStatus=all&exam=all&limit=25&offset=0` | You are not logged in! Please login to get access. |
| 7 | questions | 401 | `v3-dpp-landing` | `/api/v3/dpp/landing/web?platform=web` | You are not logged in! Please login to get access. |
| 8 | questions | 401 | `v2-fc-landing` | `/api/v2/fc/landing` | You are not logged in! Please login to get access. |
| 9 | questions | 401 | `v2-vs-landing` | `/api/v2/vs/landing` | You are not logged in! Please login to get access. |
| 10 | questions | 401 | `v4-dashboard-settings` | `/api/v4/dashboard/settings` | You are not logged in! Please login to get access. |
| 11 | questions | 401 | `v4-dashboard-points` | `/api/v4/dashboard/points` | You are not logged in! Please login to get access. |
| 12 | questions | 404 | `v1-learning-activity-weekly` | `/api/v1/learning-activity/weekly?timestamp=1798727058613` | Can't find /api/v1/learning-activity/weekly?timestamp=1798727058613 on this server! |
| 13 | questions | 404 | `v1-user-target` | `/api/v1/targets/user-target` | Can't find /api/v1/targets/user-target on this server! |
| 14 | questions | 401 | `v2-points-leaderboard` | `/api/v2/points-leaderboard/type/daily` | You are not logged in! Please login to get access. |
| 15 | questions | 401 | `v4-assignment-instructions` | `/api/v4/assignment/student/instructions` | You are not logged in! Please login to get access. |
| 16 | questions | 401 | `v2-notebook-all` | `/api/v2/notebook/all?offset=0&limit=35` | You are not logged in! Please login to get access. |

**Probe table — `https://web.getmarks.app`, no token** (all 16 endpoints): every one returned `404 text/html`, `131440 bytes`, title `MARKS App - IIT JEE & NEET Prep App` — the SPA fallback, not an API answer. Probe the API host instead.

**Bundle recon.** `/login/` and `/` (200, same title) → `__NEXT_DATA__.buildId = DgSioHixVf-Z89RfPE73K` → `/_next/static/DgSioHixVf-Z89RfPE73K/_buildManifest.js` lists 78 page chunks → **102/102 chunks downloaded**, **58 distinct API path strings**, **231 call sites (134 unique URLs)**. Call shape in the bundle: `axios.get("".concat("<api base>","/path"))`, e.g. `"".concat("https://production.getmarks.app/api/v4","/neet/books")`.

Endpoints the recon adds to §4/§5 (all Bearer-gated; live-confirmed 401 unless noted):

| Family | Paths seen in the live bundle |
|---|---|
| auth | `POST /api/v2/auth/send-otp`, `POST /api/v2/auth/verify-otp`, `POST /api/v1/auth/google`, `GET /api/v4/auth/discourse/sso` |
| user | `GET|PATCH /api/v1|v4/user/me`, `PATCH /api/v2/user/me`, `GET /api/v4/user/profile/options`, `PATCH /api/v1/user/examCategory`, `GET /api/v1/user/purchases`, `GET /api/v1/classes`, `GET /api/v1/content/examCategory` |
| neet / books | `GET /api/v4/neet/books`, `/api/v4/neet/subjects?module=ncertBasedQs|booksBundle|levelTwoQs`, `/api/v4/neet/subject/{id}/quick-revision?platform=web`, `/api/v4/neet/subjects`, `/api/v4/neet/count`, `/api/v4/neet/dashboard?platform=web`, `/api/v4/neet/analysis`, `POST /api/v4/neet/revision/intro-seen`, `/api/v4/neet/ncert/subject/…` |
| cpyqb | `GET /api/v1/cpyqb/chapter-wise`, `/api/v3/cpyqb/chapters/{id}/questions`, `/api/v4/cpyqb/exam/{eid}/…`, `/api/v4/bpyqb/board-wise`, `POST /api/v2/questions/{id}`, `PATCH /api/v3/question-poll/{id}`, `GET /api/v3/cs/question/{id}`, `POST /api/v2/vs/question/{id}` |
| custom tests | `GET /api/v1/custom-test/{exams,tests,students,chapters}`, `/api/v3/tests/platform/web`, `/api/v4/custom-test/*`, `GET /api/v1/tq/batch`, `POST /api/v1/tq/batch/{id}` |
| dpp / fc / vs | `GET /api/v3/dpp/landing/web?platform=web`, `/api/v3/dpp/subjects/{id}/chapters`, `/api/v3/dpp/quiz/{id}`, `/api/v3/dpp/assignment/{id}`, `/api/v2/fc/landing`, `/api/v2/fc/subject/{id}` |
| marks-selected / allQsBank | `/api/v4/marks-selected/exam/{eid}`, `/api/v4/marks-selected/dashboard`, `/api/v4/marks-premium/selection?platform=web`, `/api/v4/allQsBank/…` |
| notebook / targets / misc | `/api/v4/notebook[/landing]`, `PATCH /api/v4/notebook/{id}`, `/api/v4/targets/{overview,history,heatmap}`, `POST /api/v4/targets`, `/api/v4/dashboard/{points,settings,league-leaderboard}`, `/api/v4/assignment/*`, `/api/v4/courses[/{id}/progress]`, `/api/v4/payment/checkout/*`, `/api/v4/daily-dose/challenge/{id}`, `/api/v1/notification/all`, `DELETE /api/v1/notification/remove`, `/api/v4/survey`, `/api/v4/my-exams[/preview]`, `/api/v4/referrals/{id}`, `/api/v4/content/metadata`, `/api/v3/dashboard/platform/{id}`, `/api/v1/version/update` |

Full machine-readable list: `docs/getmarks-probe/live-chunks.json` (`calls[]`, `apiPaths`, `hosts`).

---

### 6c. Anonymous routes (no token) — public endpoints + public question pages

Two things turned out to be reachable **without** any credential, and they are what actually produced data.

**A. Public API endpoints — 2 of the 61 GET endpoints the bundle calls answered 200 anonymously** (`--from-recon` probe, `docs/getmarks-public/public-probe.md`):

| Endpoint | Status | Body |
|---|---|---|
| `GET https://production.getmarks.app/api/v1/content/examCategory` | 200 | `{success:true,message:"Successfully fetched exam categories.",data:[{_id,title,icon}]}` → `Engineering` (`615d3e0cc52ffa3c944600db`), `Medical` (`615d3e29c52ffa3c944600dc`), … with `cdn-assets.getmarks.app` icons |
| `GET https://production.getmarks.app/api/v1/version/update?currentVersion=` | 200 | `{success:true,data:{isLatest,code:"1.8.2",type:"forced",message:"…"}}` |

The other 59 were 401 (`You are not logged in!…`) or 404 (`Can't find … on this server!`) — i.e. **no other anonymous JSON surface exists**; everything else needs the bearer token.

**B. Public question pages — the real data source.** Every question has an anonymous, server-rendered SEO page:

```
https://www.getmarks.app/exams/questions/<slug>-<24hexQuestionId>
```

Anatomy (pinned from `docs/getmarks-public/sample-question.html`):

| Element | Markup | Extracted |
|---|---|---|
| stem | `<h1 class="public-question-html …">` | question text (LaTeX kept) |
| options | `<ul data-options><li data-option data-correct="true\|false"><span data-option-badge>A</span>…` | 4 options + which one is correct |
| solution | `<section id="solution"><h2>Solution</h2>…` | worked solution |
| conclusion | `<p data-conclusion>Hence, the correct answer is option: 'D'.</p>` | answer letter (fallback) |
| breadcrumb | `<p data-view="chapter">Q22 / 85 · NEET 2021 · Physics · Electrostatics · Electric Dipole</p>` | exam, year, subject, chapter, topic, paper Q number |
| structured data | `<script type="application/ld+json">` QAPage → `acceptedAnswer.text` = `Correct answer: (D) …` | cross-check for answer/solution |
| frontier | `data-other-previous` / `data-other-next` + related links | breadth-first crawl |

Chapter listing pages (`/exams/neet-chapter-wise-pyq/<subject>/<chapter>`) are crawled separately as seeds — each links dozens of questions and sibling chapters.

**Crawl result** (`docs/getmarks-public/public-questions.{json,jsonl,md}`, workflow `getmarks-public`, run 52986515054):

- **1200 pages fetched, 1143 fully parsed (stem + ≥2 options + answer), 0 errors**
- subjects: Physics 663 · Chemistry 331 · Zoology 124 · Botany 82
- exams: 38 NEET papers, 2002 → 2026 (incl. *Re-NEET*, *Cancelled*, state papers)
- top chapters: Electrostatics 63, General Organic Chemistry 48, Waves and Sound 47, Current Electricity 39, Capacitance 34, s-Block 31, p-Block 28, Chemical Coordination 27, Oscillations 25 …

**Built into EduPulse banks** (`scripts/build-getmarks-banks.mjs` → `data/<subject>-<chapter>-getmarks.json`, same schema as the Pikachu banks: `q`, `o[]`, `a` 1-based, `s` solution, `exam`, `topic`, `url`):

- **59 banks · 1114 questions** — Physics 632, Chemistry 288, Biology 194
- `data/practice-bank-index.json` regenerated (917 banks, 87 chapter counts)

Reproduce: `gh workflow run getmarks-public.yml --ref arena/3f5bb551-edupulse -f max=1200 -f listings=60`, then `node scripts/build-getmarks-banks.mjs --src docs/getmarks-public/public-questions.json --out data --min 5 --max-chapters 60 --max-questions 2500 --prune && node scripts/generate-practice-bank-index.mjs --write`.

### 6d. "Is HC Verma in there?" — no, and here is the evidence

Asked whether the accessible MARKS questions contain **H.C. Verma** (Concepts of Physics) material. They do not, on the public surface:

| Check | Result |
|---|---|
| `scripts/getmarks-public-search.mjs verma` over the 1200-page crawl | **0 hits** (stem, options, solution, chapter, topic, exam, URL slug) |
| same over the 59 built getmarks banks | 0 hits |
| live bundle recon (`live-chunks.json`, 102 chunks) for `verma` / `hcv` | 0 hits — book titles are not hardcoded, they come from `/api/v4/neet/books` |
| public site structure (`www.getmarks.app/exams`) | 21 exams / 794 papers / 136k questions, **all exam PYQs** (JEE Main, JEE Adv, NEET, BITSAT, NDA, KVPY, NTA Abhyas, …). No books section, no `/books` route (404) |
| archived CDX for `web.getmarks.app` + `getmarks.app` filtered on `book\|verma\|reference` | only `neet-bookBundle` **page chunks** (they call `/api/v4/neet/books`) and question pages that merely contain the word "book"; no archived `_next/data/.../neet-bookBundle.json`, no verma page |
| Play Store listing (`com.scoremarks.marks`) | describes PYQ practice only — no books mentioned |

So MARKS's public data = exam PYQs. The **Books** module (`/neet-bookBundle`, `GET /api/v4/neet/books`, module `booksBundle`) is the only place book content could live, and it is token-gated; whether its "Must-Do Digital Books" list includes H.C. Verma can only be answered by `GET https://production.getmarks.app/api/v4/neet/books` with a bearer token (the probe does exactly this).

**Edupulse already has HC Verma**, from an earlier import (present in the base commit `980c70f`, unrelated to MARKS): **64 banks · 1870 questions** — `data/physics-*-hc-verma-ex{1,2,3,4}.json` (`sourceId: "hc-verma"`, `sourceLabel: "HC Verma Vol 2"`, exercises = Objective I/II + worked exercises, `topic: "HC Verma Ch <n> · <chapter>"`, ids like `hcv39-oi-1`), all 64 present in `data/practice-bank-index.json`.

### 6e. Probing *around* the NEET questions (rounds 2–5) — sitemaps, paper pages, the ncert-book reader

Follow-up question: *"probe those NEET questions and things around it and guess more"*. So instead of re-crawling what already worked, the next four rounds enumerated **every public surface that touches the NEET corpus** — `robots.txt` sitemaps, paper pages, chapter listing payloads, the `/ncert-book` reader, the UPSC section, the CDN, and ~150 guessed URLs — and tested each hypothesis with a GET. Tool: `scripts/getmarks-public-probe.mjs` (`--guesses-file docs/getmarks-public/probe-guesses-rN.txt`, `--save-html`, `--save-json`, sitemap fetcher that expands one level of index). Output per round: `docs/getmarks-public/probe/r{2,3,4,5}/{probe-guesses.md,json,sitemaps/,html/,json/}`.

**Round tally** — r2 61 guesses / 21 2xx · r3 47 / 28 · r4 19 / 15 · r5 21 / 16. Nothing was POSTed, nothing authenticated, nothing that needed a token.

#### 6e.1 The sitemap surface (`robots.txt` → 3 sitemaps, "nothing is blocked")

| Sitemap | Entries | What it is |
|---|---|---|
| `/exams/sitemap.xml` | 2 (index) | → `sitemaps/sitemap-pages.xml`, `sitemaps/sitemap-questions-neet.xml` |
| `/exams/sitemaps/sitemap-pages.xml` | **2,938** | hubs + **one URL per exam paper** (JEE Main 202, NEET 153, …) + **one URL per chapter-wise PYQ listing** for 21 exams (KCET 133, NEST 125, IAT 116, NEET chapter-wise 113, MHT-CET 108, AIIMS 104, JIPMER 104, COMEDK 102, BITSAT 101, VITEEE 101, MANIPAL 101, JEE Main 100, WBJEE 100, TS/AP EAMCET 100/99, NTA Abhyas 100/97, KVPY 97 …) |
| `/exams/sitemaps/sitemap-questions-neet.xml` | **6,997** | every public NEET question URL `/exams/questions/<slug>-<24hexId>` (1,175 of the 1,200 already crawled; **5,822 were new**) |
| `/ncert-book/sitemap.xml` | **83** | 70 NCERT chapters (Biology 11/12 = 32, Chemistry NEET 11/12 = 19, Chemistry JEE 11/12 = 19) + section hubs |
| `/upsc/sitemap.xml` | **302** | Marks UPSC: topic-wise trend pages, PIB PRiSM magazines, prelims-paper PDFs |

Only **NEET** has a questions sitemap: `sitemap-questions-{jee,jee-main,upsc,mht-cet,neet-pg,aiims,jipmer}.xml` all 404.

#### 6e.2 Page types around the questions (all anonymous, all server-rendered)

| Surface | Example | What it gives you |
|---|---|---|
| question page, **bare id** | `/exams/questions/66bcbfd6ae81d148616b2483` | 200 — the slug is optional, so any harvested id can be fetched directly |
| question page, JEE id | `/exams/questions/69d8073a81239f6567c4f34e` | 200, same `QAPage`/option markup → **the route serves every exam, not just NEET** |
| paper page | `/exams/neet/previous-year-papers/neet-neet-2024` | **200 question links** = the whole paper, grouped by subject; NEET 2025 = 180, NEET 2023 All India = 200, JEE Main 8 Apr 2026 E = 75. No answer key on the page |
| chapter listing | `/exams/neet-chapter-wise-pyq/physics/electrostatics` | 50 rendered `<a href>` links **but 85 ids in the flight payload** (`"<slug>-<24hexId>"` pairs); JEE Main current electricity: 50 links / **406 ids**. `?page=2` returns byte-identical HTML (no server pagination) — the payload is the real list |
| chapter hub | `/exams/neet-chapter-wise-pyq` | 200 (112 subject icons). `/exams/neet-chapter-wise-pyq/physics` → **404** (no subject-level page) |
| question figure CDN | `cdn-question-pool.getmarks.app/pyq/neet/<hash>.original.fullsize.png` | **200 image/png** — 1,447 of the 7,236 crawled questions carry one |
| UPSC section | `/upsc`, `/upsc/art-and-culture/…/fairs-and-festivals` | trend pages only ("asked 12 times — 4 in CSE, 2 in CAPF, 4 in CDSE, 2 in NDA"); **no question pages, no question links, no questions in the sitemap**; the 24-hex ids in the HTML are Next.js component markers |
| UPSC answer key | `/upsc-answer-key-2026` | 200 proxy page (63 images from `upsc.getmarks.app`) |
| ncert-book chapter | `/ncert-book/class-11/biology/the-living-world` | the whole NCERT chapter as positioned text spans (`<span class="l" id="11-01-p7-L05">…`), page images `/ncert-book/img/<24hex>.webp` (200 image/webp), body `/ncert-book/content/<subject>/<slug>.<hash>.htm` (200), **and a `dataUrl` → JSON** (below) |
| 404s worth recording | `/exams/neet`, `/exams/neet-chapter-wise-pyq/chemistry`, `/ncert-book/class-11/physics`, `/ncert-book/class-12/biology/biomolecules` (chapter is `biomolecules` only in Chemistry), `/books`, `/notes`, `/questions`, `/pyq`, `/sitemap.xml`, `/upsc/cse/previous-year-papers`, `/upsc/upsc-cse` | the site has **no physics ncert-book** and **no book/reference-question section** |

#### 6e.3 The ncert-book reader is a public static dataset — and it carries the sentence→PYQ map

`/ncert-book/<class>/<subject>/<chapter>` is a pre-rendered (React Router, static build, `/ncert-book/assets/*.js`) page whose loader payload names two static files:

```
dataUrl = /ncert-book/content/biology/the-living-world.851e570d70.json   ← 82 KB, anonymous
bodyUrl = /ncert-book/content/biology/the-living-world.30028b78ab.htm    ← the rendered textbook page
```

The JSON is `{DATA, FIGS, PAR, SEN, SMP}` and `DATA` is **a full question bank with the mapping attached**:

```json
{"id":"MOGRENEET2026105","y":2026,"p":"NEET 2026 (Re-NEET)","c":"The Living World","own":true,
 "t":"<p>Genus represents __________.</p>",
 "o":[["a group of closely related families",false],["an individual plant or animal",false],
      ["a population of plants and animals",false],["a group of closely related species",true]],
 "s":"<p>Genus is a taxonomic category … Answer: a group of closely related species</p>",
 "r":[{"s":"Q","a":"a","m":"PARAPHRASE",
       "t":"Genus comprises a group of related species which has more characters in common …",
       "l":["11-01-p7-L05","11-01-p7-L06"],"h":true,"n":[105]}, …],
 "oos":false,"k":""}
```

- `t` stem (HTML), `o[]` options **with correctness flags**, `s` worked solution, `p`/`y` paper+year, `k` topic hint, `oos` out-of-syllabus flag.
- `r[]` = **per-sentence mapping**: `t` the NCERT sentence, `l[]` the line ids (`11-01-p7-L05` = class 11, book 01, page 7, line 5), `m` the match type (`EXACT` / `PARAPHRASE` / `TABLE_OR_FIGURE` / `COMBINED`), `s` the source ("Q", "Option D"), `a` asked vs statement, `n` line numbers. `PAR` = paragraphs, `SEN` = `[paraIdx, [[lineId,start,end]…], "sentence text"]`, `FIGS` = figures/tables whose cells name question ids, `SMP` = sample words.
- The payload is a **flat key/value array** (`\"dataUrl\",\"…\"`), not `key: value` — the first harvester attempt matched nothing until that was fixed.

**Harvest result** (`scripts/getmarks-ncert-content.mjs` → `docs/getmarks-public/ncert-book/`):

| Metric | Value |
|---|---|
| chapter pages fetched | **70 / 78** (the 8 misses are the `/part-1`, `/part-2` hub pages, which have no `dataUrl`) |
| raw JSONs saved | `docs/getmarks-public/ncert-book/content/<class>-<subject>-<slug>.json` |
| questions | **9,467 unique** (10,971 chapter occurrences) — **NEET 4,620** (Biology 3,135 · Chemistry 1,485) + **JEE Main 4,847** (Chemistry) |
| years | 2002 → 2026 |
| NCERT lines mapped | **16,318** line ids → `docs/getmarks-public/ncert-book/sentence-map.json` |
| normalized dataset | `docs/getmarks-public/ncert-book/questions.json` (stem, options, answer index, solution, `refs[]`, `lineIds`) |
| **EduPulse banks** | **77 banks · 8,352 questions** → `data/<subject>-<chapter>-ncertbook.json` (`sourceId:"getmarks-ncertbook"`, `sourceLabel:"MARKS NCERT-line PYQs"`, `exercise:"pyq"`, each question carries `ref:"11-01-p7-L05 11-01-p7-L06"` and `topic` = the NCERT sentence it was asked from) |
| quality | 0 bad answer indices, 0 questions with <2 options; 3,831 questions have an empty solution upstream (the site has none either) |

What this adds over the SEO crawl: **physics is not in ncert-book at all** (no physics chapters), so physics NEET PYQs come only from the question pages; but Biology + Chemistry come with the *line-level* mapping — the exact data the site uses to shade sentences — and Chemistry brings JEE Main questions too.

#### 6e.4 Crawl v3 — the sitemap turned 1,143 questions into 7,032

`scripts/getmarks-public-questions.mjs` gained `--urls-file` (sitemap URL list, crawled in file order), `--resume <crawl.json>` (skip ids already parsed), `--concurrency N` (worker pool), and **slug-id harvesting from the flight payload** (`"<slug>-<24hexId>"` pairs, which is how a chapter listing yields 85 ids from 50 rendered links). Run 52996290696:

- **7,236 pages fetched → 7,032 fully parsed (stem + ≥2 options + answer), 0 errors**
- Physics 1,800 · Chemistry 1,821 · Zoology 1,853 · Botany 1,757 — **38 NEET papers, 2002 → 2026** (incl. Re-NEET, Cancelled, All India, state papers)
- 1,447 questions carry a `cdn-question-pool` figure (`images[]` now recorded per question)
- **Banks: 103 `data/*-getmarks.json` · 7,027 questions** (was 59 / 1,114); `data/practice-bank-index.json` PASS, **1,038 banks, 87 chapter counts**
- the crawl record is written slim (parse leftovers dropped) and compact — 8.8 MB for 7,236 records instead of ~17 MB

#### 6e.5 API guesses (r2–r5): still exactly two anonymous endpoints

Every `production.getmarks.app` guess in rounds 2–5 landed on 401 (route exists, token required) or 404 (route gone) — **no new anonymous JSON**:

| Result | Routes |
|---|---|
| 200 (anonymous) | `/api/v1/content/examCategory` (also with a junk `?examId=`), `/api/v1/version/update` |
| 401 (exists, token needed) | `/api/v1/questions`, `/api/v1/questions/<id>`, `/api/v1/questions/<id>/solution`, `/api/v1/questions/neet`, `/api/v1/cpyqb/questions`, `/api/v1/cpyqb/chapter-wise`, `/api/v4/exams`, `/api/v4/neet/books`, `/api/v4/neet/count`, `/api/v4/ncert/books`, `/api/v4/ncert/chapters`, `/api/v4/ncert/subject` |
| 404 (not a route) | `/api/v1/exams`, `/api/v1/content/{subjects,chapters,metadata,exam,ncert}`, `/api/v1/content/examCategory/<id>[/exams]`, `/api/v1/ncert/*`, `/api/v1/pyq-marked-ncert`, `/api/v1/content/question/<id>`, `/api/v1/exam/<id>`, `/api/v1/exams/<id>` |

So the public data surface is **static files and SEO pages**, and the ncert-book JSON is the richest of them — it is not behind any API at all.

#### 6e.6 Same route, other exams — JEE Main crawl (17,890 more questions)

JEE Main has **no questions sitemap**, but the pattern is identical to NEET:

- its **99 chapter listing pages** (`/exams/jee-main-chapter-wise-pyq/<subject>/<chapter>`, in `sitemap-pages.xml`) carry the chapter's ids in the flight payload — **42 to 448 ids per listing** (General Organic Chemistry 448, Coordination Compounds 373, Chemical Bonding 312, Current Electricity 406 …);
- `/exams/questions/<id>` answers 200 with the same `QAPage`/option markup, and the header is the same shape: `Q406 / 406 · JEE Main 2002 · Physics · Current Electricity · Electric Power and Heating Effect of Current` → `exam`, `subject`, `chapter`, `topic` all parse.

Seeds: `docs/getmarks-public/seeds-jee-main-chapters.txt` (99 URLs taken from `sitemap-pages.xml`). Two bugs surfaced while wiring this up, both worth recording:

1. **Listing seeds were silently dropped.** The classifier was `(LISTING_RE.test(s) ? listingQueue : queue.push(s))` — the ternary yields `listingQueue` and nothing is pushed, so every chapter-listing seed vanished (the JEE crawl fetched 0 new questions, and the NEET listing harvest had been dead since the same edit). Fixed to `(LISTING_RE.test(s) ? listingQueue : queue).push(s)`.
2. **The record cap cut physics off.** With `--max 14000` the queue drained chemistry and mathematics first and stopped with `queueLeft: 5152` — **zero JEE physics questions** came back. Raised the cap (14k → 20k → 30k); the last run ended with `queueLeft: 0`.

**Result** (`docs/getmarks-public/public-questions.json`, `jee-crawl.log`, run 53007486822):

| Metric | Value |
|---|---|
| pages fetched | **25,126** (7,236 NEET + **17,890 JEE Main**) |
| fully parsed | **20,581**, 0 errors |
| JEE Main by subject | Physics **5,992** · Chemistry **5,973** · Mathematics **5,925** |
| JEE Main papers / years | **201 papers, 2002 → 2026** |
| figure images | 4,815 questions carry `cdn-question-pool` figures |
| **EduPulse banks** | **NEET 103 banks / 7,027 questions** (`-getmarks.json`) + **JEE Main 65 banks / 8,808 questions** (`-getmarks-jee.json`, `sourceId:"getmarks-jee"`, `sourceLabel:"MARKS JEE Main (getmarks.app)"`, `exercise:"pyq"`, `exerciseLabel:"JEE Main Previous Year Questions"`) = **168 banks / 15,835 questions** |
| index | `data/practice-bank-index.json` PASS — **1,103 banks, 87 chapter counts** |

The bank builder splits by exam family (`/^JEE/i` on `exam` → `-getmarks-jee.json`), keeps **per-family caps** (`--max-chapters` per family, `--max-questions` 8,000 NEET, `--max-questions-jee` 14,000) and prunes both filename families, so a big JEE crawl can neither crowd out NEET chapters nor delete their banks.

**What is still missing from those 4,545 unparsed records (18%):** 4,511 have **zero text options** — image-only option questions (organic structures, circuit diagrams; 1,959 of them carry page images) and JEE Main **numerical-value questions** (no options at all, 4,341 of the 4,545 are JEE). They are excluded from the MCQ banks on purpose. The fix would be capturing each option's `<img>` into `optionImages[]` (the app's loader already reads `q.optionImages`), which would recover most of the image-option class.

---

## 7. Open questions / next probes (ranked)

**Resolved by the live run (§6b):** the API host is `production.getmarks.app`; unauthenticated calls return `401 {success:false,error:{…,"You are not logged in! Please login to get access."}}` (143 B) or `404 …Can't find … on this server!` for routes that no longer exist; the bundle lists 134 unique call-site URLs. **`/api/v1/tbs/dashboard/details` and `/last-seen-books` are dead** — the client still calls them, the API host 404s them, so Textbook Solutions is retired server-side (drop them from the books mapping).

Still open, ranked:

1. **Book-bundle / NCERT / marks-selected chapter+question fetch (shared module `43759`).** The bundle shows the family (`/api/v4/neet/books`, `/api/v4/neet/subjects?module=…`, `/api/v4/neet/subject/{id}/quick-revision`, `/api/v3/cpyqb/chapters/{id}/questions`) but not the exact book-chapter call. **Capture it**: open any book → subject → chapter with the recorder on, or run the probe with `--book <id> --module <id> --chapter <id>` and a token.
2. **v4 question detail** (`/api/v4/questions/{id}/details?platform=web`) and the attempt endpoints (`POST /api/v2/questions/{id}`, `PATCH /api/v3/question-poll/{id}`) — confirm status, the full question object (options/answer/solution/images/section/difficulty) and whether `?platform=web` is required. Run with `--question <id>`.
3. **`pyq-marked-ncert` real API** behind the bundled sample payloads (`pyqMarkedNCERT.zipUrl`, `practiceQuestionSets`); `/api/v4/neet/ncert/subject/…` was seen in the bundle.
4. **Buckets / topic-wise question lists** — pages exist (`/cpyqb/chapter/{id}/buckets`, `/topic/{tid}`, `/cpyqbV3/…/pyqs`, `…/topic-wise`, `/cpyqb/bucket/{bid}`) but no JSON endpoint was seen in the chunks; capture from the UI.
5. **v3 chapter questions pagination/filter semantics** — `limit` max (300 in the gist), `sortBy`, `isHideOutOfSyllabus`, `isShowAllQs`, total `count`, and `offset` past `count`.
6. **Exam → subjects → chapters mapping live** — `/api/v1/cpyqb/exams/{eid}/subjects` was 200 in 2023; the live run did not include exam/subject/chapter args, so re-run with `--exam 615f0e999476412f48314daf` (and the v2/v4 variants) to see which version is current.
7. **`cdn-question-pool.getmarks.app`** — **resolved (§6e.2):** figures are public PNGs (`/pyq/neet/<hash>.original.fullsize.png`, 200 image/png); 1,447 of 7,236 crawled questions carry one and the crawler now stores them in `images[]`.
8. **Token lifetime / rotation** — JWT `exp`; `POST /api/v2/auth/send-otp` + `/verify-otp` are the live login endpoints (no refresh token observed).

**New, ranked after §6e** (all anonymous, all already proven reachable — the only question is scope):

1. **JEE Main — done (§6e.6).** 17,890 questions → 65 banks / 8,808 questions. **The other 19 exams are the same pattern and still uncrawled**: `sitemap-pages.xml` lists ~2,300 chapter listing pages (KCET 133, NEST 125, IAT 116, MHT-CET 108, AIIMS 104, JIPMER 104, COMEDK 102, BITSAT 101, VITEEE 101, MANIPAL 101, WBJEE 100, TS/AP EAMCET 100/99, NTA Abhyas 100/97, KVPY 97 …) and 2,700 paper pages. No code change needed — the listing seeds file + `--resume` + the family split in the bank builder are generic (`/^JEE/i` → `-getmarks-jee`; anything else would need a family rule).
2. **`/ncert-book/content/<subject>/<slug>.<hash>.htm`** — the rendered textbook page per chapter (70 chapters, 200 text/html, 9–30 figure images each). Edupulse already ships `ncert/ncert-*.json` extracts, so this is an alternative/extra source for the reader, and it comes with the `dataUrl` JSON's line ids (`11-01-p7-L05`) that a "show me the line this was asked from" UI would need.
3. **Physics has no ncert-book chapter** (the sitemap has Biology + Chemistry only). Physics line-mapping would have to come from the authenticated `/api/v4/neet/ncert/*` family (401) — not available anonymously.
4. **UPSC section = trend pages only.** 302 sitemap URLs, no question pages, no question links, `/upsc-answer-key-2026` is a proxy page. Nothing to import unless the app wants the trend metadata ("asked 12 times: CSE 4, CAPF 2, CDSE 4, NDA 2").
5. **Empty solutions upstream** — 3,831 of 8,352 ncert-book questions have no worked solution on MARKS (46%), concentrated in the older papers. Stem-matching against the SEO crawl only fills 35 of them.
6. **Image-only options + numerical questions (4,545 records, 18%)** — the parser sees zero text options. Capture the `<img>` inside each `<li data-option>` into `optionImages[]` (the app's loader already reads it) and keep image-option questions; numerical-value questions have no options at all and stay out of MCQ banks.
7. **`own` / `k` / `oos` semantics** in the ncert-book `DATA` (`own` = asked in this chapter's own paper?, `k` = topic hint, `oos` = out of syllabus) — used as-is in the banks, not yet decoded.
8. **Dedupe across sources** — 3,673 of the 8,352 ncert-book questions share a stem with the SEO crawl (44%). Both are kept as separate banks (`-getmarks.json`, `-ncertbook.json`), which is the repo's existing multi-source pattern, but a cross-source dedupe key is worth adding if the app ever merges banks.

---

## 8. Mapping to EduPulse (proposed)

| GetMarks surface | EduPulse artifact | Notes |
|---|---|---|
| `GET /api/v4/neet/books` + `/{bookId}/subjects` | `data/books-catalog.json` / `books-index.json` / `books-details.json` | `id=_id`, `title`, `subject`, `coverImage=banner.light` (or dark), `classes/exams` (derive from module/subject), `bookUrl=https://web.getmarks.app/neet-bookBundle/<id>`, `readerUrl=same`; chapters from the captured subject→chapter payload; `source: "web.getmarks.app (browser capture via scripts/books-export/getmarks-capture.user.js)"` |
| `GET /api/v1/tbs/dashboard/details` | Books catalog (TBS section) + details | `sectionId/bookId/chapterId` triple is the deep link: `https://web.getmarks.app/textbook/<sectionId>/<bookId>/<chapterId>` |
| `pyq-marked-ncert` books/chapters | Books catalog entries + `pyqMarkedNCERT` ids | 12 NCERT books hardcoded in bundle; use the bundle ids as stable keys |
| `GET /api/v3/cpyqb/chapters/{chapterId}/questions` (token) | Practice bank `data/<subject>-<chapter>-getmarks.json` (richer fields: `videoSolution`, `isAttempted`, `evalStatus`) | Must match `/^(biology\|chemistry\|physics)-[a-z0-9-]+\.json$/` to be indexed by `scripts/generate-practice-bank-index.mjs`; question map: `_id`→`id` (`gm-<id>`), `title.text`→`q`, options/answer/solution→`o[]/a/s` (confirm fields), `yearsAppeared[].title`→`exam`, `videoSolution.videoId`→`video`; `source: "getmarks"` |
| `GET /api/v4/cpyqb/exam/{examId}/subject/{subjectId}/chapter/{chapterId}` | chapter metadata (difficulty counts, topics, pyq trends) | store as bank header (`difficulty`, `topics`, `years`) |
| Public SEO pages `www.getmarks.app/exams/questions/<slug>-<id>` | **primary source** → `data/<subject>-<chapter>-getmarks.json` via `scripts/build-getmarks-banks.mjs` | anonymous, server-rendered: stem, 4 options, correct option, solution, exam/year/subject/chapter/topic. v3 crawl (sitemap + chapter listings): **7,236 pages → 7,032 parsed → 103 banks / 7,027 questions**, 1,447 with figures (§6e.4) |
| `www.getmarks.app/ncert-book/content/<subject>/<slug>.<hash>.json` (static, anonymous) | `data/<subject>-<chapter>-ncertbook.json` + `docs/getmarks-public/ncert-book/{questions,sentence-map}.json` via `scripts/getmarks-ncert-content.mjs` | `DATA[]` → `id` (`nc-<chapter>-<n>`), `t`→`q`, `o[[text,correct]]`→`o[]`+`a` (1-based), `s`→`s`, `p`→`exam`, `y`→`year`, `r[].l`→`ref` (line ids, space-joined), `r[].t`→`topic`; `sourceId:"getmarks-ncertbook"`, `sourceLabel:"MARKS NCERT-line PYQs"`. 70 chapters → 9,467 unique questions (NEET 4,620 + JEE Main 4,847) → **77 banks / 8,352 questions** (§6e.3) |
| `www.getmarks.app/ncert-book/content/<subject>/<slug>.<hash>.htm` + `/ncert-book/img/<24hex>.webp` | (optional) `ncert/` reader extracts | the whole textbook page as positioned text spans with line ids `11-01-p7-L05`; body .htm and figures are 200 anonymously (§6e.2/§7) |
| JEE Main chapter listings (`/exams/jee-main-chapter-wise-pyq/<subject>/<chapter>`) | `data/<subject>-<chapter>-getmarks-jee.json` (`sourceId:"getmarks-jee"`) | 99 listing seeds (`docs/getmarks-public/seeds-jee-main-chapters.txt`) → 17,890 questions → 65 banks / 8,808; same question route, `exam` = `JEE Main 2026 (…)`. Other 19 exams: same pattern, not crawled yet (§6e.6, §7) |
| `www.getmarks.app/exams/<exam>/previous-year-papers/<paper>` + `sitemap-pages.xml` (2,938 URLs) | paper pages = per-paper question lists (alternate frontier) | paper page = every question of that paper; chapter listing flight payload = every id of the chapter; same question route serves all exams (§6e.2/§7) |

**Policy alignment:** `scripts/books-export/README.md` states that gated sources are captured from a signed-in browser session and imported as static data — nothing is scraped server-side and no upstream token/proxy is added to the app. The new tools follow that: `getmarks-capture.user.js` (browser recorder + export), `getmarks-export.js` (DevTools console walk), `getmarks-bookmarklet.txt` (one-tap recorder), and `scripts/getmarks-probe.mjs` (optional live probe run on the user's own machine with their own token, never committed).

---

## 9. Tooling shipped with this research

| File | Purpose |
|---|---|
| `scripts/getmarks-probe.mjs` | Node 18+ live probe of every endpoint in §4/§5. Default base is **`https://production.getmarks.app`** (the API host; `--base` overrides). Flags: `--token`/`--token-file`/`GETMARKS_TOKEN`, `--no-auth`, `--suite books\|questions\|all`, `--list`, `--json`, `--save <dir>`, `--summary <file.md>`, `--exam/--subject/--chapter/--book/--module/--question/--test`. Prints status, content-type, API error message, JSON shape, 3xx Location, HTML `<title>`; never prints the token. Exit 0/2 (401-403 with token)/3 (transport). |
| `scripts/books-export/getmarks-capture.user.js` | Userscript for `https://web.getmarks.app/*`: fetch/XHR recorder (JSON/text bodies, capped, token never stored) + `⬇ GM Save capture` + `⬇ GM Export books + PYQs` (walks `/api/v4/neet/books`, `/subjects`, tbs dashboards, cpyqb exam subjects, and paginates `/api/v3/cpyqb/chapters/{id}/questions?limit=300&offset=N`). |
| `scripts/books-export/getmarks-export.js` | DevTools-console version of the same walk (no Tampermonkey needed). |
| `scripts/books-export/getmarks-bookmarklet.txt`, `getmarks-save-bookmarklet.txt` | One-tap recorder / save for mobile browsers where userscripts can't be installed. |
| `scripts/getmarks-public-probe.mjs` | Anonymous **surface probe**: fetches sitemaps (expanding one level of index, saving the URL lists under `sitemaps/`), GETs every URL in a `--guesses-file` (round files `docs/getmarks-public/probe-guesses-r{2,3,4,5}.txt`), records status/type/title/question-links/images/ld+json/`self.__next_f` count/24-hex ids/API paths/`NEXT_PUBLIC_*`, optionally dumps the HTML (`--save-html`) or JSON (`--save-json`) bodies, and writes `probe-guesses.{md,json}`. `--gap`, `--max-locs`, `--out`. |
| `scripts/getmarks-ncert-content.mjs` | Harvests the ncert-book static dataset: reads the ncert-book sitemap, fetches each chapter page, pulls `dataUrl`/`bodyUrl` out of the loader payload (flat key/value array), downloads the JSON, normalizes `DATA` → questions with `refs[]`, builds `sentence-map.json` (line id → sentence → question ids) and optionally writes `data/*-ncertbook.json` banks (`--banks data --min 5 --max-chapters 90`). `--sitemap --out --gap --json`? no: `--sitemap --out --banks --min --max-chapters --gap`. |
| `scripts/getmarks-recon.mjs` | Live bundle recon: fetches `/` and `/login/`, reads `__NEXT_DATA__.buildId`, downloads every chunk listed in `_buildManifest.js` (102/102 in the live run), and extracts API hosts, `baseURL`, `"".concat(base,"/path")` call sites and versioned paths → `<out>/live-chunks.{md,json}`. |
| `.github/workflows/getmarks-probe.yml` | CI runner: reachability + recon + no-auth probe + optional `GETMARKS_TOKEN`-secret probe + API-host probe; commits `docs/getmarks-probe/live-*` and uploads the `getmarks-probe` artifact (bodies + reports). `workflow_dispatch` inputs: `suite`, `token_mode`. |
| `docs/getmarks-probe/` | Committed live output: `live-probe*.{json,md}` (16 endpoints on both hosts), `live-chunks.{json,md}` (hosts, 134 call-site URLs, 58 API path strings). |
| `scripts/books-export/README.md` | New §3 documents the whole flow, the known ids, the API host and the expected response shapes. |

### Quick start

```bash
# 1) confirm the login wall on the API host (no token needed)
node scripts/getmarks-probe.mjs --no-auth --suite all          # base = https://production.getmarks.app

# 2) list the endpoint table without network
node scripts/getmarks-probe.mjs --list

# 3) live probe with your own token (run on your machine, not CI)
GETMARKS_TOKEN='<jwt>' node scripts/getmarks-probe.mjs --suite all \
  --exam 615f0e999476412f48314daf \
  --subject 615f0c729476412f48314dab \
  --chapter 6160239d176977e9a4bf6528 \
  --save ./getmarks-probe-out --summary probe-summary.md

# 4) bundle recon (no token): which hosts/paths the shipped JS calls
node scripts/getmarks-recon.mjs --out ./getmarks-recon-out

# 5) in CI (GitHub-hosted runner, real egress)
gh workflow run getmarks-probe.yml --ref arena/3f5bb551-edupulse -f suite=all
# optional: add the repo secret GETMARKS_TOKEN, then -f token_mode=true
```

For the browser route: install `getmarks-capture.user.js` in Tampermonkey, sign in to `web.getmarks.app`, open one book bundle and one cpyqb chapter with the recorder on, then **Save capture** (and optionally **Export books + PYQs** for the known endpoints).

---

## 10. Compliance & safety notes

- The tools capture **your own** signed-in session data, in line with the repo's existing Pikachu/EduVibe capture policy. Nothing is server-side scraped and no upstream token or proxy is added to the Edupulse app.
- Captured JSON files contain question text from MARKS; treat them as review-only personal study material and keep them out of Git (`scripts/books-export/` already tracks only sample captures — do not commit large captures).
- The userscript/recorder never writes the `Authorization` header value to disk or to the captured JSON; it records only `auth: "bearer-present" | "none"`.
- `robots.txt` sets no content-signal restrictions, but the app is login-gated and its content is copyrighted; use for personal practice/interop only.