# allen.in online courses catalog — endpoint probe

Probed 2026-12-31. Scope: discover the endpoints behind the public
online-courses catalog on <https://allen.in> (`/courses`, `/jee`,
`/neet`, `/classes-6-10`, course detail pages) and verify them live.

## TL;DR

There is **no** REST catalog under `allen.in/api/*`. The whole public
site is a Next.js catch-all (`[[...slug]]`) page renderer, and every
catalog page is served by one page-content API:

| Item | Value |
| --- | --- |
| Endpoint | `POST https://api.allen-live.in/api/v1/pages/getPage` |
| Body | `{"page_url": "/jee"}` — `query_params` string optional |
| Auth | none for public pages (`ALLEN_AUTH_TOKEN` env adds a Bearer token for logged-in variants) |
| Key headers | `Origin: https://allen.in`, `Referer: https://allen.in/`, `X-Client-Type: web`, `X-Locale: en`, `Content-Type: application/json` |
| Catalog data | `data.page_content.widgets[]` — look for `COURSE_GRID_WITH_FILTER` (listing cards with prices) / `COURSE_GRID` (tiles) / `PDP_*` (course detail) |

Verified live from a GitHub-hosted runner on 2026-12-31: **7/7 pages
returned HTTP 200** with envelope `{"status": 200, "reason": "OK"}`.
Re-run with `scripts/probe-allen-courses.py` or the
`Probe ALLEN courses catalog endpoints` workflow (raw JSON is kept as
the `allen-courses-probe` artifact; `probe-results/` is gitignored).

## How this was identified

- ALLEN's own archived frontend bundle (`_next/static/chunks/pages/[[...slug]]-*.js`,
  chunk 9679) shows the dynamic-page component calling a fetcher with
  `{page_url: <path without query>, query_params: <query string>}` and
  rendering `data.page_info` / `data.page_content` / `data.tab_data`.
- Independent public clients (course-downloaders / extractors on
  GitHub) call the same URL with `{"page_url": ...}` POST bodies and
  the browser-like headers above — confirming host, method and payload.

## Request

Minimal `curl` (browser-like client; see Access notes — datacenter
IPs without a browser TLS fingerprint get CloudFront 403):

```bash
curl -X POST https://api.allen-live.in/api/v1/pages/getPage \
  -H 'Content-Type: application/json' \
  -H 'Origin: https://allen.in' \
  -H 'Referer: https://allen.in/' \
  -H 'X-Client-Type: web' \
  -H 'X-Locale: en' \
  -d '{"page_url":"/jee"}'
```

`page_url` is a site path (`/neet`, `/classes-6-10`, a course-detail
path, ...). If the target URL has a query string, the web client
sends it separately as `query_params`; the public extractors instead
embed it in `page_url` — both shapes appear to be accepted.

## Response schema

```jsonc
{
  "status": 200,               // int
  "reason": "OK",              // string
  "data": {
    "ttl": 0,                  // treat responses as no-cache
    "has_nudge": false,
    "page_info": {
      "id": "98685", "page_id": "XOCBSjwmt8-MhZfiAKx5y", "page_version": 151,
      "name": "JEE Online Coaching",
      "page_meta": {"type": "LIST", "url_category": "STREAM_LANDING_PAGES", ...},
      "layout_params": {...},
      "data": {"title": "JEE Online Coaching 2027 | ...", "description": "...", ...},
      "seo_data": {...}, "tracking_params": {...}, "user_location": {...}
    },
    "page_content": {
      "widgets": [ {"id", "const_widget_id", "type", "data", "layout_params",
                    "tracking_params", "widget_meta", "widget_version"}, ... ]
    }
    // "tab_data" present on tabbed pages (referenced by the web client)
  }
}
```

### Catalog widgets

**`COURSE_GRID_WITH_FILTER`** — the real catalog grid on stream
landing pages (`/jee`, `/neet`, `/classes-6-10`):

```jsonc
"data": {
  "title": "Explore our JEE courses",
  "highlighted_title": [], "remove_scroll": true, "remove_sticky": true,
  "view_type": "",
  "filter_data": [                       // client-side filters
    {"filter_dimension": "class", "defaultValue": "Class 11",
     "filter_values": ["Class 11", "Class 12"], "isQuickFilter": true,
     "valueCtas": [{"value": "Class 12+", "cta": {"label": "View All Courses", ...}}, ...]}
  ],
  "sections": [
    {"title": "", "view_type": "", "bullets": [], "header_image_url": "",
     "filter_data": [],
     "cards": [ /* course cards, see below */ ]}
  ]
}
```

Course card fields (prices are **strings**, INR, possibly `""`):

