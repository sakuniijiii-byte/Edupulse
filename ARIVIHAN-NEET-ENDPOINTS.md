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

### 2.6 Fourth pass — deep online research, then evidence-based guessing (2026-12-31)

This pass started from web research (batch-offer posts, video descriptions,
press coverage) and only then guessed. HTTP fetching was limited to hosts
that research showed are **publicly linked as student-facing** (“Website
Link”, “Study on the Web”, purchase/diagnostic shortlinks). Guessed and
CT-log operational names were checked at DNS level only (see §2.6.3).

#### 2.6.1 New live NEET host found via research: `pinjratod-analysis.arivihan.com`

Not guessed blindly — the name appears verbatim as “Website Link:
https://pinjratod-analysis.arivihan.com/” in Doctors Batch 2027
free-class video descriptions (search-surfaced via the Shivani/faculty
channels), and forwarded Doctors Batch posts use it as the diagnostic entry
point (“Pehle 1000 users ko ₹2,499 … warna … ₹9,999”).

| URL | Evidence |
|---|---|
| `https://pinjratod-analysis.arivihan.com/` | **Live.** Title “Arivihan · Pinjratod Analysis”. Hinglish landing: “Let's find where your next marks are leaking… Apni NEET performance ka detailed AI Analysis sirf 2 minute me pao.” **STEP 1 Paper Code** (“OMR sheet ke top par likha hota hai”), **STEP 2 OMR Sheet** drag-&-drop / Browse Files, “JPG PNG PDF Max 10 MB”, “Aapki OMR aur marks 100% secure rehte hain”. Root page fetched only — **no paper code entered, no file selected/uploaded, nothing submitted.** Google DoH: CNAME (TTL 300) to the same `k8s-internalprodarivi-…ap-south-1.elb.amazonaws.com` ELB → same 3 IPs as apex/app/browser. Wayback CDX (collapsed, limit 50): exactly **one** capture — root, 2026-07-19, HTTP 200. |

Shortlinks followed live this pass (fetcher final URL; campaign parameters
are stripped by the fetcher, targets below are what resolved):

| Shortlink | Label in source | Resolves to |
|---|---|---|
| `bit.ly/3Rtc94e` | “Visit Our Website” (PINJRA TOD videos) | `pinjratod-analysis.arivihan.com/` |
| `bit.ly/3TpFoW8` | “quick diagnostic lo…” (Doctors Batch posts) | `pinjratod-analysis.arivihan.com/` |
| `bit.ly/4wokzt0` | “Get Your NEET Analysis” (video descriptions) | `pinjratod-analysis.arivihan.com/` |
| `bit.ly/4wDZdrr` | “Download the ARIVIHAN App” (PINJRA TOD videos) | Play `id=arivihan.technologies.doubtbuzzter2` |
| `bit.ly/4buFoKI` | Doctors Batch buy / EarlyBird posts | Play `id=arivihan.technologies.doubtbuzzter2` |

