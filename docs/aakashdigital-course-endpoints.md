# aakashdigital.com course page — endpoint probe

Probed 2026-12-31. Target:
<https://aakashdigital.com/neet/course/aakash-digital-ncert-revision-with-final-test-series-for-neet-2027>
("Aakash Digital NCERT Revision with Final Test Series for NEET 2027").

## TL;DR

The site is a **Next.js App Router** app. Course pages are
**server-rendered** — there is no public catalog JSON API on
`aakashdigital.com` itself. The real backends found in the client
bundles are `cms-digital.aakash.ac.in` (CMS) and
`crystal-live01.aakash.ac.in/java/crystalApi/` (leads), whose
read-only GET endpoints were verified live unauthenticated.

| Host | Role |
| --- | --- |
| `aakashdigital.com` | Next.js SSR frontend; only `/api/health` is a real API route |
| `cms-digital.aakash.ac.in` | CMS API (`/cms/external/...` public, `/cms/auth/...` Bearer-gated) |
| `crystal-live01.aakash.ac.in/java/crystalApi/` | Lead capture (`lead`) + master data (`courses/master/...`) |
| `ik.imagekit.io/AESL123/...` | Course/site imagery (`ADW_CMS/courseDetail`, `courseListing`, `courseBrochure`) |
| `d28cs5wqm3s0uy.cloudfront.net/ADW_CMS/...` | Origin for brochure PDFs/images |

## Verified live (unauthenticated GETs, via runner probe)

| Endpoint | Result |
| --- | --- |
| `GET https://aakashdigital.com/api/health` | 200 `{"message":"Health OK"}` |
| `GET https://cms-digital.aakash.ac.in/cms/external/business-unit/get-course-map?BU=...` | 400 JSON validation: `BU code is required` / `Invalid BU code: AESL` — route exists, needs the site's valid BU code |
| `GET https://cms-digital.aakash.ac.in/cms/external/courses?BU=...&courseIds=...` | 400 JSON validation: `courseIds and BU query param are required` — route exists |
| `GET https://cms-digital.aakash.ac.in/` | 404 JSON `Route not found.` (host alive) |
| `GET https://crystal-live01.aakash.ac.in/java/crystalApi/courses/master/holidayForIcon` | 200 JSON holiday list |

Negative results: `aakashdigital.com/api/courses`, `/api/course`,
`/api/v1/courses`, `/api/neet`, `/api/neet/courses`, `/api/cms/courses`
all 404 (HTML 404 page). `api.aakashdigital.com` does not resolve in
DNS. Certificate data shows only wildcard certs for the domain.

## API client found in bundles (chunk `8024-…js`)

Base URLs in the shipped JS: `p = https://cms-digital.aakash.ac.in`,
`h = https://cms-digital.aakash.ac.in/cms`,
`u = https://crystal-live01.aakash.ac.in/java/crystalApi/`.

Public/read-only (as used by the web client):

- `GET {p}/cms/external/courses?BU={bu}&courseIds={ids}` → `.data`
  (fetch course details by IDs; no auth header in client)
- `GET {p}/cms/external/business-unit/get-course-map?BU={code}`
- `GET {h}/external/blogs/exploreOtherCategories`, `.../discoverRelatedBlogs`
- `GET {u}courses/master/holidayForIcon`

Auth-gated (Bearer token in client) — **documented from source only,
not probed**:

- `GET {p}/cms/auth/myCourses`
- `POST {p}/cms/auth/enrollNow?courseId={id}`
- `POST {p}/cms/auth/wishlist/add` `{courseId, className, courseTerm, wishlistReq}`

Write/sensitive — **not probed**:

- `POST {p}/cms/external/users/reset-password` `{password, resetToken}`
- `POST {p}/cms/external/signUp`, `POST {u}lead` (lead capture)
- `POST {p}/cms/external/uploadFile` (multipart: file/category/mediaType/project_id)

Third-party calls in bundles: `GET https://api.leptonmaps.com/v1/detect/pincode`
(by IP or lat/lng), `GET https://api.ipdata.co?...` (a key is embedded
in the public bundle; not reproduced here), ImageKit upload SDK
endpoint `upload.imagekit.io/api/v1/files/upload`, WebEngage analytics.

## Course page facts

- URL pattern: `/{stream}/course/{slug}` (App Router,
  `app/(main)/neet/course/[slug]/page-…js`); data is SSR'd into HTML
  plus JSON-LD (`Product` schema). The JSON-LD `price: 5000` mirrors
  the **registration fee** shown in "Payment summary" (₹5,000,
  non-refundable) — treat it as registration fee, not course fee.
- This course: Class 12 studying, Short Term, 5 months, target
  May 2027, Online; 200+ hrs live classes, 54,000+ practice
  questions, 41 tests (part-syllabus, mocks, Final Test Series,
  board mocks), CBT at centres, no refund.
- Brochure (public PDF):
  `https://d28cs5wqm3s0uy.cloudfront.net/ADW_CMS/courseBrochure/pdf/Aakash_Digital_NCERT_Revision_NEET_2027_under_5MB_1796132454936.pdf`
- `https://aakashdigital.com/sitemap.xml` enumerates all course
  pages (NEET/JEE/foundation/class 6-10). `robots.txt` allows all
  except `/profile*`, `/myCourses*`, `/checkout*`.

## Re-run

```bash
pip install curl_cffi   # optional; falls back to urllib
python3 scripts/probe-aakash-course.py   # fetches page + bundles, greps APIs, probes candidates
```

Or the (temporary) `Probe Aakash Digital course endpoints` workflow.
Note the valid `BU` code is injected by the site's own config
(`o.s3` in the bundle) — the browser sends it; unauthenticated
probes here only reached parameter-validation responses.
