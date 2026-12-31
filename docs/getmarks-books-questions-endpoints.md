# MARKS (`web.getmarks.app`) — Books & Questions Endpoints: Deep Research + Probe Log

**Date:** 2026-12-31 · **Target:** `https://web.getmarks.app` (MARKS app, MathonGo / SCOREMARKS TECHNOLOGIES PVT LTD)
**Purpose:** map every books-related and questions-related API/page surface of `web.getmarks.app`, record exactly what could be probed (and how), and ship capture/probe tooling for EduPulse that matches the repo's existing "browser capture → static import" policy.

---

## 0. TL;DR

- `web.getmarks.app` is a **Next.js (Pages Router) SPA hosted on Vercel** (`Server: Vercel`, `CNAME cname.vercel-dns.com`, IPs `66.33.60.34` / `76.76.21.164`). Every content route is **login-gated**: unauthenticated page loads 302-redirect to `/login/` ("Welcome to the new way to practice & learn - Marks").
- All JSON data comes from **same-origin `/api/v1|v2|v3|v4/...` endpoints authenticated with `Authorization: Bearer <jwt>`**. The token is the `token` field of the app's zustand `user` store (attached in code as `headers:{Authorization:"Bearer ".concat(token)}`). Without a token, archived crawler calls are **HTTP 401** (the one 2023 exception: `GET /api/v1/cpyqb/exams/{examId}/subjects` returned 200 — presumably public exam metadata back then).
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
- **Probing constraints in this sandbox:** direct egress is allow-listed to GitHub/npm/PyPI only — `web.getmarks.app`, `archive.org` and `getmarks.app` are unreachable from `curl`. Probes were therefore done with the `fetch_page` tool (GET only, HTML/JSON→markdown) and the **Wayback Machine CDX API + archived JS bundles** (2026-07-14 crawl), plus web search. Unauthenticated live probes confirm the login wall; every authenticated endpoint is reported **unverified live** and must be re-probed with a real bearer token using `scripts/getmarks-probe.mjs` or the browser capture tools.

---

## 1. Target profile

| Item | Value | Evidence |
|---|---|---|
| Host / stack | `web.getmarks.app` — Next.js Pages Router, Vercel (`Server: Vercel`, `CNAME cname.vercel-dns.com`, A `66.33.60.34`, `76.76.21.164`) | ipaddress.com record (2026-05-09); archived HTML `_next/data/<buildId>/...` and `_next/static/chunks/pages/...` |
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
4. **Web search + GitHub**: the only public client code found is gist `datavorous/d42b0eb5708f15ee10a41cfba11a4869` (2024-10-14, `marks_get_q.py`) which calls `GET /api/v3/cpyqb/chapters/{chapterId}/questions?limit=300&offset=0`; getdata.io data source `134019-cpyqb-questions-marks-app` (scrape of `/cpyqb/question/<id>` pages); Reddit threads referencing `/cpyqb/bucket/<bucketId>` pages. `gh api /search/code` returned **404** for this token (code search not available) — GitHub code search was therefore done through web search only.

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

## 7. Open questions / next probes (ranked)

1. **Book-bundle / NCERT / marks-selected question fetch (shared module `43759`).** The component is shared by `/neet-bookBundle/[bookId]`, `/ncertQsBank/[chapterId]/[moduleId]` and `/marks-selected/...` and receives `Module="booksBundle&moduleId=<bookId>"` / `"ncertBasedQs&moduleId=<moduleId>"`. The exact endpoint is still unknown — **the recorder captures it on first use**: open any book → open a subject → open a chapter with the recorder on, then `__gmSave()`.
2. **`pyq-marked-ncert` real API** behind the bundled sample payloads (book chapters + chapter payload + `pyqMarkedNCERT.zipUrl`).
3. **Buckets / topic-wise question lists** — pages exist (`/cpyqb/chapter/{chapterId}/buckets`, `/cpyqb/chapter/{chapterId}/topic/{topicId}`, `/cpyqbV3/.../pyqs`, `.../topic-wise`, `/cpyqb/bucket/{bucketId}`) but the JSON endpoints were never crawled; capture from the UI.
4. **v4 question detail** (`/api/v4/questions/{id}/details`) and **v1 question** (`/api/v1/questions/{id}`) — confirm status, full question object (options/answer/solution/images/section/difficulty), and whether `?platform=web` is required.
5. **v3 chapter questions pagination/filter semantics** — confirm `limit` max (300 used by the gist), `sortBy`, `isHideOutOfSyllabus`, `isShowAllQs`, total `count`, and whether `offset` beyond `count` returns empty or 400.
6. **TBS chapter data** — confirm `/_next/data/<buildId>/textbook/[sectionId]/[bookId]/[chapterId].json` is readable with the session and whether it returns `sections[].questions[]`.
7. **Token lifetime / rotation** — JWT `exp`; whether a refresh endpoint exists (not observed in bundles; capture).
8. **Whether `/api/v1/cpyqb/exams/{examId}/subjects` is still public** (was 200 in 2023, failed live) — re-probe with and without a token.

---

## 8. Mapping to EduPulse (proposed)

