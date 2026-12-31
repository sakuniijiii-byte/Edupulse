# Arivihan — NEET endpoints (search, no login)

**Site:** https://arivihan.com/ · **Date:** 2026-12-31 ·
**Companion:** `ARIVIHAN-ENDPOINT-RESEARCH.md` (general surface), `scripts/probe-arivihan.py`

Scope: NEET-specific public endpoints on Arivihan-hosted domains, found via
web search (`site:arivihan.com NEET`, `site:events.arivihan.com`, …) and
verified with anonymous page fetches. No login/OTP/form was submitted.
“Live” = fetched successfully 2026-12-31 via the platform fetcher
(content/title/final-URL; that fetcher does not return HTTP status codes).
“Search-indexed” = a search engine returns content for the URL, but the live
host could not be re-fetched — treat as historical, not currently reachable.

---

## 1. Live NEET endpoints on the apex site

| Endpoint | Evidence (2026-12-31) |
|---|---|
| `https://arivihan.com/blog/category/neet` | **Live.** Title “neet – Arivihan Blog”, 11 fetcher chunks. In-page counts: `neet (148)`, MPBSE (75), RBSE (41), UPMSP (44). Newest shown: `/blog/neet-85`, `/blog/neet-84`, `/blog/neet-83` (26 Sep 2026)… |
| `https://arivihan.com/blog/<slug>` | **Live pattern.** Posts are public, with views/tags/related posts. Samples fetched live below. Category membership is authoritative — do not assume a `neet-` prefix (e.g. `/blog/mp-board-neet-1`, `/blog/ncert-mp-board-neet-2027` also exist in the general category listing). |
| `https://arivihan.com/blog/neet` | **Live.** “State-board students' NEET eligibility…” — Published 27 Jul 2026, 1,319 views, tags MPBSE/RBSE/UPMSP/NEET. |
| `https://arivihan.com/blog/neet-2027-2` | **Live.** “NEET 2027 syllabus in easy language…” — Published 29 Jul 2026, 1,397 views. |
| `https://arivihan.com/blog/neet-85` | **Live** (fetched in the general pass). NEET exam-day travel/time-management checklist, 1,006 views. |

### Representative NEET post slugs (pattern samples, not a full crawl)

Source column: **L** = fetched live in this research, **S** = search-index
result (URL returned by search; not individually re-fetched this pass).

| Slug | Source | Topic (from title/snippet) |
|---|---|---|
| `/blog/neet` | L | State-board NEET eligibility |
| `/blog/neet-85` … `/blog/neet-78` | L (via category page) | Exam-day checklist, centre allotment, comparison habit, paramedical vs NEET, AIIMS/JIPMER, assertion-reason, Class 11 vs 12 weightage, food-production reality check, `-osis/-genesis` glossary, evolution, heredity, sexual reproduction, magnetism/EMI, mnemonics… |
| `/blog/neet-2027-2` | L | NEET 2027 syllabus & pattern changes |
| `/blog/neet-1` | S | Chapter-wise weightage (Physics/Chemistry/Biology) |
| `/blog/neet-11` | S | How to fill the NEET application form (NTA) |
| `/blog/neet-30` | S | 30 highest-scoring chapters & expected questions |
| `/blog/neet-74` | S | Result day: score calculation & next steps |
| `/blog/neet-2025-2026-2027` | S | Signals from 2025/2026 papers for 2027 |
| `/blog/neet-2027-rbse-2` | S | NEET 2027 syllabus via RBSE/NCERT |
| `/blog/neet-assertion-reason`, `/blog/neet-class-11-class-12-weightage`, `/blog/neet-evolution`, `/blog/neet-osis-genesis`, `/blog/neet-aiims-jipmer-1` | L (via category page) | Named-slug posts |

Get the complete current list **without fetching every post** (parses the
sitemap only):

```bash
python3 scripts/probe-arivihan.py --neet-sitemap https://arivihan.com/sitemap.xml
# locally: prints every sitemap URL containing "neet" (case-insensitive)
```

Note on counts: one search-index snippet for `/blog/category/neet` shows
different counts (“MPBSE (57) neet (0) RBSE (24) UPMSP (26) — No blogs
found”). That conflicts with the live page (148 NEET posts), so treat the
snippet as a stale/filtered crawl rendering and the live fetch as current.

Images for these posts come from the two CloudFront hosts already in the
main report (`d30lmobgrc5gb8.cloudfront.net/general/…` for many `neet-*`
posts; `d2ztt6so6c3jo0.cloudfront.net/do_not_delete/…` for others).

---

## 2. NEETGPT course endpoints — `events.arivihan.com` (search-indexed, currently unresolvable)

