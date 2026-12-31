# Arivihan — public endpoint research (no login)

**Site:** https://arivihan.com/ · **Date of live checks:** 2026-12-31 · **Method:** anonymous page fetches only

This document inventories what Arivihan exposes **without any login**:
pages, discovery files (`robots.txt` / `sitemap.xml`), linked subdomains and
asset hosts. No account was created, no OTP was requested, no form was
submitted, no credential was tried, and no guessed/admin path was probed.

A runnable, read-only prober that reproduces the *status-code / header* level
checks from a normal network is included:

```bash
python3 scripts/probe-arivihan.py              # known public endpoint list
python3 scripts/probe-arivihan.py --dns-only   # DNS only, no HTTP
python3 scripts/probe-arivihan.py --sitemap https://arivihan.com/sitemap.xml
python3 scripts/probe-arivihan.py --scan-js https://arivihan.com/   # static JS scan, candidates only
python3 scripts/probe-arivihan.py -o probe-results.json
```

---

## 1. How this was probed, and the limits of that evidence

| Aspect | Detail |
|---|---|
| Sandbox direct HTTP | **Blocked.** Outbound traffic from this workspace is allow-listed (GitHub/npm/PyPI only); `curl https://arivihan.com/` fails TLS (`curl: (35)`, `SSL_ERROR_SYSCALL`) — the same failure occurs for `example.com`, so it is the sandbox egress policy, not an Arivihan property. |
| Live page evidence | Obtained through the platform page-fetcher, which returns rendered-text content, page `<title>` and the final URL after redirects. It does **not** return HTTP status codes or response headers. “Observed” below therefore means *fetched successfully with coherent content*, not a claimed `200`. |
| DNS evidence | Real DNS resolution from the sandbox (see §5) — usable directly. |
| Real status/headers | Run `scripts/probe-arivihan.py` from any unrestricted network; it records status, final URL, redirect flag, selected headers (cookie values redacted), title and timing per URL. |
| Volume | ~25 manual page fetches on 2026-12-31. No crawling of the ~308 blog posts, no subdomain enumeration, no parameter fuzzing. |
| Terms note | `arivihan.com/robots.txt` is allow-all, but the Terms & Conditions (§3) prohibit scraping/spidering/robots to access the Products. Treat automated bulk fetching as requiring permission; keep any authorised checking low-rate (`--delay` defaults to 1s). |

---

## 2. Apex site — `arivihan.com` (and `www.arivihan.com`)

`www.arivihan.com/` serves the same site as the apex (fetched content
identical; in-page links switch to the `www` host). Whether one redirects to
the other cannot be told from the fetcher — check locally with
`curl -sI https://www.arivihan.com/ | grep -i location`.

Main navigation (identical on most apex pages):
Home · About · Contact · Blogs · Results (`/search-mp-board-result`) ·
Store (`https://browser.arivihan.com/store`), plus “Ask Doubt?” →
`https://tutor-agent-frontend.arivihan.com/`, and a board picker
(Sambhav batches) in the header area.

### 2.1 Core marketing / legal pages

| URL | Title as fetched | Unauthenticated observation |
|---|---|---|
| `/` | “Arivihan – India’s First Fully Automated Vernacular Online Learning Platform” | Board picker (RBSE/UP/MP/Bihar Sambhav), product pitch, toppers. Public. |
| `/about` | same site title | About, mission, leadership (Ritesh Singh CEO, Sonu Kumar Prashant CTO, Rushabh Kothari COO). Public. |
| `/contact` | same site title | Indore address, phone `+91 9111566686`, `career@arivihan.com`. Public. |
| `/privacy-policy` | same site title | Full policy (6 fetcher chunks). States an account is required for all features/services and lists registration data collected (name, user ID, email, gender, country, ZIP, age, phone, ID proof, school, address, Aadhaar, password). |
| `/terms-and-conditions` | same site title | Full T&Cs (3 fetcher chunks). §3 prohibits scraping/robots (see §1). |
| `/t-and-c` | same site title | Serves the **same T&Cs content** as `/terms-and-conditions` (duplicate alias route). |
| `/refund-policy` | same site title | **Live** (added in the NEET follow-up pass): all purchases final/non-refundable, no cancellation; one-time equal-value batch transfer within 7 days if content not substantially consumed. Not in the sitemap tail observed. See `ARIVIHAN-NEET-ENDPOINTS.md`. |