Labelled but **not individually fetched** this pass (targets inferred only
from the fetched pattern above — treat as unconfirmed): `bit.ly/4tgrwM7`
(channel-links #1), `bit.ly/4f4Jfka`, `bit.ly/4ff2QOA`, `bit.ly/4bCfxk5`,
`bit.ly/4zPYzsm`, `bit.ly/4gKpajD` (app-download labels),
`bit.ly/44nr6ba` (analysis label), `bit.ly/NEETArivihan-App` (EarlyBird
label), `bit.ly/4w3Xb3C` (diagnostic repost). `bit.ly/4C4629g`
(“NEETGPT Pre-Registrations Open”, seen again in Nov video descriptions)
remains unresolved via the fetcher (HTTP 500 in pass 1) — plausibly the
dead `events.…` landing, still inference only.

#### 2.6.2 Doctors Batch / PINJRA TOD timeline (search-surfaced; fetched where noted)

- **28 June (year as described):** “PINJRA TOD | Revolution For NEET
  Droppers | Belief Launch LIVE” — description: unveiling **Doctors Batch
  2027**, “Through Advitiya 2027”, event date 28 June 7 PM. Its links are
  `bit.ly/4wDZdrr` (app) and `bit.ly/3Rtc94e` (→ pinjratod-analysis, above).
  The same description contains a WhatsApp channel (`whatsapp.com/channel/0029Vb7K…`)
  and Instagram (`instagram.com/neetdropper…`) — both truncated in every
  snippet/extraction obtained, full handles **not** recovered this pass.
- **Early July:** search-surfaced forwarded posts (Telemetr mirrors of
  faculty/other NEET channels and the `@drshivani` channel snippet)
  announce Doctors Batch Day 01–06 free YouTube classes (Anushka Ma'am,
  Shivani Ma'am, Prince Sir), a 7-day trial claim in a Short title, and
  “Doctors Batch - Starts 6th July, Orientation LIVE 5 PM”. Offer repeated
  across posts: ₹9,999 → **₹2,499 first 1,000 students**. Features claimed
  in-post: Pinjratod Analysis, Personalised Path, Interactive Live
  Classes, Live DPP Discussion. These posts are second-hand mirrors/
  snippets, not pages fetched directly this pass (except as noted next).
- **Fetched directly:** `https://t.me/s/anushkamaamchemistry` (chunk 0,
  posts 3490–3501+, 13 Oct–2 Nov): PDF notes (Alkenes, Alkynes and
  Benzene), live-class links, and embedded video descriptions that
  corroborate earlier passes — e.g. “📌 Study on the Web:
  https://app.arivihan.com” (AIR-1 Mahesh session) and a direct
  “NEET GPT Pre registrations open: https://events.arivihan.com/” line.
  Faculty channel `@drshivani` (Dr Shivani Bhargava Biology) was
  search-surfaced only this pass.
- **Nov–Dec:** the NEETGPT push documented in §2.1–2.4 (₹1,499 → ₹2,999 →
  ₹999/₹499 offers), same Play-app funnel, overlapping faculty
  (Anushka/Shivani/Prince). A further batch name, **Yoddha Batch
  (RE-NEET 2026)**, appears in channel snippets — no endpoint found for it.

**Doctors Batch vs NEETGPT — still unconfirmed.** Public evidence shows a
June/July Doctors Batch 2027 push (PINJRA TOD, ₹2,499/₹9,999, OMR-analysis
funnel) followed by a Nov NEETGPT push (₹1,499/₹2,999, `events.…` funnel),
both into the same app with overlapping faculty. Whether NEETGPT renamed,
repacked or runs alongside Doctors Batch cannot be settled from public
pages (in-app catalogue has remained login-gated in all passes). Do not
equate them.

#### 2.6.3 Guessing round 2 — DNS-first, evidence-derived names only

Marketing-style guesses from research batch names, sandbox DNS
(`getaddrinfo`), **all no-DNS** (`Errno -5`): `pinjratod.`, `advitiya.`,
`doctors-batch.`, `dropper.`, `droppers.`, `neetdroppers.`, `yoddha.`,
`abhyas.`

CT-log names from pass 2, re-checked this pass: `personalised-path.`,
`video-service-prod.`, `psl-service-prod.`, `antmedia.`, `vastu-colab.`,
`kibana.`, `netbird.nonprod.`, `test.acecloud.`, `agent.acecloud.` (and
the `acecloud.` base) **do resolve** — sandbox DNS for all of them, with
Google DoH sample-verification (Status 0, direct A records, *not* the main
ELB) for `personalised-path.`, `kibana.` and `test.acecloud.`.
`tutor.` still returns no A record in the sandbox resolver
(`Errno -2`), consistent with the dangling CNAME in §2.5.

**Deliberate restraint:** those operational-sounding names (logging-UI,
media-service, nonprod-VPN and staging/agent flavoured) were **not
HTTP-fetched** this pass. There is no evidence any of them is a
student-facing course endpoint, and fetching admin/operational roots is
outside a no-login public-marketing probe. Corrected status vs pass 2:
“exists in CT logs” → “also currently resolves in DNS”; still **not** a
usable NEET endpoint on current evidence. (Operational addresses omitted
from this report.) Wayback CDX sample for `browser.arivihan.com*`
(first 50 collapsed entries) showed only `_next/static` assets from
2026-11-14/12-12 — no new HTML routes in that slice (later entries unread).

#### 2.6.4 Disambiguation + press/company research context (search-sourced)

- **`neetgpt.com` is not Arivihan's NEETGPT.** Fetched this pass: it
  redirects to a GoDaddy “domain for sale / parked” page. A third-party
  Telegram channel post promoting it as a free predictor does not make it
  an Arivihan endpoint. Arivihan's NEETGPT funnel remains §2.1–2.3.
- **Funding (press/registry reporting, not probe evidence):** Series A
  announced 2026-09-30 — $10M from existing investors Accel + Prosus
  (some outlets $10.2M incl. ~$0.2M GSF-linked angels), total raised
  >$15M; pre-Series A $4.17M (July 2025, Prosus-led); seed $750k via
  Accel Atoms (Mar 2024, per Elets 2025-07-31). Valuation ~₹570 crore
  (~$60M) is Entrackr/regulatory-filing-based reporting (Accel ~23.54%,
  Prosus ~18.57% post-round), not a company-announced figure. Latest
  reported financials: FY25 revenue ₹3.14 crore, net loss ₹4.45 crore
  (FY24 revenue ₹21.29 lakh); FY26 not yet filed at reporting. Company-
  cited claims in coverage: ₹51 plan drew ~4–4.5 lakh students; ~5,000
  used the NEET offering in the recent cycle, three top-100 ranks (TOI).
  Founding year is reported inconsistently (2022 in most coverage,
  2024 in Entrackr) — flagged, not resolved here.
- **Unofficial APK mirrors** (search-surfaced, nothing downloaded):
  Aptoide lists v2.23.76 (2026-11-26), APKPure v2.23.83 (2026-12-26) for
  package `arivihan.technologies.doubtbuzzter2`. Third-party mirrors,
  not official endpoints.

### 2.7 Fifth pass — Doctors Batch 2027 deep probe (2026-12-31)

Doctors Batch probed on its own surfaces (not via NEETGPT pages). Fetched
directly this pass: three YouTube pages (incl. Reloaded launch transcript
chunks 1 and 4; chunks 2–3 unread), two faculty Telegram pages
(`@drshivani` chunk 0; `@anushkamaamchemistry?before=3380` chunk 0),
Play listing chunk 1, pinjratod-analysis via two more shortlinks, and a
single root GET to `personalised-path.…`. No login, join, comment, form or
upload anywhere; WhatsApp/Instagram pages themselves were not fetched
(only their URLs as printed in fetched descriptions).

#### 2.7.1 Positioning and claimed features (fetched description text)

Target audience as printed: **English-medium droppers** (Part-4 free-class
description: “exclusively for English Medium Droppers”); Play “What's new”
calls the December dropper push “for 12th-pass repeaters”. Reloaded is
pitched not as lectures alone but as “ARIVIHAN's next-generation learning
and improvement system” (launch description) / “an improvement system that
helps you learn, analyze, and perform better every day” (orientation
description). Feature lists in the two fetched Reloaded descriptions:

- Complete NEET 2027 syllabus; NCERT-focused Biology; Physics/Chemistry
  concept mastery; PYQs, revision sessions, exam strategy.
- Daily Practice Questions (DPPs); chapter-wise **and** full-length mock
  tests; detailed test analysis & improvement reports.
- Personal mentorship & individual guidance; time management;
  personalised study roadmaps (launch) / consistent progress tracking
  (orientation); doubt support — orientation description specifies
  “24×7 Doubt Support”, launch description says only “Doubt Support”.
- Play listing (chunk 1 fetched, “Updated Dec 23, 2026”) carries a shorter
  variant under the spelling “Doctor's Batch: NEET 2026 & 2027”: live and
  recorded classes, personalised practice for weak topics, NEET mock
  tests/PYQs/test series. No price in the listing text.

All of the above is marketing/description copy; the batch content itself
sits behind the app (see §2.5/§4) and was not entered.

#### 2.7.2 Videos fetched directly + spoken specifics (Reloaded launch)

| Video | Channel | Dated | Fetched figures | Description links (resolved where fetched) |
|---|---|---|---|---|
| `watch?v=jDNn9zt3A8A` Part-4 FREE Biology (Cell) | NEET With Arivihan (`@NeetWithArivihan`) | 2026-07-11 | 56:49, 1,784 views | `bit.ly/4vzyATr` app (unfetched), `bit.ly/44xqoYO` “Website Pinjaratod” (**→ pinjratod-analysis**, fetched), `rebrand.ly/ArivihanNEET_App`, Telegram, WhatsApp, Instagram (full URLs, §2.7.5) |
| `live/ySi-SNZBPl8` Doctors Batch Reloaded Launch | NEET Arivihan (`@NEETArivihan`) | 2026-07-27 | 39:28, 6,555 views | `bit.ly/4ff2QOA` app (unfetched), `bit.ly/4wokzt0` analysis (→ pinjratod-analysis, pass 4) |
| `live/G0kSGQKT0Xk` Reloaded Orientation | NEET With Arivihan | 2026-07-29 | 21:45, 4,843 views | `bit.ly/4wrphX1` “Pinjra Tod Analysis” (**→ pinjratod-analysis**, fetched), `bit.ly/3Tm9eeq` app (unfetched) |

Reached via shortlink: `bit.ly/4xdrS6Y` (orientation post label) →
`youtube.com/live/G0kSGQKT0Xk` (fetched above).

Spoken detail from the launch transcript (chunks 1+4; presenter teaches
Physical Chemistry live per §2.7.3 — name not stated in the fetched
excerpts, so unattributed here):

- **Pinjra Tod analysis flow as described:** web flow asks NEET/subject
  scores (4–5 questions) → overview diagnosis (syllabus-coverage vs
  accuracy/silly-mistakes vs speed/practice vs temperament) → deeper
  subject questions → subject-wise “gold mine chapters” (weak
  high-weightage chapters) → personalised roadmap/path; then study →
  test → AI weak-topic questions → speed/accuracy loop.
- **Delivery:** two lecture tracks — live lectures through the year
  (syllabus incomplete) **and** detailed one-shots (syllabus complete;
  revise + solve questions), recorded by the same teachers; AI assigns
  track per chapter after profiling; notes/DPPs included; chapter-wise
  test after each chapter. All classes on a smart board; said to work on
  Android, laptop and via web browser.
- **Schedule as spoken:** month plan Aug→Feb shown on screen; classes
  1.5 hours, 3/day (Physics, Chemistry, Biology) Mon–Sat; timings in-app
  with batch details. Buy/install “after the 29th” to start (launch was
  27 July; orientation 29 July); missed first 4–5 lectures repeated;
  extra Sunday classes clear backlog. Tests: part tests after 1–2
  chapters, every alternate Sunday, AI weak-topic follow-up questions;
  full-syllabus mocks near completion; test schedule promised on
  Telegram/app. **Price spoken: ₹2,499** (“≈₹200/month”).
- Note the tension with §2.6.1: the pinjratod-analysis *landing page*
  shows an OMR-upload flow (paper code + sheet), while the launch
  transcript describes a questionnaire flow. Whether these are steps of
  one funnel or successive versions is **not confirmed** by fetched text.

#### 2.7.3 Faculty and free-class week — primary posts vs conflicting mirrors

Fetched Telegram posts (primary, dated in-page):

- `@drshivani` (Dr Shivani Bhargava Biology), posts 3064–3073:
  15 June live links (incl. forwarded `ArivihanNeet` “All Disorders -
  Human Physiology” 10 AM); 23 June `#pinjratod` Short (`5qHRhyRTJAA`);
  **28 June** “Selection kyu nahi horaha…” PINJRA_TOD live 7 PM
  (`h5YQBkm1QqA`); **5 July** first FREE class post (`eZNel0fjjE4`),
  “Doctors Batch aab 7 Days ke liye trial FREE!!” Short
  (`aw42jZdIQ2U`) and `CELL BIO LEC1.pdf` (19.5 MB).
- `@anushkamaamchemistry?before=3380`, posts 3336–3345 (6–10 July):
  `fundamentals of Chemistry 2.pdf` (7 July); **9 July post 3339 —
  “i will be Taking Physical Chemistry in Doctors Batch”**, all-teacher
  mentorship included, no code needed, YouTube stays complete Chemistry,
  “3 stars hai chemistry me” (three chemistry teachers), “best Team …
  BIO and Physics”; 9–10 July free Organic-fundamentals classes 7 PM
  (`IF73SyvxIXM`; embedded description labels analysis `bit.ly/4yjS0hx`,
  app `bit.ly/4pjTMet` — both unfetched). Launch transcript (chunk 4)
  adds, in answer to a student, that her Organic lectures will be
  recorded one-shots and “Mohit Sir will be teaching you live” (subject
  not stated in the excerpt).

Search-surfaced mirror posts (Telemetr copies in third-party channels)
agree on outline but **conflict on Day 04–06 faculty/timings and the
6 July orientation time** (5 PM in one mirror, 6 PM in another; Day 04
as Ritu Ma'am Cell Biology 3 PM (`mGL9LVCK-8I`) in one, Surya Sir Basic
Mathematics 9 AM in another; Day 05/06 as Anushka evenings
(`IF73SyvxIXM`, `979dyu5Yok0`) vs Shivani mornings (`qhhNQNWMVNc`,
`jDNn9zt3A8A`)). Two runs (early-July free week vs late-July Reloaded)
conflated in mirrors is a plausible explanation — inference only; the
mirror schedule is **not** presented as fact. Unfetched IDs seen only in
descriptions/snippets: `eZNel0fjjE4`, `TzeL9IfCFd0`, `h5YQBkm1QqA`,
`979dyu5Yok0`, `mGL9LVCK-8I`, `qhhNQNWMVNc`, `aw42jZdIQ2U`. Correction to
§2.6.2: the “25 Years PYQs / 6500+ questions” line in one mirror feed
belongs to a separate Oswaal book-ad post in that feed, **not** to
Doctors Batch — do not cite it as a batch feature.

#### 2.7.4 Price, offers, trial — evidence tiers

- **Spoken (primary):** launch transcript chunk 4 — ₹2,499.
- **Forwarded offer posts (search-surfaced mirrors, repeated copy):**
  “₹9999 ➝ सिर्फ ₹2499/- First 1000 Students only … price वापस ₹9999”
  with rotating buy shortlinks `bit.ly/4buFoKI` (→ Play, pass 4),
  `bit.ly/4f4Jfka`, `bit.ly/4wB17ZO` (unfetched) and “OFFER ENDS TONIGHT
  11:59 PM” urgency lines (copy repeats across days — expiry as posted
  in-post, not independently verified). Orientation-seat links:
  `bit.ly/4xdrS6Y` (→ orientation video, fetched), `bit.ly/4yN9B1S`
  (unfetched).
- **Trial claim (primary post, terms unconfirmed):** “Doctors Batch aab
  7 Days ke liye trial FREE!!” (Shivani channel, 5 July + Short). No
  trial terms page fetched.
- **Analysis-labelled shortlinks fetched → pinjratod-analysis root:**
  pass 4 (`3Rtc94e`, `3TpFoW8`, `4wokzt0`) + this pass (`44xqoYO`,
  `4wrphX1`). App-labelled links (`4vzyATr`, `3Tm9eeq`, `4ff2QOA`,
  `4pjTMet`, `4bCfxk5`) left unfetched — Play pattern from fetched
  samples only, targets unconfirmed individually.
- No Doctors Batch price appears on any fetched landing page text
  (pinjratod-analysis root, Play listing, video descriptions) — price
  evidence is spoken/post copy only. Current (December) Doctors price:
  not fetched; December surfaces push NEETGPT pricing instead (§2.4).

#### 2.7.5 Doctors-specific hosts/endpoints (attempts this pass)

| Endpoint | Result |
|---|---|
| `https://pinjratod-analysis.arivihan.com/` | Live (pass 4; re-fetched via `44xqoYO`/`4wrphX1`, same OMR landing). `/robots.txt` attempt via fetcher failed — no robots/sitemap text obtained; no further paths guessed, nothing uploaded. |
| `https://personalised-path.arivihan.com/` | **Single root GET attempted this pass → fetcher HTTP 500**, no content; Wayback CDX `personalised-path.arivihan.com*` → `[]` (zero captures). Supersedes pass 4's DNS-only status **for this host only**: resolves in DNS but serves no public landing at root (backend-like behaviour is inference). No API/path guessing was done. All other CT operational names remain DNS-only (§2.6.3). Marketing “Personalised Path” is a feature name in fetched copy; that this host serves it is plausible but not proven by any fetched link. |
| `https://app.arivihan.com/` (web study) | Speaker in launch transcript directs students to the web browser/app; Anushka's Nov description (pass 4) prints “Study on the Web: https://app.arivihan.com”. Store/catalogue behaviour as in §2.5 — batch content not entered. |
| Apex Doctors landing | **None found:** `site:arivihan.com "Doctors Batch"` search returned only homepage/`events.`/`/sambhav`/`/refund-policy`; guesses `/pinjratod`, `/advitiya` fetch-failed this pass (cf. `/doctors-batch` etc., pass 3). |
| Socials (full forms, from fetched descriptions) | WhatsApp: `https://whatsapp.com/channel/0029Vb7KOZ2E50UfBKnMOT0j`; Instagram: `https://www.instagram.com/neetdropper.arivihan/`. Printed in Part-4 and Reloaded-launch descriptions — resolves pass 4 truncation. Pages not fetched. |
| Play listing | Chunk 1 fetched: “Doctor's Batch: NEET 2026 & 2027” bullet + “NEET Dropper Batch is LIVE!” What's-new (updated 2026-12-23 in fetched text). |

#### 2.7.6 Still unconfirmed

Doctors Batch lifecycle from public evidence is now: 28 June PINJRA TOD
launch → 5–11 July free classes/trial claim → 27 July Reloaded launch →
29 July Reloaded orientation → (in-app delivery) → November NEETGPT
public push → December Play “Dropper Batch LIVE” note. Whether
Doctors Batch was renamed/repacked into NEETGPT, or the two are parallel
₹2,499/₹2,999 tiers, no fetched page states — relationship remains
**unconfirmed**. Complete faculty roster (only Shivani/Anushka/Ritu/
Prince/Surya/Mohit are named across sources, subjects partial), DPP/mock
counts, trial terms, December Doctors price, and the OMR-vs-questionnaire
relationship (§2.7.2) are likewise open. Batch content remains in-app.

### 2.8 Sixth pass — “access NEETGPT”: more tools and guesses exhausted (2026-12-31)

Question posed: the `events.…` host (§2.1–2.4) cannot be opened — can any
other tool, archive or guessed successor name reach NEETGPT on the web?
Short answer: **no public web access route to NEETGPT was found.**
`events.` does not exist in DNS (nothing can fetch a non-existent name;
only its search-index text and the Nov Short QR survive, §2.4), and the
one guessed successor-shaped host that does resolve (`neet-gpt.`, below)
answers **503** at its root — there is no public landing to open. The
working access remains the official funnel already documented: Play app
(all fetched enrol shortlinks), `app.arivihan.com` web onboarding/store,
YouTube/Telegram/WhatsApp/Instagram. No login was attempted anywhere in
this pass; operational-sounding names were DNS-checked only.

#### 2.8.1 Archive / tool sweep for `events.` (beyond Wayback, pass 2)

| Tool / archive | Query | Result |
|---|---|---|
| Common Crawl `collinfo.json` (fetched ✓) | index list | Nov 2026 = `CC-MAIN-2026-47` (6–19 Nov, the pre-reg window), Dec 2026 = `CC-MAIN-2026-51` (1–14 Dec) identified for querying. |
| Common Crawl CDX index API via fetcher | `url=events.arivihan.com*` (Nov index); `url=neet-gpt.arivihan.com*` (Nov + Dec indexes) | **Inconclusive:** fetcher returned HTTP 500 / generic fetch failure on every index query (empty-result responses cannot be distinguished from errors through this fetcher). Not proof of no captures — reproduce commands in §6 for a local `curl`. |
| archive.today | `archive.ph/newest/https://events.arivihan.com/` | Fetch failed — no result obtained (inconclusive). |
| Memento Time Travel | `timetravel.mementoweb.org` API, Nov 2026 timestamp | Fetch failed — no result obtained (inconclusive). |
| urlscan.io API | `domain:events.arivihan.com`, `domain:neet-gpt.arivihan.com` | Both `{"results": [], "total": 0}` — **with caveat** `"search_date_limit_days": 30` in the response (API window), so this only excludes recent (last-30-days) grabs. |
| crt.sh | exact `events.` (pass 2: “None found”); exact `neet-gpt.` (this pass) | `neet-gpt.` fetch failed via fetcher — inconclusive; wildcard-cert explanation from pass 2 still applies. |
| HackerTarget passive DNS | `hostsearch/?q=arivihan.com` (fetched ✓) | 21 hosts listed; **no** `events.`/`neetgpt.`/`meri-ncert.` or other student-facing NEETGPT successor. New-vs-earlier names are operational-sounding (`metabase.`, `n8n.`, `tutor-prod.`, `dheeraj.acecloud.`, `dheeraj-pdf-circle.acecloud.`, `suryansh.acecloud.`) — sandbox DNS check this pass: **all resolve** (existence only; not HTTP-probed, addresses omitted). |
| Exact web search | `"neet-gpt.arivihan.com"`, pre-reg/enrol-link queries | No indexed page for the `neet-gpt.` host itself (results were the known channel/Telegram/browser surfaces). Official enrolment references remain Nov-era: `bit.ly/4C4629g` and direct `events.…` in video descriptions — retrying `4C4629g` through the fetcher this pass still gave HTTP 500 (destination **unconfirmed**; do not assume it was repointed to `neet-gpt.`). |

Wayback (pass 2: availability empty + CDX wildcard `[]`) remains the only
archive with a clean negative. Combined verdict for `events.`: text
survives in search indexes only; no archive copy was obtained.

#### 2.8.2 Guessed successor hosts — one DNS hit: `neet-gpt.arivihan.com`

Sandbox DNS (`getaddrinfo`) guesses from NEETGPT feature/enrolment terms —
**no-DNS:** `meri-ncert.`, `physics-coach.`, `ai-revision.`, `gpt.`,
`neetgpt-batch.`, `enroll.`, `enrol.`, `join.`, `register.`
(plus pass 3/4 lists). **Hit:**

| Candidate | Evidence |
|---|---|
| `https://neet-gpt.arivihan.com/` | **Resolves** (sandbox + Google DoH Status 0 + HackerTarget `dnslookup`, all this pass): CNAME (TTL 300) → `k8s-neetgptprod-8436742ca2-1261483458.ap-south-1.elb.amazonaws.com` → 3 A records (TTL 60) on a **separate ELB** from the main `k8s-internalprodarivi` set (§2.5). The cluster label “neetgptprod” + name make a NEETGPT production successor likely (**inference from DNS labels only** — no fetched page links this hostname). `www.neet-gpt.` does **not** resolve. |
| `https://neet-gpt.arivihan.com/` (https + http), `/meri-ncert/demo`, `/robots.txt` | Fetcher: all failed. **Reader-proxy proof (Jina):** `r.jina.ai/https://neet-gpt.arivihan.com/` and `…/meri-ncert/demo` both return the origin's **“503 Service Temporarily Unavailable”** — fetcher failures reflect the origin response, not a sandbox artefact. No healthy public landing/demo route exists at those URLs (inference: product/API-cluster ingress with no public root route, cf. `personalised-path.` HTTP 500 in §2.7.5; in-app traffic on specific authenticated paths was not probed and is not evidenced either way). Wayback CDX `neet-gpt.arivihan.com*` → `[]`. |

No further path/API guessing was done on `neet-gpt.` beyond the one
transplanted, previously-indexed path (`/meri-ncert/demo` from `events.`).

#### 2.8.3 Lookalike disambiguation

A YouTube channel named “NEETGPT” (`@NEETGPT-z1m`, search-surfaced) is
**not** evidenced as Arivihan's: channel-page fetch returned a malformed
401 fragment, and its fetched Short (`-yTjWwZmbnQ`, 2026-11-12, 30 views)
carries generic test-series copy with no Arivihan/Play/`events.` links.
Do not use it as an access route (official surface is `@NEETArivihan`,
§2.3). Cf. also `neetgpt.com` = parked for-sale domain (§2.6.4).

#### 2.8.4 Verdict — what “access” actually exists today

- `events.arivihan.com` — **inaccessible in principle while NXDOMAIN**;
  no archive copy obtained via Wayback/urlscan/passive tools above
  (Common Crawl/archive.today/Memento inconclusive through this fetcher;
  §6 commands settle them locally).
- `neet-gpt.arivihan.com` — **DNS-live but web-inaccessible**: origin 503
  at root and at the transplanted demo path. Guessing found the host;
  no tool can turn a 503 product ingress into a course page, and the
  authenticated app surface behind it was not (and per constraints will
  not be) entered.
- Working public access = the funnel in §2.2–2.3 + §2.7.5 (Play app,
  `app.`/`browser.` onboarding-store, `pinjratod-analysis.` for Doctors
  Batch, YouTube/Telegram/WhatsApp/Instagram). What would change this
  verdict: `events.` DNS returning, `neet-gpt.` root returning 200 to a
  local `curl -sI` (§6), or an official post/video publishing the
  `neet-gpt.` URL — none observed as of 2026-12-31.

### 2.9 Seventh pass — retry probing with the downloaded tools/skills (2026-12-31)

Ran the stack downloaded in `tools/TOOLS-AND-SKILLS.md` (`ce18841`)
following `tools/skills/arivihan-endpoint-probing/SKILL.md`. Results split
by where the tool could actually run: bash-native (DNS only — sandbox
egress blocks general HTTPS) vs fetcher-mediated (the same passive sources
`sub_passive` uses, queried via `fetch_page`). No login/form/upload;
operational names remain DNS-only with addresses omitted.

| Tool (as run) | Result |
|---|---|
| dnspython 2.9.2 via system resolver (`A`+`CNAME` × 9 hosts) | `events.` → NoAnswer on A and CNAME (no data; cf. authoritative DoH NXDOMAIN §2.4/§2.8 — resolver exception wording differs, substance agrees). `neet-gpt.`/`pinjratod-analysis.`/`app.` → CNAME + 3×A as before. `personalised-path.` → direct A, no CNAME. **`tutor.` → A = NXDOMAIN exception while CNAME returns its ELB target** — type-level confirmation of the dangling record (§2.5). Operational passive names `metabase.`/`n8n.`/`tutor-prod.` → resolve (main-ELB CNAME pattern / direct A) — existence only, not probed. |
| `sub_passive.py arivihan.com` (bash, 38.4 s) | Keyless sources crtsh/rapiddns/urlscan/wayback each failed `<urlopen error TLS/SSL connection has been closed (EOF)>`; securitytrails/virustotal/chaos skipped (no keys), subfinder skipped (binary not installed, §2.8/pass 7). Output: `0 hosts … nothing found, no file written` — a sandbox-egress failure, **not** negative evidence. |
| waybackpy 3.0.6 (`WaybackMachineCDXServerAPI`, events 2026, max_tries=1) | `SSLError … Max retries exceeded … web.archive.org/cdx/…` — same egress block. `cdxt --ia iter 'events.arivihan.com*'` produced no output lines (pipe-masked exit) — inconclusive. Local commands remain in §6. |
| httpx (Python) 0.29.0 | Not re-run against Arivihan hosts: bash TLS egress to non-allowlisted hosts already proven to fail (pass 7 wayback attempt); no new site evidence obtainable here. |
| webapp-testing skill (vendored) | Read and applied as workflow only: Playwright not installed (python and node imports fail; browser downloads impossible under sandbox egress), so no browser run. The authored probing skill's guardrails governed this pass. |
| RapidDNS (sub_passive keyless source, via fetcher) | Guest view: **Total 135** records; rows 1–100 obtained (all 3 chunks) are **only** `arivihan.com`/`www` rows — A/AAAA ELB churn Mar–Dec 2026, Google MX rows (2026-09-06), Route53 NS ×4 dated 2026-11-16 (incl. `ns-848.awsdns-42.net`, the SOA authority seen for `events.` in §2.4). `?page=2` returned the identical first page — rows 101–135 not obtained. No other subdomain in the obtained rows. |
| CertSpotter API (CT, via fetcher) | 10 issuances returned: `*.arivihan.com` wildcard ×7 (latest issued 2026-12-26, valid to 2027-07-12; rest wildcard+apex combos / one wildcard-only), `vastu-colab.` ×2 (2026-10-30, 2026-12-28), `netbird.nonprod.` ×1 (2026-11-02). **No** `events.`/`neet-gpt.`/`app.`/`pinjratod-analysis.` SANs (wildcard covers them); free-API list may be recent-truncated — caveat recorded. |

**Verdict unchanged.** Where tools can run here (DNS), they reproduce
§2.5–§2.8 exactly. Network sources either TLS-fail from bash (recorded
per-tool above; local runs per `tools/TOOLS-AND-SKILLS.md` remain the path
for live Common Crawl/subfinder queries) or, via the fetcher, add no new
student-facing host (RapidDNS obtained rows = apex/www only; CertSpotter =
wildcard + already-known operational names). `events.` remains
inaccessible, `neet-gpt.` remains 503-at-root, and the working access
funnel (§2.8.4) is unchanged.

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
| `events.` via other archives/tools (§2.8.1) | Wayback clean-negative (pass 2); urlscan 0 in 30-day API window; Common Crawl / archive.today / Memento attempts inconclusive through the fetcher — no archive copy obtained. |
| `neet-gpt.arivihan.com` as web access (§2.8.2) | DNS-live successor-shaped host (CNAME `k8s-neetgptprod-…`, separate ELB) but origin **503** at root/`/meri-ncert/demo` (reader-proxy proof); no public landing. `www.neet-gpt.` no-DNS. |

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

# Fourth-pass checks (pinjratod-analysis host; CT names DNS-only - do not fetch)
curl -s "https://dns.google/resolve?name=pinjratod-analysis.arivihan.com&type=A"
curl -s "https://web.archive.org/cdx/search/cdx?url=pinjratod-analysis.arivihan.com*&output=json&limit=50&collapse=urlkey"
curl -sIL https://bit.ly/3TpFoW8   # diagnostic shortlink -> pinjratod-analysis root

# Fifth-pass Doctors Batch checks (root/DNS/archive only - no upload, no API paths)
curl -sIL https://bit.ly/44xqoYO   # "Website Pinjaratod" -> pinjratod-analysis root
curl -sIL https://bit.ly/4xdrS6Y   # Reloaded orientation -> youtube.com/live/G0kSGQKT0Xk
dig personalised-path.arivihan.com   # resolves; root GET gave HTTP 500 via fetcher (pass 5)
curl -s "https://web.archive.org/cdx/search/cdx?url=personalised-path.arivihan.com*&output=json&limit=30&collapse=urlkey"

# Sixth-pass NEETGPT-access checks (see §2.8; DNS/passive/archive only, no login)
dig neet-gpt.arivihan.com
curl -s "https://dns.google/resolve?name=neet-gpt.arivihan.com&type=A"
curl -sI https://neet-gpt.arivihan.com/        # expect 503 origin response (pass 6)
curl -s "https://api.hackertarget.com/hostsearch/?q=arivihan.com"
curl -s "https://urlscan.io/api/v1/search/?q=domain%3Aevents.arivihan.com"
curl -s "https://index.commoncrawl.org/CC-MAIN-2026-47-index?url=events.arivihan.com*&output=json"
curl -s "https://index.commoncrawl.org/CC-MAIN-2026-47-index?url=neet-gpt.arivihan.com*&output=json"
curl -s "https://web.archive.org/cdx/search/cdx?url=neet-gpt.arivihan.com*&output=json&limit=50&collapse=urlkey"

# Seventh-pass tool retry (see §2.9 + tools/TOOLS-AND-SKILLS.md; sandbox egress may block bash here)
curl -s "https://api.certspotter.com/v1/issuances?domain=arivihan.com&include_subdomains=true&expand=dns_names"
curl -s "https://rapiddns.io/subdomain/arivihan.com?page=1"
PYTHONPATH=tools/vendor/pylib python3 -c "import dns.resolver; print(list(dns.resolver.resolve('neet-gpt.arivihan.com','CNAME')))"
python3 tools/vendor/src/sub-passive/sub_passive.py arivihan.com   # local: keyless sources live; sandbox bash TLS-blocks them
```
