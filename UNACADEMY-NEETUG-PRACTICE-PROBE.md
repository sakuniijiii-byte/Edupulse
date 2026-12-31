# Unacademy NEET-UG practice endpoints — probe report

- **Probed:** 2026-12-31 (anonymous, no login, no credentials sent)
- **Target:** `https://unacademy.com/goal/neet-ug/YOTUH/practice…`
- **Probe script:** `scripts/probe-unacademy-neetug-practice.mjs`
  (`node scripts/probe-unacademy-neetug-practice.mjs --self-test` → **15/15 PASS**;
  re-run live with `--topics=all --concepts=sample`, add `--probe-api` only if you
  accept fetching the robots-disallowed Next-data routes once)
- **Machine-readable evidence:** `UNACADEMY-NEETUG-PRACTICE-PROBE.json`
- **Network caveat (important):** this sandbox's direct egress to
  `unacademy.com` is blocked — both `curl` (SSL reset) and a live run of the
  probe script (`fetch failed` on every seed, recorded in the JSON) fail here.
  The live results in §2 were therefore obtained through the browser fetch
  tool against the same public URLs on 2026-12-31. HTTP *status numbers* are
  only stated where the fetch tool exposed success/failure; a generic fetch
  failure is labelled as such, not invented as a specific 404.

## 1. Scope and rules honoured

- Anonymous GETs of public, indexable pages only. No account, OTP, cookie jar,
  or subscription content was accessed or bypassed.
- `robots.txt` was read first; routes it disallows (`/api/`, `/_next/data/`,
  `/quiz/*/attempts/`, `/quiz/*/solutions/`, `/*?practice_problem=true/`) were
  **not** fetched — only recorded as URL templates. See §5.
- No question bank was copied. This report records structure only: routes,
  codes, titles, teaser sizes (“Question 1 of 5”), and link counts. The probe
  script additionally refuses to write stems/options/answers into its output
  (it keeps `__NEXT_DATA__` key-paths/types/lengths only; the self-test
  asserts that a dummy stem never leaks).

## 2. Live probe results (2026-12-31)

| # | Route | Result | Evidence |
|---|---|---|---|
| P1 | `/robots.txt` | 200 (text) | Disallows + sitemap, §5 |
| P2 | `/goal/neet-ug/YOTUH/practice/topics` | OK | Title *“NEET UG Practice Topics and Questions Online”*; **69 topic links** (§3) |
| P3 | `/goal/neet-ug/YOTUH/practice` | OK, login-walled | Title *“My Practice \| NEET UG \| Unacademy”*; educator sets (“0 of 5 attempted”, “0 of 10 attempted”), *Full syllabus — All topics • 22.7K questions*, *Previous year questions — 1 exam • 1.4K questions*; second chunk is a **Login / create your account** wall |
| P4 | `/goal/neet-ug/YOTUH/practice/topics/EXLON` | OK | *NEET UG Physical Chemistry Practice Questions*; *Quick practice — Question 1 of 5*; 19 concept links (§4) |
| P5 | `/goal/neet-ug/YOTUH/practice/topics/MKWST` | OK | *NEET UG Organic Chemistry Practice Questions*; Question 1 of 5; 25 concept links (§4) |
| P6 | `/goal/neet-ug/YOTUH/practice/topics/UGZKV` | OK | *NEET UG Kinematics Practice Questions*; Question 1 of 5; 2 concept links |
| P7 | `/goal/neet-ug/YOTUH/practice/topics/RPBED` | OK | *NEET UG Cell - The Unit of Life Practice Questions*; Question 1 of 5; 4 concept links; some options are images hosted on `uaimage.uacdn.net/quiz/…` |
| P8 | `/goal/neet-ug/YOTUH/practice/topics/EXLON/concept/BMHHP` | OK | Title *“Practice General Topics & Mole Concept - NEET UG Offered by Unacademy”*; Question 1 of 5; breadcrumb back to `EXLON` |
| P9 | `/goal/neet-ug/YOTUH/practice/topics/ZZZZZ` (bogus) | **Fetch failed** | Consistent with a 404; the fetch tool does not expose the exact status. The probe script records the real status on an unrestricted network |
| P10 | `/goal/neet-ug/YOTUH/practice/topics/EXLON/concept/ZZZZZ` (bogus) | OK — **soft fallback** | Returns the parent `EXLON` topic page (same title/H1/concepts), i.e. an unknown concept code does **not** 404. Do not trust concept URLs blindly; verify the returned H1/title |
| P11 | `/` | OK | Goal selector includes *NEET UG*; confirms the `YOTUH` goal slug used above |