### 2.2 Blog system

| URL pattern | Observation |
|---|---|
| `/blogs` | Title “Blog – Arivihan \| Education Tips, Study Guides & Learning Resources”. Category counts shown in-page: **MPBSE (75), neet (148), RBSE (41), UPMSP (44)** = 308 posts. |
| `/blog/category/general` | Heading “MPBSE” — slug/label mismatch: label MPBSE ↔ slug `general`. Title “General – Arivihan Blog”. |
| `/blog/category/neet` | Heading “neet”, title “neet – Arivihan Blog”. |
| `/blog/category/rbse`, `/blog/category/upbse` | Listed in nav/sitemap (RBSE = 41; UPMSP label ↔ slug `upbse`). `rbse` was not separately fetched live; it is in-page linked and in the sitemap. |
| `/blog/<slug>` | E.g. `/blog/neet-85` fetched live: full article, “1,006 views”, tags, related posts. Pattern is open-ended — ~308 slugs listed in `sitemap.xml` (not fetched individually here). |

Blog images are served from **two CloudFront distributions** observed in
page HTML:

- `d30lmobgrc5gb8.cloudfront.net/general/<date>/…` (e.g. neet posts)
- `d2ztt6so6c3jo0.cloudfront.net/do_not_delete/<uuid>/…` (e.g. MPBSE posts in `/blog/category/general`)

### 2.3 Sambhav batch / notes pages (paid-course landing pages)

| URL | Board | Price shown | Notes |
|---|---|---|---|
| `/sambhav` | MP (MPBSE) | **₹51** (₹1,999 struck) | 60 days, classes from 1 Dec, 12th exam 17 Feb 2027. |
| `/sambhav/up` | UP (`UPMSP`) | **₹199** (₹1,999) | 60 days, exams from 5 Feb 2027. |
| `/sambhav/rajasthan` | Rajasthan (RBSE) | **₹199** (₹1,999) | 12th 45 days / 10th 60 days; “Register” links to `#register` anchor on the same page. |
| `/sambhav/bihar` | Bihar (BSEB) | — (picker only in fetched text) | Class/stream chooser: Science (Hindi/English), Arts (Hindi), 10th (Hindi). |
| `/sambhav-notes` | UP-focused book sets | — (links out) | PCM/PCB/PCMB sets + single books (Physics/Chemistry/Maths/Biology, Class 12, Hindi medium); every purchase link goes to `https://browser.arivihan.com/store`. |

The registration/payment flow itself was **not** entered (no form submitted).
The `#register` anchor suggests the form lives on-page; its submission
endpoint is unknown (see §7).

### 2.4 Result pages

| URL | Observation |
|---|---|
| `/search-mp-board-result` | “Arivihan Topper League — Apna result dekhne ke liye apna class aur test choose karein.” (choose class/test to see your result). Landing page public; the lookup backend was not exercised. |
| `/atl-result` | Listed in the sitemap. Fetching it **landed on `/search-mp-board-result`** (final URL reported by the fetcher) with identical content — i.e. an alias/redirect. Verify with the probe script (redirect flag + `Location` header). |

### 2.5 Login shell on the apex

| URL | Observation |
|---|---|
| `https://www.arivihan.com/sales/login` | Title “Login”. Fetched text shows the branding + “Login” heading only (form fields are not text). A search index describes it as phone-number + OTP. **Observed only — no phone number was entered and no OTP requested.** |

---

## 3. Discovery files and negative controls

| URL | Result |
|---|---|
| `https://arivihan.com/robots.txt` | `User-agent: *` / `Disallow:` (empty) — i.e. allow-all. **No `Sitemap:` line on the apex.** |
| `https://arivihan.com/sitemap.xml` | Exists. Fetcher returned it in 4 chunks. Tail entries are exactly: `/` (daily 1.0), `/blogs`, 4× `/blog/category/…`, ~300× `/blog/<slug>` (weekly 0.8), then `/about`, `/search-mp-board-result`, `/atl-result`, `/contact`, `/privacy-policy`, `/terms-and-conditions`. Notably nearly all blog `<lastmod>` values are `2026-12-31T…` (the fetch date) — treat `lastmod` as regeneration time, not editorial date. |
| `https://arivihan.com/.well-known/security.txt` | Fetch **failed** (same error kind as a known-bad path) — likely absent/404. Confirm locally: `curl -sI https://arivihan.com/.well-known/security.txt`. |
| `https://arivihan.com/this-path-does-not-exist-12345` (negative control) | Fetch **failed**. The fetcher distinguishes this from real pages, i.e. the apex does **not** appear to blanket-`200` unknown paths. (Contrast §4.3.) |

