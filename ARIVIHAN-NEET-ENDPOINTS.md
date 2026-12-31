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
“Classes Starting: 1st December 2026”, batch price ₹2,999.

### 2.1 “Go onto the course” attempts (2026-12-31, this pass)

- **Live host, retried:** `https://events.arivihan.com/`,
  `http://events.arivihan.com/` and
  `https://events.arivihan.com/meri-ncert/demo` all still **fail to fetch**;
  `www.events.arivihan.com` also fails DNS (`Errno -5`). Two independent
  resolvers (sandbox + platform fetcher) agree the host does not resolve.
- **Wayback Machine:** `archive.org/wayback/available` returns
  `{"archived_snapshots": {}}` for **both** indexed URLs — no archived copy
  to browse either. (Second pass: CDX wildcard query
  `url=events.arivihan.com%2F*` also returned `[]` — zero captures.)
- **Search-index exhaustive-ish check:** repeated `site:events.arivihan.com`
  searches (`demo`, `"Physics Coach"`, `"meri-ncert/demo"`,
  `"physics-coach"`, exact-host) return **only the same two URLs** — `/`
  and `/meri-ncert/demo`. No register/payment/checkout path is indexed.
  The landing snippet mentions a Physics Coach “Demo try karo →” CTA and
  UPI/Card/net-banking payment, but neither target URL is exposed by search;
  they remain unconfirmed (not guessed).

### 2.2 Where the course links actually go (shortlinks followed live)

Every public NEETGPT enrol/app link found on the (live) YouTube/Telegram
surfaces below was followed with an anonymous fetch. Five of six followed
codes resolve to the **same Google Play listing**:

`https://play.google.com/store/apps/details?id=arivihan.technologies.doubtbuzzter2`
— fetched live: title “Arivihan:10th-12th Board, NEET”, developer
Arivihan Technologies Pvt. Ltd., 1M+ downloads. (`doubtbuzzter2` matches the
“DoubtBuzzter” name a third-party profiler had mentioned; this is now
confirmed from the store listing itself.)

| Shortlink | Used as (source) | Followed → final URL |
|---|---|---|
| `bit.ly/4C4629g` | “NEETGPT Pre-Registrations Open Now” (multiple YouTube/Telegram posts, Nov) | **Unresolved** — fetcher returned `HTTP 500`, no final URL. Distinct from the others; plausibly the (now-dead) `events.…` landing, but that is an inference, not confirmed. |
| `bit.ly/4t1IZYu` | “NEETGPT Pre-Registrations Open Now” **and** “Download the Arivihan App” (Grand Launch video `watch?v=mpqzJedfxxI` description; Telegram post 1733, 19 Nov) — note both labels point at the *same* code | Play listing above |
| `bit.ly/496zkGL` | “Enroll for NEETGPT Batch Now at just 2999/-” (orientation video `youtu.be/XIFlKBNCs38`, via Telegram post 1735, 21 Nov) | Play listing above |
| `bit.ly/3VhEXib` | “Try NEET GPT Batch now!” (Telegram post 1736, 23 Nov) | Play listing above |
| `bit.ly/4Co2aQv` | “Explore Now” / “download app & try FREE” / Meri NCERT ₹499 `MN499` (Telegram posts 1738, 1741, 1782) | Play listing above |
| `bit.ly/4yjeG1x` | “Download the Arivihan App” (YouTube descriptions via Telegram) | Play listing above |
| `rebrand.ly/ArivihanNEET_App` | “Checkout Arivihan App” (channel description) | Play listing above |
| `bit.ly/4zHjCwF` | “Explore NEETGPT for FREE” (live `wDwYHXU-IC8` embed, Telegram post 1740) | Not individually fetched (all five fetched codes converge on the Play listing; label suggests the same) |
| `bit.ly/4yHgd0h` | “Download app & join free demo classes” (Telegram post 1747, 3 Dec) | Not individually fetched (same caveat) |

Limit: the fetcher reports the Play URL without campaign/referrer
parameters, so per-code attribution cannot be distinguished beyond
“all land on the app listing”.

### 2.3 Live course surfaces (fetched 2026-12-31)