Search-index corroboration (independent of the fetch tool): the indexed
snippets for the hub, `EXLON`, and `MKWST` carry the same titles and the same
“Question 1 of 5” teaser as the live fetches P2/P4/P5.

### Two behavioural findings that matter for any importer

1. **The teaser is randomised.** Fetching `EXLON` repeatedly (P4 vs P10, and
   vs the search snippet) returned the same stem with the **options in a
   different order**. “Question 1 of 5” is a rotating sample, not a stable
   first question — never fingerprint a set by its first stem or option order.
2. **No answer key was observed** in the server-rendered text of any teaser
   (options render as plain A–D). Text extraction can hide interactive state,
   so the definitive check is the probe script’s `__NEXT_DATA__` key-path walk
   (it flags keys matching `question|correct|answer|total|count|…`) on an
   unrestricted network. Until that shows a correct-option field, assume
   answers are **not** in the anonymous payload.

Every topic/concept page also carries the subscription upsell
*“Get unlimited practice with NEET UG subscription”* — the full bank behind
the teaser (22.7K questions claimed on P3) is account/subscription-gated.

## 3. Hub enumeration — all 69 NEET-UG practice topics (P2)

Pattern: `/goal/neet-ug/YOTUH/practice/topics/<CODE>` where `<CODE>` is a
5-character `[A-Z0-9]` id. The hub is the enumeration source of truth
(older search snippets show a stale taxonomy — e.g. *Cell - The Unit of
Life* previously showed “20 concepts • 65 questions”; the live page shows 4
concepts).

### Chemistry (3)

| Code | Topic |
|---|---|
| `EXLON` | Physical Chemistry |
| `JXBZM` | Inorganic Chemistry |
| `MKWST` | Organic Chemistry |

### Physics (22)

| Code | Topic | Code | Topic |
|---|---|---|---|
| `OWWVN` | Electricity & Magnetism | `UGZKV` | Kinematics |
| `WZHMF` | Geometrical and Wave Optics | `RDLZF` | Circular Motion |
| `AXQDF` | Modern Physics | `CJPEW` | Centre of mass and Collision |
| `EWGUZ` | Thermal Physics | `HOYYL` | Rotational motion |
| `ZSKHU` | Mechanics | `NJTFP` | Gravitation |
| `EFAYI` | Waves | `PQKIZ` | Elasticity |
| `HWMSI` | Solid & Fluid Mechanics | `UWPBZ` | Fluid Mechanics and Viscosity |
| `BFBOX` | Basics & Laboratory | `XHILD` | Magnetic Effect of Current |
| `TRHIE` | Vectors | `ZWOAX` | Semiconductor & Logic Gates |
| `CUYPN` | Newton laws of motion & Friction | `NQQMA` | Electrostatics |
| `JMUWW` | Capacitance | `YDGOX` | Current Electricity |

### Biology (44)