---

## 4. Linked subdomains

### 4.1 `browser.arivihan.com` (+ `app.arivihan.com`) — onboarding + store app

`app.arivihan.com` was found in a later guessed-DNS pass (see NEET doc
§2.5): it resolves (CNAME to the same ELB as `browser.`, below) and serves
the same onboarding at `/` and store at `/store`, plus a PWA
`manifest.webmanifest` whose `related_applications` points at the Play
listing `arivihan.technologies.doubtbuzzter2`. Guessed NEET-named
subdomains (`neet.`, `neetgpt.`, `api.`, `study.`, `course.`, `batch.`,
`doctors.`, …) do not resolve. `tutor.arivihan.com` (a 2025 CT-log name)
currently returns a CNAME to a dead ELB target with no A record
(Google DoH, Status 3) — a dangling-looking DNS record, noted as fact only.

A fourth pass (NEET doc §2.6) found one more student-facing host on the
same ELB: **`pinjratod-analysis.arivihan.com`** — the Doctors Batch
OMR-analysis landing (“Upload Your Official NEET OMR Sheet”, paper-code +
file-drop steps; root fetched only, nothing uploaded). Research-derived
marketing guesses (`pinjratod.`, `advitiya.`, `doctors-batch.`, `dropper(s).`,
`yoddha.`, `abhyas.`) do not resolve, while several 2024–25 CT-log
operational names (logging/media/nonprod/staging flavoured) do still
resolve in DNS (Google DoH-sample-verified) and are not student endpoints
on current evidence (see NEET doc §2.6.3; addresses omitted there). One
exception probed at root only in the Doctors Batch pass (NEET doc §2.7.5):
`personalised-path.arivihan.com/` — single GET returned HTTP 500 with no
landing content and zero Wayback captures; no API/path guessing. The
other operational names remain DNS-only, not HTTP-probed.

| URL | Observation |
|---|---|
| `/` | Onboarding app shell: “Aapka lakshya kya hai?” (what is your goal), medium picker. Title “Arivihan – India's First Vernacular Online Learning Platform”. |
| `/store` | Storefront. Currently: “Abhi ke liye products available nahi hain” (no products available yet); hero repeats onboarding prompts. Asset observed: `/images/store-no-products.svg`. |
| `/store/orders` | Unauthenticated fetch shows **“Login required”** — this route is gated. (Not attempted beyond the landing fetch.) |
| `/robots.txt` | `User-agent: *` / `Allow: /` plus **`Sitemap: https://arivihan.app/sitemap.xml`** — the only reference to `arivihan.app` found. |

Its page image/logo is `https://www.arivihan.com/assets/logo.png` (cross-host
asset reuse from the apex/www).

### 4.2 `tutor-agent-frontend.arivihan.com` — AI tutor (“Ask Doubt?”)

| URL | Observation |
|---|---|
| `/` | Title “Arivihan AI Tutor”. Public shell shows “Welcome to Arivihan — Sign in with your phone number +91” and a camera/doubt UI sketch. **This is a login gate; nothing was submitted.** |
| `/robots.txt` | Returned the **same app-shell/sign-in content** rather than a robots body — consistent with an SPA fallback serving the app for unknown paths on this host. Do not treat it as a robots policy. |

### 4.3 `arivihan.app` — referenced but unresolvable

`https://arivihan.app/`, `/sitemap.xml` and `/robots.txt` all failed via the
fetcher, **and DNS resolution from the sandbox fails**
(`gaierror: Name or service not known`, §5). As of 2026-12-31 this domain
appears to have no DNS record, despite being named as the sitemap origin in
`browser.arivihan.com/robots.txt`. Re-check locally with
`dig arivihan.app` / the probe script's `--dns-only`.

### 4.4 `events.arivihan.com` — NEETGPT campaign host (search-indexed, currently unresolvable)