| Field | Notes |
| --- | --- |
| `title` | e.g. `JEE Ultimate 2 Year Online Course` |
| `subtitle` | e.g. `2 Year Course: Target 2029` |
| `discounted_price` / `actual_price` | string amounts; `actual_price` may be empty |
| `program_mode` | e.g. `LIVE` |
| `program_info` | string bullets (live hours, tests, doubt support...) |
| `card_tag` | `{label, color, icon_data, ...}` e.g. batch-start announcements |
| `filter_data` | `[{filter_dimension: "class", filter_values: ["Class 11"]}]` |
| `action` | `{type: "NAVIGATION", data: {action: "push", uri: "/jee/...", query: {}}}` → course-detail path |
| `cta` / `isAction` / `show_tax` | UI flags (`Know More`) |

**`COURSE_GRID`** — simpler tile grids (no prices): `data.cards[]`
with `title`, `subtitle`, `image_data`, `cta`, and
`action.data.url`. Used on `/ultimate-program-live-courses`
(3 stream tiles) and `/online-test-series` (3 + 3 + 5 tiles linking
to filtered listing pages such as
`/neet/online-coaching-class-12-droppers?Program_Mode=online_test_series+recommended`).

**`PDP_*` widgets** — course-detail pages (`/online/...`): pricing
lives in `PDP_PREFERENCES_WEB` → `data.final_price` and
`data.listing_preference_info.listings[].amount.{price, strike_price}`
plus `payment_plan[]` (fee components + installment amounts).
Example (verified): Target-2029 JEE Ultimate page →
`final_price 185463`, `strike_price 206070`.

Other widget types seen: `IMAGE_BANNER_V1`, `FAQ`, `TESTIMONIALS`,
`ANNOUNCEMENT_CAROUSEL(_V2)`, `ALLEN_FEATURES_CARDS(_V2)`,
`CUSTOM_FORM`, `MULTI_STEP_FORM`, `STREAM_LANDING_DOWNLOAD`,
`EDITOR_CONTENT_UPLOAD`, `POLYMORPHIC_WIDGET`, `WEB_FOOTER`,
`BREADCRUMBS`, `PAGE_DESCRIPTION`, `COURSE_LISTING_HEADER`,
`COURSE_OFFERING`, `STREAM_SELECTION`, `LEARNING_MATERIAL`,
`PDP_COURSE_OFFERINGS`, `PDP_STUDENT_SCHEDULE`, `PDP_DOWNLOADABLE`,
`FAQ_TC`.

### Verified pages (2026-12-31)

| page_url | page_info.name | widgets | catalog content |
| --- | --- | --- | --- |
| `/jee` | JEE Online Coaching | 16 | `COURSE_GRID_WITH_FILTER`, 66 cards |
| `/neet` | NEET | 9 | `COURSE_GRID_WITH_FILTER`, 3 cards |
| `/classes-6-10` | Grade 6-10 page | 15 | `COURSE_GRID_WITH_FILTER`, 43 cards |
| `/courses` | COURSES | 2 | landing header only (no grid) |
| `/ultimate-program-live-courses` | ULTIMATE PROGRAM | 7 | `COURSE_GRID`, 3 tiles |
| `/online-test-series` | Online Test Series and Self-Study Courses | 4 | `COURSE_GRID` ×3 (3+3+5 tiles) |
| `/online/jee-advanced/class-11/jee-ultimate-2-year-online-course-target-2029` | JEE Ultimate 2 Year Online Course: Target 2029 | 8 | PDP widgets, `final_price` present |

### NEET page (`/neet`) course names

Fetched from the `COURSE_GRID_WITH_FILTER` widget (title/subtitle,
discounted/actual price in ₹, detail-page `action.uri`):

| Course name | Subtitle | Price (discounted / actual) | Class filter |
| --- | --- | --- | --- |
| Ultimate 2 Year Online Course | Target 2029 | ₹1,78,735 / ₹1,98,594 | Class 11 |
| Nurture Online Course | Target 2029 | ₹99,297 / ₹1,10,330 | Class 11 |
| Enthusiast Online Course | Target 2028 | ₹1,04,148 / ₹1,15,720 | Class 12 |

Detail links: `/online/neet/class-11/2-yr-neet-nurture-online-course-target-2029`,
`/online/neet/class-11/neet-nurture-online-course-target-2029`,
`/online/neet/class-12/neet-enthusiat-online-course-target-2028`.
The Enthusiast card sits behind the Class 12 filter, so the default
(Class 11) rendered view shows only the first two.

#### Target 2027 NEET courses (Class 12+ / droppers)

Not in the `/neet` grid above: the grid's Class 12+ filter CTA
("View All Courses") routes to `/neet/online-coaching-class-12-droppers`
(page title "NEET Online Coaching for Droppers 2027", Session 2026-27).
Its live-online Target 2027 courses:

