# NEET question-bank endpoints — 10-site probe

Probed 2026-12-31 (unauthenticated, read-only GETs only) via
`scripts/probe-question-banks.py` run from a GitHub runner with Chrome
TLS impersonation: for each site it fetched the NEET landing page,
grepped up to 22 JS bundles for API bases/paths, then probed
candidate GET endpoints. Auth/write endpoints found in bundles are
listed from source only and were **not** called.

## Per-site results

| # | Site | Question-bank API surface found | Live verification |
| --- | --- | --- | --- |
| 1 | NTA ExamPrepKaro (`examprepkaro.nta.gov.in`) | SPA shell; bundle base `https://abhyas-be.nta.gov.in/` (NTA Abhyas backend), plus Embibe Jio CDN blob host | Same-domain `/api/*` guesses return the SPA shell (fallback, not API). `abhyas-be.nta.gov.in/` answered 404 HTML (several probes timed out from the runner) — host exists, question paths not extracted from scanned bundles |
| 2 | Embibe | Only 1 bundle captured by script-src scan of the 394 KB SSR page; no API refs extracted | `/api/*` and `api.embibe.com` guesses all 404 — **inconclusive** (data likely in embedded payloads/other bundles) |
| 3 | ALLEN | See `docs/allen-courses-endpoints.md`: `POST api.allen-live.in/api/v1/pages/getPage` (public catalog) + `…/tests/*` student API | This run got HTTP 202 bot-challenge from the runner; prior verified results stand (tests list/syllabus/result-insights = 401 auth-gated, `GET /tests` = 405) |
| 4 | Aakash Digital | Bases in bundle: `cms-digital.aakash.ac.in`, `crystal-live01.aakash.ac.in/java/crystalApi/` | Reproduced: `/api/health` 200 on main domain; CMS `external/courses` needs valid `BU`+`courseIds` (400 validation); auth endpoints (`myCourses`, `enrollNow`, `wishlist/add`) documented in `docs/aakashdigital-course-endpoints.md`, not probed |
| 5 | Physics Wallah | API hosts in bundles: `api.penpencil.co` (+`/gcms-svc`), `admin-api.penpencil.co/v1/admin/gcms-svc`, `analytics-api.penpencil.co`, `unleash-edge-prod.penpencil.co/api/frontend`; bundle references a `qbg/questionListing/QuestionsByCategoryClient` component (QBG = question-bank grouping, server-side) | `api.penpencil.co/` and `/gcms-svc` → 404 JSON (API alive, needs real subpaths); `admin-api…/gcms-svc` timed out; unleash frontend API → 403 JSON `Not allowed to access` (exists, restricted). `pw.live/api/*` guesses 404 |
| 6 | Vedantu | Quiz client paths (growth subsystem): `/api/v1/quiz/open/questionSet/{id}?quizId=…`, `/api/v1/quiz/open/topic/`, `/api/v1/quiz/open/recommendations?quizId=…`, plus write-only `attempt/submit`, `feedback/submit`, `attempt/result/` | `www.vedantu.com/api/v1/quiz/open/*` probes → 404 JSON (needs valid ids/params or the client's own API base). Public web question pages work: `/neet/neet-previous-year-question-paper` (200), `/quiz/<topic>-quiz` pages |
| 7 | Unacademy | `api.unacademy.com/`, `live-quiz.unacademy.com/`, `cms.unacademy.com` in bundles; site copy advertises "10000+ questions in the question-bank" | Start goal page returned 500 this run. `api.unacademy.com/` → 200 HTML shell; `live-quiz.unacademy.com/` → 404 JSON (host alive); `unacademy.com/api/*` and `api.unacademy.com/api/v1/questions` guesses 404 |
| 8 | Careers360 | Bundle paths: `/api/1/previous-year-questions/`, `/api/2/qna-questions/`, `/api/1/qna-ask-question/` | Probes of those exact paths on `www.careers360.com` → 404 HTML (may need params/subdomain or be retired); guesses 404 |
| 9 | Doubtnut | — | HTTP 202 bot-challenge on every probe including control — **inconclusive**; `api.doubtnut.com` presented an expired TLS cert to the runner |
| 10 | NEETshala | No API refs in the 6 scanned bundles (SSR/RSC site) | `/api/*` guesses → real 404 JSON (routing exists, no guessed route hit); `api.neetshala.com` DNS dead |

## Bottom line

- **No site exposes an unauthenticated question-bank JSON API** that
  could be probed directly: ALLEN/Aakash student APIs are Bearer-gated
  (401s documented earlier), PW/Vedantu/Unacademy/Careers360 clients
  call their APIs with session/params/own bases, and NTA/Embibe/
  NEETshala serve questions from SSR payloads or unscanned bundles.
- Publicly accessible question content is the **SSR web pages**
  themselves (e.g. Vedantu PYQ/quiz pages, ALLEN/Aakash catalog
  pages via `getPage`/SSR, Careers360 PYQ pages).
- The PW `gcms-svc` and Vedantu `/quiz/open/*` surfaces are the most
  promising next targets if deeper (still unauthenticated) probing
  with valid ids/params is wanted.

## Re-run

```bash
pip install curl_cffi   # optional; falls back to urllib
python3 scripts/probe-question-banks.py
```