| Endpoint | Evidence |
|---|---|
| `https://events.arivihan.com/` | **Search-indexed only.** Title “NEETGPT Batch \| NEET 2027 \| ₹1,499 for the first 5,000 \| Arivihan”. Snippet describes: NEETGPT Batch for NEET 2027; pre-registration ₹1,499 (to 19 Nov) then ₹2,999; first 5,000 seats; English-medium students, teaching in Hinglish; 3 live classes/day (evening); “Meri NCERT”, “Physics Coach”, “AI Revision”, Saturday AIR-1 (Mahesh Kumar, NEET 2025) mentorship; classes from 25 Nov, access till NEET 2027; UPI/Card/net-banking; WhatsApp confirmation; mentor contact `+91 91115 66603` (note: differs from the contact page's `+91 9111566686`). |
| `https://events.arivihan.com/meri-ncert/demo` | **Search-indexed only.** Title “Meri NCERT”; snippet “Loading your lesson… Slow network… still loading, hang on.” The landing-page snippet also advertises a free “1 minute” Meri NCERT demo and a Physics Coach demo; no separate Physics-Coach URL was found indexed (do not treat a guessed path as confirmed). |

**Current reachability (2026-12-31):**

- Fetcher: both URLs **failed to fetch**.
- DNS (sandbox resolver, also via the probe script): `events.arivihan.com`
  → `gaierror: [Errno -5] No address associated with hostname`
  (compare: apex/www/browser/tutor hosts resolve normally to
  `13.205.223.51, 13.207.157.120, 15.206.121.250`).
- Interpretation: the campaign host appears decommissioned or DNS-broken
  after the pre-registration window — **not** evidence the batch does not
  exist (classes were described as running in the Arivihan app). Re-check
  locally: `dig events.arivihan.com` / `python3 scripts/probe-arivihan.py --dns-only`.

Discrepancy to note: the events-page snippet says classes start **25 Nov**,
while the “NEET Arivihan” YouTube channel description (search snippet) says
“Classes Starting: 1st December 2026”, batch price ₹2,999. Both are
secondary snippets; neither was verified on a live page.

---

## 3. Newly found, NEET-applicable (not NEET-specific)

| Endpoint | Evidence |
|---|---|
| `https://arivihan.com/refund-policy` (also `www.`) | **Live.** “ARIVIHAN REFUND POLICY”: all purchases final/non-refundable, no cancellation; one-time equal-value batch transfer within 7 days if content not substantially consumed; digital access = consumed; no chargebacks. Applies to batches incl. NEETGPT. Not present in the sitemap tail observed in the general pass. |

---

## 4. Negative results / not found (no login attempted)

| Candidate | Result |
|---|---|
| `https://arivihan.com/neet` | Fetch failed (404-like) — no apex `/neet` landing page found. NEET lives under `/blog/…` on the apex and (historically) `events.…` for the course. |
| NEET JSON/API endpoint on arivihan domains | **None found.** No `api.…` host is linked from any fetched page; none was guessed. The tutor/store/result backends remain unknown (see main report §7). |
| Separate Physics Coach demo URL | Mentioned in events-page snippet text; URL not found. Unconfirmed. |

External (off-domain, search-sourced, not probed): a “NEET Arivihan”
YouTube channel (`@NEETArivihan`) carrying NEETGPT/NEET 2027 videos and
app links. Listed here only because search surfaced it as the public
discovery path for the batch; it is not an Arivihan-hosted endpoint.

---

## 5. For contrast: NEET endpoints in *this* repo (Edupulse, not Arivihan)

Found by grepping the local codebase — included in case “NEET endpoints”
meant our own app. Edupulse proxies the public **NEET Pulse** catalogues
(`https://www.neetpulse.online`) through an allow-listed same-origin proxy;
the browser never supplies an arbitrary upstream URL
(`lib/neetpulse-proxy.cjs:5-18`, `Js/library.js:98-104`):

| Edupulse endpoint | Upstream route (`?path=…`) | Params |
|---|---|---|
| `GET /api/neetpulse` | `/api/batches` | optional `includeTests=1` |
| `GET /api/neetpulse` | `/api/tests` | required `batch` |
| `GET /api/neetpulse` | `/api/test` | required `batch`, `test`; optional `page` |
| `GET /api/neetpulse` | `/api/revision-subjects` | — |
| `GET /api/neetpulse` | `/api/revision-chapters` | required `subject` |
| `GET /api/neetpulse` | `/api/revision-chapter` | required `chapter` |
| `GET /api/neetpulse` | `/api/syllabus` | required `batch`, `test`; optional `type=syllabus\|hindi\|english` |
| `GET /api/neetpulse` | `/api/revision-media` | required `file` (`<uuid>.<webp\|png\|jpg\|gif>`) |

Handler is GET/HEAD-only, IDs are validated, response size capped at 30 MB
(`lib/neetpulse-proxy.cjs`). Static fallback used first when present:
`/data/neetpulse/test/<batchId>/<slug>.json`
(`Js/library.js:611`, `Js/core.js:3457`), catalogued in `Js/library-data.js`
(re-refreshed via `/api/neetpulse` when online, `Js/library-data.js:2`).

---

## 6. Reproduce

```bash
# Full NEET url list from the sitemap (no per-post fetching)
python3 scripts/probe-arivihan.py --neet-sitemap https://arivihan.com/sitemap.xml

# Live status/headers for the NEET endpoints in the built-in list
python3 scripts/probe-arivihan.py -o arivihan-probe.json

# Is the NEETGPT host back?
dig events.arivihan.com
python3 scripts/probe-arivihan.py --dns-only
curl -sI https://events.arivihan.com/
curl -sI https://arivihan.com/blog/category/neet | head
```
