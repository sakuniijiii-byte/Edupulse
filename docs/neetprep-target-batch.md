# NEETprep Target Batch — endpoint probe

**Date probed:** 2026-12-31 · **Method:** live unauthenticated GET probes
(page-fetch tool; sandbox direct egress to neetprep.com is blocked) + the public
FlutterFlow app's query shapes. Read-only — no login, no enrolment, no question
bodies fetched. See `docs/neetprep-endpoints.md` for the general API surface.

## TL;DR

- The URL product ID **is** the GraphQL course ID: `/newui/product/5931` ↔ `Course:5931`.
- IDs must be Relay global IDs (`base64("Course:5931")` = `Q291cnNlOjU5MzE=`).
  A raw `"5931"` is base64-decoded into garbage and fails Postgres int parsing —
  the error message leaks, same class as `question(id:)` from the earlier probe.
- **Anonymous GET access is deep:** name, fees, discount %, all offers, subjects,
  topic counts, test lists, and question-set structure all return without any
  Authorization header.

## Products found

| | Target Batch Vital (5931) | Target Batch Ascend (8405) |
|---|---|---|
| URL | `/newui/product/5931` | `/newui/product/8405-target-batch-ascend-in-cbt-mode-neet27` |
| Global ID | `Q291cnNlOjU5MzE=` (`Course:5931`) | `Q291cnNlOjg0MDU=` (`Course:8405`) |
| Eligibility (page) | Class XII – XII Passout | Class XII Passout |
| Enrolled / rating (page) | 3,309 · 4.9 (1,621) | 25,580 · 4.8 (2,430) |
| Base price | ₹5,998 → **₹2,700** (54% off, incl. GST) | ₹5,998 → **₹2,700** (54% off, incl. GST) |
| `public` / `bestSeller` | `true` / `false` | **`false`** / `true` ⚠️ |
| `expiryAt` | Tue May 04 2027 18:30 UTC | Sun May 09 2027 18:30 UTC |
| Tests | e.g. “NEET Level Test – 08-Jun”, “STOP & CHECK #1/2” (page) | 30 tests total (GraphQL `tests{total}`) |

⚠️ Ascend has `public: false` in GraphQL yet its product page serves fine and is
linked from the homepage — `public` apparently isn't visibility in the catalogue
(maybe direct-link/app-listing gating).

### Offers (GraphQL `allOffers`, anonymous)

| Course | Offer (global ID) | Fee → discounted | % off |
|---|---|---|---|
| 5931 | TARGET BATCH LEAP (`CourseOffer:14606408`) | ₹14,998 → ₹6,498 | 56 |
| 5931 | Target Batch + PYQs Book (`CourseOffer:22903797`) | ₹5,999 → ₹4,200 | 29 |
| 8405 | TARGET BATCH LEAP (`CourseOffer:14711052`) | ₹14,998 → ₹7,498 | 50 |
| 8405 | Ascend Target Batch + Ascend Classroom Test Series (`CourseOffer:14743232`) | ₹24,999 → ₹12,499 | 50 |

All offers share `expiryAt` 2027-05-04 18:30 UTC; `durationInDays` is null.
Page note: “Custom course offers are available when you log in” — logged-in
pricing may differ from the anonymous defaults above.

## Structure (course 5931, anonymous)

Subjects (global IDs): `Subject:4980` Zoology · `4981` Physics · `4982` Chemistry ·
`4983` Botany. Topic totals: Zoology 15, Physics 29, Chemistry 24, Botany 17 (85).

Tests are full-length: `Test:5376961` “NEET Level Test – 08-Jun (Only ONLINE)”,
180 Q / 180 min, `free: false`.

Question sets are `Test` nodes too: Zoology → Biomolecules →
`Test:1155398` “Recommended MCQs – 230 Questions”. So the QB is modelled as
subject → topic → questionSets (tests). Actual question bodies were **not**
fetched in this probe.

## Working probe snippets (all GET, no auth)

```
https://www.neetprep.com/graphql?query={course(id:"Q291cnNlOjU5MzE="){id name fee discountedFee discountPercentage public bestSeller expiryAt}}
https://www.neetprep.com/graphql?query={course(id:"Q291cnNlOjU5MzE="){allOffers(first:3){edges{node{id title fee discountedFee discountPercentage expiryAt}}}}}
https://www.neetprep.com/graphql?query={course(id:"Q291cnNlOjU5MzE="){subjects{edges{node{id name topics{total}}}}}}
https://www.neetprep.com/graphql?query={course(id:"Q291cnNlOjU5MzE="){tests(first:2){edges{node{id name numQuestions durationInMin free}}}}}
```

Field names (`fee`, `allOffers`, addons/complimentaryAddons, `neet25Offers`…)
come from the app's `GetCourseDetail` query; the minimal set above is verified
live. Swap `Q291cnNlOjU5MzE=` → `Q291cnNlOjg0MDU=` for Ascend.

## Questions access (follow-up probe, same day)