| Code | Topic | Code | Topic |
|---|---|---|---|
| `TFWCO` | Diversity of Living Organisms | `ITSCZ` | Human Reproduction |
| `ZZTSK` | Structural Organisation | `GANPJ` | Reproductive Health |
| `DHYWW` | Cell Structure & Function | `NIRMS` | Origin and Evolution |
| `ASIZO` | Plant Physiology | `SHPWD` | Human Health and Disease |
| `BIORF` | Human Physiology | `VKOKS` | Biotechnology Principles and Processes |
| `XQIXZ` | Reproduction | `NDNCI` | Biotechnology and Its Application |
| `NLMON` | Genetics & Evolution | `CIWQT` | Microbes in Human Welfare |
| `BTVIL` | Biology & Human Welfare | `EUXCW` | Organism, Population and Community |
| `MGUCR` | Biotechnology & Applications | `SHUQR` | Ecosystem |
| `NUGFL` | Environment & Ecology | `SBWGK` | Biodiversity and Conservation |
| `RPBED` | Cell - The Unit of Life | `WUQYH` | Anatomy of Flowering Plants |
| `XLTAX` | The Living World | `SCUHH` | Photosynthesis in Higher Plants |
| `WQHQH` | Biological Classification | `WQHRR` | Respiration in Plants |
| `JRGAQ` | Sexual Reproduction in Flowering plants | `SLRHD` | Plant Growth and Development |
| `NXDPD` | Principles of Inheritance and Variation (Genetics) | `MKNLW` | Structural Organisation in Animals |
| `SZHEW` | Plant Kingdom | `OJJMI` | Biomolecules |
| `GVJKO` | Morphology of Flowering Plants | `ULUFV` | Breathing and Exchange of Gases |
| `PKBYK` | Body Fluids and Circulation | `DASTO` | Excretory Products and their Elimination |
| `TUQWQ` | Locomotion and Movement | `MZTOP` | Skeletal System |
| `AWZYB` | Neural Control and Coordination | `OYVCO` | Chemical Coordination and Intergration *(sic)* |
| `OEYRB` | Animal Kingdom | `JDLAT` | Cell Cycle & Cell Division |
| `NGHAH` | Structural Organization in Animals | `AMSFI` | Animal Kingdom - 2 (Chordata) |

## 4. Concept level (sampled live)

Pattern: `/goal/neet-ug/YOTUH/practice/topics/<TOPIC>/concept/<CODE>`
(same 5-char code style). Verified samples:

- **`EXLON` Physical Chemistry — 19 concepts:** `BMHHP` General Topics &
  Mole Concept · `LQAJP` Atomic Structure · `KODPT` Chemical Equilibrium ·
  `FVLMC` Gases & Liquid States · `UELVT` Energetics & Thermodynamics ·
  `DCGFH` Ionic Equilibrium · `YLEZI` Redox Reaction · `OKGSX` Chemical
  Bonding · `MQZVW` Solid State · `IIWZG` Solutions · `MYISP` Electrochemistry ·
  `CHZUI` Chemical Kinetics · `UPDRS` Surface Chemistry · `WXKSG` Thermodynamics ·
  `DXWVW` Structure of Atom · `EQMYZ` Mole Concept & Concentration terms ·
  `KEHMN` Liquid Solution · `PIEWY` Redox Reaction, Nomenclature, General
  Organic Chemistry · `AEZBQ` Coordination Chemistry & Stereoisomerism.
  (`BMHHP` itself verified live as P8.)
- **`MKWST` Organic Chemistry — 25 concepts:** `RNKHY` Practical Organic
  Chemistry · `VHXPJ` Basic Principles · `ZTZYU` Acids and Bases · `DSJVE`
  Alkanes & Alkyl Halides · `DMBDM` Alkenes & Alkynes Halides · `UURPH`
  Stereochemistry & Isomerism · `JGMVQ` Radical Reactions · `WXXUF` Alcohols &
  Ether · `KPNHS` Aromatic Hydrocarbons · `HUERW` Aldehydes and Ketones ·
  `NHZVM` Amines · `JMYTF` Phenols · `CQZGD` Biomolecule, Amino Acid &
  Protein · `MGBCO` Carbene, Carbenoids & Nitrene · `VOGHB` Polymers ·
  `NEMRU` Everyday Chemistry · `AAPWC` Carbohydrates · `EMGZR` Amino Acids &
  Peptides · `RZOBJ` Classification and Nomenclature · `CWXYO` Isomerism ·
  `IPVCJ` General Organic Chemistry · `KELWX` Hydrocarbons · `FFJFV` Alcohol,
  Phenol and Ether · `OAPPZ` Aldehyde, Ketones, Carboxylic acids and
  Derivatives · `YBCJB` Quantitative & Qualitative Analysis of Organic Chemistry.