| Surface | Evidence |
|---|---|
| `https://www.youtube.com/@NEETArivihan` | **Live.** Featured: “The New Era of NEET Preparation Begins \| NEETGPT Grand Launch” (`watch?v=mpqzJedfxxI`, 22,123 views in fetched text; 19 Nov, Kota). Sister channels listed: `@neetarivihanhindi`, `@NeetWithArivihan`. |
| `https://t.me/ArivihanNeet` (+ preview `https://t.me/s/ArivihanNeet`) | **Live.** “Arivihan - NEET Preparation”, 11,270 subscribers, contact `+91-9111566603`, `support@arivihan.com`. Preview posts 1733–1782 (19 Nov–30 Dec) are the richest public source: Grand Launch (19 Nov) → “NEETGPT Batch is here”, ₹2,999, classes from 1 Dec (`youtu.be/XIFlKBNCs38`, post 1735) → free first classes on YouTube (1 Dec, posts 1742–1743) → free demos move **from YouTube into the Arivihan app** (3 Dec, post 1747) → Meri NCERT ₹499 code `MN499` valid 31 Dec–1 Jan (post 1782, 30 Dec). |
| Google Play listing above | **Live.** This is the delivery endpoint the events snippet promised (“classes … on Arivihan app”). Course content itself is behind app login — not entered. |

So the NEETGPT *web* footprint is: a (now-dead) campaign landing +
`/meri-ncert/demo` on `events.arivihan.com`, enrolment CTAs that funnel to
the Play Store app, and YouTube/Telegram as the live public layer. No
separate NEETGPT API/host was found.

### 2.4 Second probe pass (later on 2026-12-31)

- **Independent DNS confirmation (Google Public DNS, DoH):**
  `dns.google/resolve?name=events.arivihan.com&type=A` and `type=CNAME`
  return **no Answer section**, only the zone SOA
  (`ns-848.awsdns-42.net`, Route 53) — i.e. NXDOMAIN from the authoritative
  server, not a sandbox/fetcher artefact. Control query for
  `arivihan.com` returns the usual three A records (TTL 60). The host is
  genuinely gone from DNS right now.
- **Certificate Transparency (crt.sh):** exact-name search for
  `events.arivihan.com` → “Certificates: None found”. Consistent with the
  host having been served under the long-running Amazon **wildcard**
  `*.arivihan.com` certificates (e.g. issued 2026-09-17, valid to
  2027-04-03) rather than a dedicated cert. Wildcard CT results also list
  other (historical/current) names — `tutor.arivihan.com`,
  `personalised-path.arivihan.com` (2025), `video-service-prod.` /
  `psl-service-prod.arivihan.com` (2025), `antmedia.arivihan.com`,
  `vastu-colab.arivihan.com`, `netbird.nonprod.arivihan.com`,
  `*.acecloud.arivihan.com` names incl. `test.`/`agent.`, and a
  `kibana.arivihan.com` cert from 2024–25 (expired 2025-06-28 in the rows
  seen). **These are CT-log names only — none was probed live in this
  pass**, and the CT list was only partially reviewed (chunks 1, 3, 4
  unread; chunk 4 fetch failed), so treat it as partial.
- **Offer-extension Short (fetched live):** `youtube.com/shorts/8ccMegy_5e4`
  (NEET Arivihan, uploaded 2026-11-16, 239,090 views in fetched text)
  says ₹1,499 was **extended to 20 Nov or the first 2,000 students**
  (the landing snippet said first 5,000 / 19 Nov — campaign terms changed)
  and links/QRs directly to `https://events.arivihan.com/` — confirming
  the root URL was the enrolment endpoint in November.