Both entry points returned **full question text including the correct answer**,
with no Authorization header (single-question samples only):

1. **Via question set:** `{test(id:"VGVzdDoxMTU1Mzk4"){questions(first:1){edges{node{id question options correctOptionIndex}}}}`
   → `Question:3551` (amino-acids stem, Zoology/Biomolecules set),
   `correctOptionIndex: 0`.
2. **Direct lookup:** `{question(id:"UXVlc3Rpb246MQ=="){id question options correctOptionIndex level}}`
   → `Question:1` (assertion–reason stem), `correctOptionIndex: 2`, `level: null`.

Field quirks:

- `options` contains only labels — `["(1)","(2)","(3)","(4)"]`; option text is
  embedded in the `question` string as numbered lines.
- `correctOptionIndex` is exposed pre-login alongside the stem.
- `explanation` is **path-dependent**: via direct `question(id:)` it returned
  `""` / `explanationWithoutAudio: null`, but via `test → questions` the same
  question (3551) returned populated fields — `explanationWithoutAudio:
  "PAGE 143, XI NCERT"`, `explanation` = (audio-element markup ×2) + that text.
  Depth varies per question: offset-1 sample `Question:8813` (B-DNA turn)
  returned a full written explanation (~4 sentences + `PAGE 152, XI NCERT`)
  via the same path; offset-5 likewise substantive.
  `ncertSentences{sentenceUrl, fullSentenceUrl}` return sentence text
  (misnamed fields — values are sentences, not URLs).
- **No video/YouTube field found.** The app's question queries only ever
  request `explanation` / `explanationWithoutAudio`; candidate fields
  (`videoUrl`, `youtubeLink`, `explanationVideoUrl`, `solutionVideo`, `video`,
  `audioUrl`, `solution`) all failed with validation-style errors.
  `sentenceHtml` returned plain sentence text (no links). The media that does
  exist is embedded `<audio>` (voice explanation) inside the `explanation`
  HTML — fallback text visible in renders, `src` attributes stripped by our
  fetch tool, and raw-HTML retrieval proved unreliable this round.
  **Correction (screenshot-verified, Q440181):** the NEETprep web/app
  explanation sheet renders a **YouTube embed inline after the explanation
  text** — an iframe/embed element inside the `explanation` HTML, sitting
  exactly where our text renderer shows blank lines. The watch URL is in that
  embed's `src`; extracting it needs the raw HTML (curl from an unblocked
  network), not a text-rendering fetch. Q440181 is #66 in Level 0.5; its
  explanation text matches the API string verbatim. `question.videos` is a
  valid field but returned empty edges for Q440181 (direct lookup), so the
  embed-inside-HTML explanation stands; proxies/search also failed to surface
  the raw URL from this sandbox (video appears unlisted).
- `tags` (both paths, on 3551 & 8813): `[{tag:"NCERT", seqId:0, public:true}]`.
- `topics` is per-question inconsistent: empty edges for 3551 (both paths),
  but populated for 8813 via direct lookup —
  `topics{node{name:"Biomolecules", subjects{node{name:"Zoology"}}}}`.
  `questionDetails{year, exam}` is a valid field (PYQ provenance) but returned
  empty edges on both samples. `ncert: true` on both.
- No back-reference from question → test/questionSet/course was found
  (candidate fields `questionSets`, `test.course`, root `courses` all failed);
  bank provenance is the traversal path you enumerate through, plus
  topic/subject/tags where populated.
- Question IDs are sequential integers inside the base64 global ID, so direct
  enumeration is trivially possible. Not performed beyond samples above.

Verified end-to-end example (2026-12-31): `Course:5931` → Physics
(`Subject:4981`; root `subject(id:)` works) → **Electric Charges and Fields**
(`Topic:7973`; root `topic(id:)` works, and
`topics(where:{name:{like:"%Electric%"}})` filtering works) → 16 question
sets, incl. **Recommended MCQs – (NEW NCERT PATTERN)** (`Test:2670446`,
89 Q) → `questions(first:1)` resolves (first: `Question:30335`). Other sets
on that topic: Mini Q Bank (45), Absorb Before You Solve (30), Level 0.5 (85),
Recommended PYQs (50), NCERT Exercise (28), NCERT Solved Examples (18),
HC Verma (20), AR & Other Type (19), Exemplar (13), NEET 2025 Level (25),
JEE-Mains (160), Past-Year splits 2019+ (21) / 2016–18 (5) / 2006–15 (14) /
1998–2005 (12). Level 0.5 first question: `Question:41999` — tags
`PMT 1985` + `NCERT`, `topics` populated (Electric Charges and Fields →
Physics), `correctOptionIndex: 2`, `explanationWithoutAudio` just `"(3)"`. The first 13 usable questions
(source Q2/Q5 excluded — figure-only options) were imported into EduPulse's
own Practice section as `data/physics-electric-charges-and-fields-neetprep-level05.json`
(source: NEETprep · Level 0.5 partial; index regenerated, chapter count
1358 → 1371). **Completed 2026-12-31:** source Q16–Q85 fetched (offsets 15–84); 61 more text-complete questions imported → bank 74/85 (index chapter count 1371 → 1432). The final 11 figure-dependent questions (source Q2, Q5, Q18, Q31, Q35, Q54, Q68, Q69, Q76, Q83, Q84) were then **adapted to text form** (85/85; chapter count → 1443): essential figures are `<img>` in the source HTML stripped by fetch tooling, candidate image fields (`image`/`images`/`imageUrl`/`questionImage`) and `test.videos`/`topic.children` all fail, and app queries expose no image field — so stems/options were rewritten using only the source's own explanation/answer data (enclosed charges, signs/arrangement, E∝1/r graph shape), each flagged “figure adapted”/“options adapted” in its note with no invented diagram values. Imported questions with merely illustrative figures are marked “figure in source” in their `note`.