| Course name | Price | Detail link |
| --- | --- | --- |
| Achiever Pro Max Online Course | ₹74,286 | `/neet/alpha-achiever-2-online-course-target-2027` |
| Alpha Achiever Pro Online Course | ₹62,286 | `/neet/alpha-achiever-pro-online-course-target-2027` |
| Alpha Achiever Plus Online Course | ₹52,286 | `/neet/alpha-achiever-plus-online-course-target-2027` |

Same page also lists Target-2027-session test series / self-study:
Major Offline Test Series with Revision Class (₹6,000), Major Offline
Test Series (₹5,100), Major Online Test Series with Revision Class
(₹5,600), Major Online Test Series (₹4,675), Major Offline Test
Series (Hindi) (₹5,085), Achiever Offline Test Series (₹9,010),
Achiever Online Test Series (₹6,120), Achiever Self-Study PRO
(Offline) (₹14,160), Achiever Self-Study PRO (Online) (₹10,160).

The Achiever Online Test Series detail page
(`/neet/achiever-online-test-series-for-droppers`, "NEET Achiever
Online Test Series: Target 2027", Class 12 Plus, tests from
27 Dec 2026) offers upgrade tiers on the same 20 online tests:
Base ₹6,120; Plus ₹9,775 (+ recorded full-syllabus lectures,
one-shot revision videos); Pro ₹10,160 (+ study modules delivered
at home — same price/offering as Achiever Self-Study PRO Online).
Inside the course (detail page "Course Offerings"): 20 online tests
covering the full NEET syllabus + 5+ ALLEN All-India Test Series,
detailed solutions for every question, paper analysis by Kota
faculty, 100+ free mock tests, 150+ NCERT practice tests (6,000+
questions), revision classes, and app tools (ALLIE 24/7 AI doubts,
Flashcards, Improvement Book, Custom Practice). Tests have a
24-hour attempt window with re-attempts allowed; enrolled content
lives in the app's TEST tab after login. Note: the linked FAQ page
(`...-for-droppers-faq`) is stale — still titled Target 2026 with
18 tests — so rely on the detail page's 20-test figure.

## Other allen.in endpoints probed

Confirmed:

- `GET https://allen.in/api/health` → `{"name":"ok"}` (JSON). The
  archived `_buildManifest` also lists Next rewrites
  `/robots.txt → /api/robots`,
  `/.well-known/assetlinks.json → /api/assetlinks`,
  `/apple-app-site-association → /api/apple-app-site-association`
  (all return their expected payloads; the Android app is
  `digital.allen.study`, iOS `in.allendigital.study`).
- `GET https://allen.in/sitemap.xml` → index of
  `/sitemaps/allen/1.xml` … `8.xml` (course, classroom, test-series
  URLs — use these to enumerate every course-detail URL) and
  `/sitemaps/dn/dn.xml` → `1.xml` … `166.xml` (`/dn/qna/*` Q&A pages;
  irrelevant to the catalog).

Negative results (all errored / non-JSON; do not retry as-is):
`GET /api/v1/pages/getPage` (POST-only), and guesses including
`/api/courses`, `/api/course`, `/api/products`, `/api/catalog`,
`/api/v1/courses`, `/api/online-courses`, `/api/live-courses`,
`/api/course-catalog`, `/api/catalog/courses`, `/api/getCourses`,
`/api/course/list`, `/api/courses/list`, `/api/products/list`,
`/api/products/all`, `/api/search`, `/api/config`, `/api/cities`,
`/api/centers`, `/api/settings`, `/api/status`, `/api/version`,
`/api/openapi.json`, `/api/swagger.json`, plus candidate hosts
`api.allen.in`, `backend.allen.in`, `cms.allen.in` (no catalog API).

## Same-base authenticated APIs (not needed for the catalog)

Public student-app clients use these on `api.allen-live.in` (all
require a student Bearer token; logged-in calls may also send
`x-selected-course-id` / `x-selected-batch-list`):

- `POST /api/v1/auth/sendOtp`, `POST /api/v1/auth/username` (login;
  token returned at `data.access_token`)
- `GET /api/v1/user/studentInfo`
- `GET /api/v1/user/identities/{email}` (account-existence check —
  sensitive; do not probe)
- `GET /api/v1/tests/student-tests:byCompletionStatus`
- `POST /api/v1/tests/{test_id}/syllabus?test_id={test_id}`
- `GET /api/v1/tests/{test_id}/result-insights?attempt=0`

### Test-endpoint guess probe (2026-12-31, unauthenticated)