- **`UGZKV` Kinematics — 2 concepts:** `HZURS` River - Boat (man) Problem ·
  `DPAAD` Rain - Man Problem.
- **`RPBED` Cell - The Unit of Life — 4 concepts:** `TPJVO` Endomembrane
  System · `QKFDV` Cell Membrane · `NLPGW` Animal Cell · `HSSDN` Plant Cell.

The script enumerates every topic’s concepts from its anchors with
`--concepts=all` (default `--concepts=sample` probes only the first concept
per topic, to keep a run light).

## 5. robots.txt and the non-public API surface

Verbatim relevant rules from `https://unacademy.com/robots.txt` (P1):

```
Disallow: /health/        Disallow: /search/
Disallow: /learner/       Disallow: /embed/
Disallow: /educator       Disallow: /subscribe/thank-you
Disallow: /api/           Disallow: /content/wp-content/
                          Allow:    /content/wp-content/*.pdf$
Disallow: /_next/data/    Disallow: /unsupported-on-mobile
Disallow: /quiz/*/attempts/
Disallow: /quiz/*/solutions/
Disallow: /plus/course/
Disallow: /*?practice_problem=true/
Sitemap: https://unacademy.com/web-sitemap.xml
```

Candidate (derived, **not fetched** by default) data endpoints:

```
https://unacademy.com/_next/data/<buildId>/goal/neet-ug/YOTUH/practice/topics.json
https://unacademy.com/_next/data/<buildId>/goal/neet-ug/YOTUH/practice/topics/EXLON.json
https://unacademy.com/_next/data/<buildId>/goal/neet-ug/YOTUH/practice/topics/EXLON/concept/BMHHP.json
```

`<buildId>` is read from the `__NEXT_DATA__` JSON embedded in the public HTML
(the script does this automatically and prints it). Because
`/_next/data/` and `/api/` are disallowed, and because no public
REST/GraphQL documentation for Unacademy practice questions was found, this
probe does not guess `/api/…` paths. If an authorised re-run ever needs them,
capture the XHRs your own browser makes on a topic page (DevTools → Network)
and check them against this report — do not bulk-fetch quiz
attempts/solutions, which robots explicitly disallows.

Hosts observed in public markup: `static.uacdn.net` (Next.js assets/icons)
and `uaimage.uacdn.net/quiz/…` (teaser option images).

## 6. Verdict for EduPulse

**No anonymous importer is viable from this surface, and none should be built
from it:**

1. Anonymous access yields only a randomised 5-question teaser per
   topic/concept — no stable chapter set, and no answer key observed (§2).
2. The full bank (22.7K questions claimed on `/practice`) sits behind
   login/subscription; reaching it would require an account and would run
   into Unacademy’s terms plus the robots disallows above.
3. The would-be source questions are a commercial publisher’s copyrighted
   bank; EduPulse’s existing banks (NCERT/PYQ/PDF-derived) already cover
   these chapters with provenance.

What *is* reusable: the route/code map in §3–§4 (e.g. external “practice on
Unacademy” deep links per chapter) and the probe script itself, which can
re-verify titles/codes/teaser sizes at any time and — on an unrestricted
network, with `--probe-api` — record the real status of the Next-data
templates for a future, properly authorised integration review.

## 7. Re-running

```bash
node scripts/probe-unacademy-neetug-practice.mjs --self-test            # offline, 15 checks
node scripts/probe-unacademy-neetug-practice.mjs --topics=all --concepts=sample
node scripts/probe-unacademy-neetug-practice.mjs --topics=sample --concepts=all --probe-api
```

The live re-run overwrites `UNACADEMY-NEETUG-PRACTICE-PROBE.json/.md` in the
repo root (use `--out-dir=<dir>` to keep this curated copy). Expect
`fetch failed` / `unreachable` rows on any network that blocks
`unacademy.com` egress, as in this sandbox.