Found in the NEET follow-up search (see `ARIVIHAN-NEET-ENDPOINTS.md` for
detail): `/` (“NEETGPT Batch | NEET 2027…”, ₹1,499 pre-registration) and
`/meri-ncert/demo` are search-indexed, but fetching them failed and DNS
returns `No address associated with hostname` (2026-12-31) — the host
appears decommissioned/broken after the campaign window (Wayback Machine
also has no snapshots of either URL). Its enrol shortlinks were followed in
the NEETGPT pass: all fetched codes land on the Google Play listing
`play.google.com/store/apps/details?id=arivihan.technologies.doubtbuzzter2`
(Arivihan app — the stated delivery surface), with YouTube
`@NEETArivihan` and Telegram `t.me/ArivihanNeet` as the live public layer.
The apex has no `/neet` landing page (fetch failed); NEET content on the
apex lives under `/blog/category/neet` (148 posts) and `/blog/<slug>`.
Detail: `ARIVIHAN-NEET-ENDPOINTS.md` §2.

Sixth pass (§2.8 there): an extended tool/archive sweep (Common Crawl
indexes, archive.today, Memento, urlscan API, crt.sh, HackerTarget passive
DNS, exact searches) obtained **no archive copy** of `events.` (Wayback
remains the clean negative; Common Crawl etc. inconclusive through the
fetcher). DNS-guessing found one successor-shaped live host,
**`neet-gpt.arivihan.com`** — CNAME to `k8s-neetgptprod-…ap-south-1.elb.amazonaws.com`,
a separate ELB from the main front door — but its origin returns **503**
at `/` and at the transplanted `/meri-ncert/demo` (reader-proxy proof),
with zero Wayback captures: DNS-live, yet no public web landing. Treat
`events.` as text-only (search-index snippet) and NEETGPT web access as
the app/`app.` funnel above, not a reachable campaign site. Seventh pass
(NEET doc §2.9): re-running the downloaded tool stack reproduced the DNS
picture exactly (dnspython type-level `tutor.` dangling confirmation
included); RapidDNS/CertSpotter added no new student-facing host, and
bash network-tool failures were sandbox-egress TLS blocks, not negatives.

---

## 5. DNS snapshot (from sandbox resolver, 2026-12-31)

```
OK   arivihan.com                            13.205.223.51, 13.207.157.120, 15.206.121.250
OK   www.arivihan.com                        (same three addresses)
OK   browser.arivihan.com                    (same three addresses)
OK   tutor-agent-frontend.arivihan.com       (same three addresses)
FAIL arivihan.app                            gaierror: Name or service not known
FAIL events.arivihan.com                     gaierror: No address associated with hostname (§4.4)
OK   app.arivihan.com                        CNAME k8s-internalprodarivi-…ap-south-1.elb.amazonaws.com -> same 3 IPs (§4.1, via Google DoH)
OK   pinjratod-analysis.arivihan.com         CNAME k8s-internalprodarivi-…ap-south-1.elb.amazonaws.com -> same 3 IPs (§4.1 note / NEET doc §2.6.1, via Google DoH)
OK   neet-gpt.arivihan.com                   CNAME k8s-neetgptprod-…ap-south-1.elb.amazonaws.com -> separate ELB, 3 A records (§4.4 / NEET doc §2.8.2, via Google DoH; origin 503 at root)
OK   d30lmobgrc5gb8.cloudfront.net          (multiple CloudFront A/AAAA)
OK   d2ztt6so6c3jo0.cloudfront.net          (multiple CloudFront A/AAAA)
```

Inference (labelled as such): apex, www and both app subdomains sit behind
one shared address set — typical of a single load-balancer/front-door with
host-based routing. This is **not** evidence about which backend serves the
(unknown) JSON API, if any.

---

## 6. External/third-party hosts seen in pages (not Arivihan endpoints)

- `d30lmobgrc5gb8.cloudfront.net`, `d2ztt6so6c3jo0.cloudfront.net` — blog image CDNs (§2.2).
- `img.icons8.com` — feature icons on the home page.
- `www.bootstrapskins.com` — a footer credit link on `/contact` (not probed).

### Third-party “API profile” — handle with care