## Lecture videos / YouTube links (Score Booster follow-up)

- Score Booster 2026 = `Course:5699` (₹21,997 → ₹9,997, `public:false`);
  its product-page FAQ confirms video lectures. But the course node now has
  `subjects: []` (expired/stripped), so there's no lecture tree via the course.
- Lectures live on **global Topic nodes**: `topic.videos` is a valid
  connection (`course.videos`, `course.lectures`, `topic.lectures`,
  `subject.videos`, root `lectures` are not).
- Video node fields: `id` (`Video:<seq>`), `name`, **`url`** (a `youtu.be`
  short link), `youtubeUrl` (exists, returned `null`).
- Census across all 85 Vital topics (`videos{total}`): **0 everywhere except
  Chemistry → Salt Analysis** (`Topic:11641`), which has **13**:

  1. #1 Tests given by Alcohol & Carbonyl Groups — https://youtu.be/3QnJmjh5sKw
  2. #2 Preparation properties and uses of p Nitroacetanilide and Acetanilide — https://youtu.be/6uL4CQbzg7g
  3. #3 Preparation, Properties & Uses of Mohr Salt & Potash Alum — https://youtu.be/9mRnPVMBOVY
  4. #4 Detection of Nitrogen, Sulphur, Halogen, and Borax Bead Experiment — https://youtu.be/Cx7x2ZJKY1M
  5. #5 Detection of Anions: Carbonate, Sulphide and Sulphite ions — https://youtu.be/4nH2eOkAX7A
  6. #6 Detection of Anions: Nitrite, Acetate, Chloride and Bromide Ions — https://youtu.be/68kucet1B5Y
  7. #7 Detection of anions: Iodide, Nitrate, Sulphate, Phosphate, and Borate ions — https://youtu.be/3WAoh9mng6M
  8. #8 Detection of Cations: Ammonium, lead, mercury, and silver ions — https://youtu.be/b9z8_tR-E9o
  9. #9 Detection of Cations: Mercury(+2), Copper(+2), Bismuth(+3) and Lead(+2) — https://youtu.be/Ea6tAqY104g
  10. #10 Detection of Cations: Aluminium(+3), Iron(+3), Chromium(+3) and Manganese(+2) ions — https://youtu.be/JA14oBYc9Cc
  11. #11 Detection of Cations: Cobalt, Barium, Strontium, Magnesium, Ammonium — https://youtu.be/oGN63XA2tKo
  12. #12 Titration of KMnO4 with Oxalic acid and Mohr salt — https://youtu.be/LtzZu59ga9Q
  13. #13 Calorimetry – Hydration of CuSO4, Neutralization of acid and base — https://youtu.be/gJ-0TD8_vpA

  Query shape: `{topic(id:"VG9waWM6MTE2NDE="){videos{edges{node{id name url}}}}}`
  Topics outside Vital's tree were not censused. These 13 lectures are embedded
  in EduPulse's standalone **Score Booster** page (`score-booster.html`, sidebar
  linked) in the original #1–#13 sequence with an inline player + playlist.
  The page now lists **all 85 chapters** (Physics 29 · Chemistry 24 · Botany 17 ·
  Zoology 15; re-censused per subject via root `subject(id:)` 2026-12-31) in
  course sequence as subject tabs + chapter accordions with search; Salt
  Analysis remains the only chapter with structured videos (13), all other
  chapters show an empty state with a YouTube-search fallback.

## All-chapters probe (2026-12-31)

All 85 Vital chapters re-probed per subject (topic ID, `videos`, `questionSets`,
`tests` totals + first question set): only Salt Analysis has videos (13,
re-verified unchanged); every chapter has 1-17 question sets. Full tables +
machine-readable census: `docs/neetprep-all-chapters-probe.md`,
`data/neetprep-chapter-census.json`.

## Not probed

- Purchase/enrol flow (needs OTP login; payment via known
  `POST /api/v1/generate_txn_token` + `/reflex_payment_response.json`).
- Bulk question export — deliberately not performed; only the single-question
  samples above were fetched to verify access.
- Bare `/newui/product/8405` (only the slug form was probed).