- **Play listing, second chunk (fetched live):** the app description lists
  a **“Doctor's Batch: NEET 2026 & 2027”** (live/recorded classes,
  personalised practice, mocks/PYQs/test series) and the “What's new”
  area promotes a **“NEET Dropper Batch is LIVE!”** for 12th-pass
  repeaters. Listing updated **2026-12-23**; privacy-policy URL
  `https://arivihan.com/privacy-policy`; support email
  `contact.teamdoubtbuzzter@gmail.com`. Developer details shown differ
  from the marketing contact page: `ritesh@arivihan.com`,
  `+91 8305351495`, “975/A, Pandit DinDayal Upadhya Nagar, Indore
  452010” (vs contact page's Slice-5 address / 9111566686). Search
  snippets describe a “Doctors Batch from ₹2,499” — relationship to
  NEETGPT (rename/tier/separate) is **not** confirmed from a live
  in-app page (login-gated), so do not equate them.
- **Price-promotion timeline from Telegram (live preview, posts
  1740–1782):** Nov ₹1,499 offer → standard ₹2,999 → 17–19 Dec
  **₹999 with code `JINGLE999`** (`bit.ly/3VVplkO`, post 1758) → 30 Dec
  Meri NCERT **₹499 with code `MN499`** (valid 31 Dec–1 Jan, post 1782).
  Additional labelled-but-unfollowed shortlinks in this window:
  `bit.ly/49ldaRk` (post 1756, “prep @ ₹2,999”), `bit.ly/4zHjCwF`,
  `bit.ly/4yHgd0h` (see §2.2 table). Promo codes/dates are as posted;
  expiry as stated in-post.

### 2.5 Third pass — guessed candidates + more tools (2026-12-31)

Tools added this pass: sandbox DNS (`getaddrinfo`), Google DNS-over-HTTPS
(`dns.google/resolve`), Wayback **CDX** prefix queries, and exact-match web
searches. Guessing was limited to DNS checks and a handful of public
marketing-style paths on already-live hosts — no login, admin, API or
parameter probing.

**Guessed subdomains (DNS only):** of 14 candidates checked, only
`app.arivihan.com` resolves (controls `browser.…` also resolves;
`events.…` fails as before). No-DNS: `neet.`, `neetgpt.`, `api.`, `m.`,
`study.`, `learn.`, `course.`, `batch.`, `doctors.`, `neetbatch.`
(all `Errno -5` in the sandbox resolver).

**New live host found by guessing — `app.arivihan.com`:**

| URL | Evidence |
|---|---|
| `https://app.arivihan.com/` | **Live.** Same onboarding as `browser.…` (“Aapka lakshya kya hai?”) with `app.…`-hosted brand images (`/images/onboarding/brand-logo.png`). Title “Arivihan – India's First Vernacular Online Learning Platform”. |
| `https://app.arivihan.com/store` | **Live.** Same store shell as `browser.…/store` (“Abhi ke liye products available nahi hain”, `/images/store-no-products.svg`). |
| `https://app.arivihan.com/neetgpt` (guess) | Lands on `/` onboarding (fetcher final URL = root) — no distinct NEETGPT route/content. |
| `https://browser.arivihan.com/neetgpt` (guess) | Same: lands on `/` onboarding. |
| `https://app.arivihan.com/manifest.webmanifest` | **Live.** PWA manifest: name “Arivihan - Free Education for All”, `related_applications: [{platform: play, id: arivihan.technologies.doubtbuzzter2, …}]` — officially tying the web app to the Play listing. |

**Guessed apex paths (all fetch-failed, 404-like):** `/neetgpt`,
`/doctors-batch`, `/neet-batch`, `/neet-2027` (plus `/neet` from earlier
passes). Wayback CDX `url=arivihan.com/neet*` → `[]` (no archived
captures under that prefix).

**Wayback CDX for `app.arivihan.com\*`** (collapsed, limit 100): captures
exist — root on 2026-12-11, plus 2026-11-14 / 2026-12-11 `_next/static`
chunks (incl. a Turbopack chunk → Next.js), `favicon.ico`, PWA icons,
onboarding brand image and `manifest.webmanifest`. No archived
`/store` or `/neetgpt` route in the collapsed list.

**DNS shape (Google DoH, this pass):** `app.`, `browser.` and
`tutor-agent-frontend.arivihan.com` all CNAME (TTL 300) to
`k8s-internalprodarivi-8cc5b485da-656823054.ap-south-1.elb.amazonaws.com`
→ the same three ELB IPs (TTL 60); the apex returns those IPs directly.
By contrast `tutor.arivihan.com` (a CT-log name from 2025) returns
Status 3 with a CNAME to a *different* ELB name
(`7a7f48df…-729573735.ap-south-1.elb.amazonaws.com`) whose target has no
A record — a dead/dangling-looking record. Recorded as a DNS fact only;
no takeover/claim attempt was made (or warranted on this evidence).

**Online-research context (search-sourced, not independently verified):**
a 2026-09-30 Times of India report on Arivihan's $10M Series A (Accel/
Prosus) says the ₹51 plan drew 4 lakh+ paid students and cites the
company that ~5,000 students used its NEET offering in the recent cycle,
three securing top-100 ranks. Treat company-cited figures as claims in
that article, not as measurements from this probe.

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

External (off-domain): the “NEET Arivihan” YouTube channel, Telegram
channel and Google Play listing are now fetched live (see §2.2–2.3) —
they are the course's working public surfaces while `events.…` is down,
but they are not Arivihan-hosted web endpoints.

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

# Independent DNS / archive / CT checks used in the second pass
curl -s "https://dns.google/resolve?name=events.arivihan.com&type=A"
curl -s "https://web.archive.org/cdx/search/cdx?url=events.arivihan.com%2F*&output=json&limit=50"
curl -s "https://crt.sh/?q=events.arivihan.com&output=json"
```