| GetMarks surface | EduPulse artifact | Notes |
|---|---|---|
| `GET /api/v4/neet/books` + `/{bookId}/subjects` | `data/books-catalog.json` / `books-index.json` / `books-details.json` | `id=_id`, `title`, `subject`, `coverImage=banner.light` (or dark), `classes/exams` (derive from module/subject), `bookUrl=https://web.getmarks.app/neet-bookBundle/<id>`, `readerUrl=same`; chapters from the captured subject→chapter payload; `source: "web.getmarks.app (browser capture via scripts/books-export/getmarks-capture.user.js)"` |
| `GET /api/v1/tbs/dashboard/details` | Books catalog (TBS section) + details | `sectionId/bookId/chapterId` triple is the deep link: `https://web.getmarks.app/textbook/<sectionId>/<bookId>/<chapterId>` |
| `pyq-marked-ncert` books/chapters | Books catalog entries + `pyqMarkedNCERT` ids | 12 NCERT books hardcoded in bundle; use the bundle ids as stable keys |
| `GET /api/v3/cpyqb/chapters/{chapterId}/questions` | Practice bank `data/<subject>-<chapter>-getmarks.json` | Must match `/^(biology\|chemistry\|physics)-[a-z0-9-]+\.json$/` to be indexed by `scripts/generate-practice-bank-index.mjs`; question map: `_id`→`id` (`gm-<id>`), `title.text`→`q`, options/answer/solution→`o[]/a/s` (confirm fields), `yearsAppeared[].title`→`exam`, `videoSolution.videoId`→`video`; `source: "getmarks"` |
| `GET /api/v4/cpyqb/exam/{examId}/subject/{subjectId}/chapter/{chapterId}` | chapter metadata (difficulty counts, topics, pyq trends) | store as bank header (`difficulty`, `topics`, `years`) |
| Public SEO pages `getmarks.app/questions/<slug>/` | fallback source when no token | public HTML, no auth; slower to parse, only for spot checks |

**Policy alignment:** `scripts/books-export/README.md` states that gated sources are captured from a signed-in browser session and imported as static data — nothing is scraped server-side and no upstream token/proxy is added to the app. The new tools follow that: `getmarks-capture.user.js` (browser recorder + export), `getmarks-export.js` (DevTools console walk), `getmarks-bookmarklet.txt` (one-tap recorder), and `scripts/getmarks-probe.mjs` (optional live probe run on the user's own machine with their own token, never committed).

---

## 9. Tooling shipped with this research

| File | Purpose |
|---|---|
| `scripts/getmarks-probe.mjs` | Node 18+ live probe of every endpoint in §4/§5 with your bearer token (`--token`, `--token-file`, `GETMARKS_TOKEN`), `--no-auth` mode to confirm 401s, `--suite books\|questions\|all`, `--list`, `--json`, `--save <dir>`. Prints status/content-type/top-level shape; never prints the token. |
| `scripts/books-export/getmarks-capture.user.js` | Userscript for `https://web.getmarks.app/*`: fetch/XHR recorder (JSON/text bodies, capped, token never stored) + `⬇ GM Save capture` + `⬇ GM Export books + PYQs` (walks `/api/v4/neet/books`, `/subjects`, tbs dashboards, cpyqb exam subjects, and paginates `/api/v3/cpyqb/chapters/{id}/questions?limit=300&offset=N`). |
| `scripts/books-export/getmarks-export.js` | DevTools-console version of the same walk (no Tampermonkey needed). |
| `scripts/books-export/getmarks-bookmarklet.txt`, `getmarks-save-bookmarklet.txt` | One-tap recorder / save for mobile browsers where userscripts can't be installed. |
| `scripts/books-export/README.md` | New §3 documents the whole flow, the known ids and the expected response shapes. |

### Quick start

```bash
# 1) confirm the login wall and 401s (no token needed)
node scripts/getmarks-probe.mjs --no-auth --suite all

# 2) list the endpoint table without network
node scripts/getmarks-probe.mjs --list

# 3) live probe with your own token (run on your machine, not CI)
GETMARKS_TOKEN='<jwt>' node scripts/getmarks-probe.mjs --suite all \
  --exam 615f0e999476412f48314daf \
  --subject 615f0c729476412f48314dab \
  --chapter 6160239d176977e9a4bf6528 \
  --save ./getmarks-probe-out
```

For the browser route: install `getmarks-capture.user.js` in Tampermonkey, sign in to `web.getmarks.app`, open one book bundle and one cpyqb chapter with the recorder on, then **Save capture** (and optionally **Export books + PYQs** for the known endpoints).

---

## 10. Compliance & safety notes

- The tools capture **your own** signed-in session data, in line with the repo's existing Pikachu/EduVibe capture policy. Nothing is server-side scraped and no upstream token or proxy is added to the Edupulse app.
- Captured JSON files contain question text from MARKS; treat them as review-only personal study material and keep them out of Git (`scripts/books-export/` already tracks only sample captures — do not commit large captures).
- The userscript/recorder never writes the `Authorization` header value to disk or to the captured JSON; it records only `auth: "bearer-present" | "none"`.
- `robots.txt` sets no content-signal restrictions, but the app is login-gated and its content is copyrighted; use for personal practice/interop only.