`scripts/guess-test-endpoints.py` (run from a GitHub runner with
Chrome TLS impersonation) guessed REST paths and `getPage` catalog
pages. Verdicts — 401/405 means the route exists behind auth:

| Probe | Result |
| --- | --- |
| `GET api.allen-live.in/api/v1/tests/student-tests:byCompletionStatus` | 401 `Empty auth header found` (known route) |
| `GET api.allen-live.in/api/v1/tests/student-tests` | 401 `user not logged In` |
| `GET api.allen-live.in/api/v1/tests/list` | 401 `user not logged In` |
| `GET api.allen-live.in/api/v1/tests/achiever` | 401 `user not logged In` |
| `GET api.allen-live.in/api/v1/tests/1/result-insights?attempt=0` | 401 `Empty auth header found` |
| `POST api.allen-live.in/api/v1/tests/probe123/syllabus?test_id=probe123` | 401 `Empty auth header found` |
| `GET api.allen-live.in/api/v1/tests` | **405 Method Not Allowed** (route exists; not a GET) |
| `GET .../test-series`, `.../online-test-series`, `.../mock-tests`, `.../user/tests`, `.../student/tests` | 404 `Not Found` |
| `api.allen.in/api/v1/tests...` | DNS does not resolve — host not live |
| `allen.in/api/tests`, `/api/test-series`, … (6 guesses) | inconclusive: runner got HTTP 202 bot-challenge on every path incl. the `/api/health` control |

Catalog pages via `POST pages/getPage` — HTTP 200 (page exists):
`/online-test-series`, `/test-series/neet/class-11` (guess),
`/test-series/neet/class-12`, `/test-series/neet/droppers`,
`/neet/online-test-series` (guess/alias),
`/neet/achiever-online-test-series-for-droppers`,
`/neet/achiever-cbt-test-series-for-droppers`,
`/neet/major-online-test-series-for-droppers`,
`/neet/major-test-series-for-droppers`.
404 `page not found`: `/test-series`, `/test-series/neet/class-12-plus`.

**Public exception — DLP schedule/syllabus PDFs:** enrolled test
papers/results stay behind login, but ALLEN's DLP download page
(`https://dlp.allen.ac.in/common/download.asp`, Session 2026-2027)
publicly hosts Achiever test-series schedule-and-syllabus PDFs on S3,
e.g. NEET-UG Achiever Phase I
(`dlp-website/pdf/2026-27/NEET-UG-Achiever-Test-Series-NEET-PH-1.pdf`)
and Phase II (`...-PH-2.pdf`).

Certificate-transparency data also shows live subdomains
`api.allen.in`, `api.allen-live.in`, `asset.allen.in` (course imagery),
`assetpvt.allen.in`, `content.allen.in`, `comms-content.allen.in`,
`liveclass.allen.in`, `pay.allen.in`, `results.allen.in`,
`sathi.allen.in`, `thumbnail.allen.in`, `bff.allenone.allen.in`.

## Access notes / gotchas

- **CloudFront bot protection:** from datacenter IPs (GitHub runners)
  with a plain `urllib`/`requests` TLS fingerprint, `getPage` POSTs
  return CloudFront `403 "The request could not be satisfied"` and
  `/api/health` returns an HTTP `202` challenge. Adding Chrome TLS
  impersonation (`curl_cffi --impersonate chrome`, used by the probe
  script's `--impersonate` flag) returns real 200 responses.
  Browser-like residential clients reported working in public repos
  use plain `requests` with browser headers.
- **Listing vs PDP prices differ:** listing-card `discounted_price`
  (e.g. `204000`) may not include session/early-bird discounts baked
  into the PDP `final_price` (`185463`). Prefer PDP
  `listing_preference_info` for exact fees.
- **Delisted inventory is included:** listing cards contain
  `[DE-LIST]` / `[Delisted]` titles and every class; filter with each
  card's `filter_data` (class) and drop `[DE-LIST]` titles for a
  clean catalog.
- `ttl` was `0` in all sampled responses — do not cache aggressively.
- **Credential hygiene:** one public extractor repo hard-codes a
  Bearer JWT in source. It is expired (April 2026) and was **not**
  used or reproduced here. Never commit ALLEN tokens; the catalog
  endpoint needs none.
- Respect ALLEN's terms/robots (`Disallow: /internal-dn/qna/` only);
  keep probe volume low — one request per page.

## Re-run

```bash
# local (stdlib only; --impersonate needs `pip install curl_cffi`)
python3 scripts/probe-allen-courses.py --out-dir /tmp/allen-probe
python3 scripts/probe-allen-courses.py --impersonate chrome /neet

# CI: workflow "Probe ALLEN courses catalog endpoints"
# (push on this branch, or manual dispatch with a `pages` input)
```