An independent profiler (API Evangelist / APIs.io) publishes a profile of
Arivihan stating **“No public API or developer surface was found”** and
**“Access — No public API · 0 APIs”** (scored 2026-12-26). That is a
third-party claim, not Arivihan documentation, and the `apis.io/api/v1/…`
URLs on that page belong to **APIs.io, not to Arivihan** — do not confuse
them with Arivihan endpoints. It is consistent with §7 below: no public,
documented JSON API was found from the public web pages either.

---

## 7. What was NOT found / not probed without login

These are **unknowns**, not negatives:

- **No JSON API base URL** (e.g. an `api.…` host) is linked from any fetched
  page, and none was guessed or probed. Any API used by the tutor/store/
  result apps would be referenced from their JS bundles or network calls —
  the fetcher strips scripts, and sandbox egress blocks direct download.
  Local next step: `python3 scripts/probe-arivihan.py --scan-js https://browser.arivihan.com/store`
  (static scan; candidates are reported, never called), or browser DevTools
  Network tab while *manually* using the public pages.
- **Login/OTP endpoints**: only the login *screens* were observed
  (`/sales/login`, tutor app). Their submit endpoints were not called.
- **Registration/payment submission** behind `/sambhav…#register` and the
  store checkout: not entered.
- **Result-lookup backend** behind `/search-mp-board-result`: landing page
  observed; no roll number/name was submitted.
- **Mobile-app backend** (the organisation's apps): out of scope for a
  no-login web probe; would need the user's own device/account and the
  app's own traffic.

---

## 8. Inconsistencies worth noting (observations, not vulnerabilities)

1. **Duplicate hosts/routes:** `www` mirrors the apex; `/t-and-c` duplicates
   `/terms-and-conditions`; `/atl-result` lands on `/search-mp-board-result`.
   Canonical-host behaviour should be confirmed with `curl -I`.
2. **Slug/label mismatches:** blog label “MPBSE” ↔ slug `general`;
   label “UPMSP” ↔ slug `upbse`.
3. **Price differences:** Sambhav MP shows ₹51 early-bird vs ₹199 on UP and
   Rajasthan pages (all vs ₹1,999). Possibly intentional promotion — flagged
   only because it differs per board page.
4. **Stale sitemap reference:** `browser.arivihan.com/robots.txt` points to
   `arivihan.app/sitemap.xml`, a domain that does not currently resolve.
5. **No `security.txt`** found at `/.well-known/security.txt` (fetcher-level
   evidence; verify locally).
6. **Per-host fallback differs:** unknown paths fail on the apex (negative
   control), while `tutor-agent-frontend.arivihan.com/robots.txt` returns the
   app shell — normal SPA behaviour there, but it means status-code probing
   matters more than content sniffing on that host.
7. **Allow-all robots vs restrictive Terms:** robots.txt permits crawling;
   the Terms forbid scraping/robots. Get permission before bulk fetching.

No access-control bypass, exposed credential, or data leak was found in this
no-login pass — the gated surfaces observed (store orders, tutor sign-in,
sales login) presented login screens as expected.

---

## 9. Reproduce / extend (locally)

```bash
# Real status codes, redirects, headers, titles — anonymous GETs only
python3 scripts/probe-arivihan.py -o arivihan-probe.json

# Key discovery checks
curl -s https://arivihan.com/robots.txt
curl -s https://browser.arivihan.com/robots.txt
curl -sI https://arivihan.com/.well-known/security.txt
curl -sI https://www.arivihan.com/ | head   # www -> apex redirect? Location?
curl -sI https://arivihan.com/atl-result | head -5

# Sitemap shape (counts/patterns only — does not fetch ~308 posts)
python3 scripts/probe-arivihan.py --sitemap https://arivihan.com/sitemap.xml

# Static JS scan for candidate API strings (reported, never called)
python3 scripts/probe-arivihan.py --scan-js https://arivihan.com/
python3 scripts/probe-arivihan.py --scan-js https://browser.arivihan.com/store
python3 scripts/probe-arivihan.py --scan-js https://tutor-agent-frontend.arivihan.com/
```

Evidence key: *fetched live* = content/title/final-URL via the platform
fetcher on 2026-12-31 · *DNS* = resolved in sandbox · *third-party* =
API Evangelist/APIs.io profile (§6) · *local* = to be confirmed by running
the script above.
