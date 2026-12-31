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

## Score Booster endpoints — deeper research (2026-12-31 follow-up)

Web/GitHub research + fresh anonymous probes. Conclusions:

### NewUI (React) Score Booster: login-gated

- App drawer "Score Booster" opens a WebView to
  `/newui/scorebooster/coaching-aligned` (public app code
  `neetprepIOS/lib/components/drawer/darwer_widget.dart`); unauthenticated fetch
  redirects to `/login?next=%2Fnewui%2Fscorebooster%2Fcoaching-aligned`.
- `/newui/scorebooster/dashboard` (route announced in NEETprep's Telegram) behaves
  the same: login redirect with `next=/newui/scorebooster/dashboard`.
- GitHub code search for `coaching-aligned` found no other client — only the app
  drawer above; the web bundle's queries are not recoverable unauthenticated
  (SSR login redirect, no readable JS bundle through the fetch tool).

### Score Booster courses in GraphQL: no lecture tree

- `Course:5699` "Score Booster 2026" (`public:false`): `subjects{total}=0`,
  `tests{total}=139` — chapter tests `#1 - The Living World` (`Test:2530543`, 25Q/25min)
  onward; mostly paid, #8 free in the first 15.
- `Course:6194` "Score Booster 2027" (`public:false`, found via the legacy course
  page): `subjects{total}=0`, `tests{total}=79`, reusing the *same* chapter-test
  nodes (starts `Test:2530543`). Neither course exposes lectures via GraphQL.
- New Topic field candidates probed on Salt Analysis (positive control):
  `materials{total}`, `studyMaterial{total}`, `resources{total}` — all fail
  generically (nonexistent/inconclusive). `topic.videos` remains the only lecture
  connection found anywhere (Salt Analysis 13; all other Vital chapters 0).

### Legacy (Rails) surface: public catalogue, gated player

Legacy numeric IDs differ from GraphQL IDs: subjects Botany 53 · Chemistry 54 ·
Physics 55 · Zoology 56; chapters 622+ (Physics > Electric Charges and Fields = 691).

- `/neet-course/6194-Score-Booster-` — public legacy course page; feature text
  mentions "Precise Video Lectures"; footer links every chapter's questions page.
- `/video-classes` — lecture listing. Server-rendered default list contains only
  Chemistry > Some Basic Concepts Of Chemistry #1–#10 (`video-class` IDs
  25169–25178), Hinglish MP4s (screenshot thumbnails on CloudFront/S3 bucket
  `neetprep-gooded-s3bubble1/thumbnails/Hinglish Course Replacement/...`).
  `?subjectId=&chapterId=` and snake_case variants are ignored server-side
  (filtered fetches return the same default list) — filtering is JS-driven; the
  underlying filter endpoint was not identified.
- `/video-class/<id>-<slug>?subjectId=S&chapterId=C` — player page, gated:
  "This video is available for NEETprep Video Course students only" / free-limit
  message; sequential "Watch Next Video" links and `&currentTimeStamp=` chapter links.
- `/questions/55-Physics/691-Electric-Charges-Fields` — public chapter page listing
  the same 16 question sets via `?testId=<GraphQL Test numeric>-<slug>` (IDs match
  the GraphQL census exactly, e.g. Level 0.5 `testId=7685941`), with per-question
  pages at `/question/<legacyId>-<slug>/55-Physics/691-...`. Inline question images
  rendered as `<Base64-Image-Removed>` in one fetch, so figure extraction via this
  route is unproven — a possible follow-up for the adapted figure Qs.

### Positioning (web)

The course-comparison page lists Score Booster at ₹9,997 (from ₹12,999) as
weak-area DPPs / diagnostics: https://www.neetprep.com/newui/courseComparison

### Vital > Study > Video Lectures (legacy catalogue)

Screenshot-verified in-app path (2026-12-31): **Video Lectures** page with
"Subject & Chapter" and "Video Language" dropdown filters; default list is
Chemistry > Some Basic Concepts Of Chemistry #1... (same as the SSR default).

- Filter mechanics re-probed: `?subject=55&chapter=691`,
  `?subjectId=&chapterId=`, snake_case, subject-only, and `?page=2` all return the
  identical default list server-side; `/video-classes.json` fails. Filtering is
  client-side JS — the underlying AJAX endpoint is not identifiable through the
  text fetch tool (scripts stripped), and GitHub code search found no scrapers
  using it. A guessed S3 thumbnail path for Physics/Electric Charges also failed
  (inconclusive).
- **Chapter Journey** is public and useful: `/section/chapter/<legacyChapterId>`
  (Electric Charges & Fields = 691) renders the chapter's section list (15 sections
  + Mindmap, sectionIds 139–153/779) with NCERT / PYQ Marked / Audio /
  Youtube Videos / AI Notes tabs. `?group=youtube` rendered no video list in a
  text fetch (JS/iframe-loaded).
- EduPulse's `score-booster.html` now carries `LEGACY_MAP` (legacy subject/chapter
  IDs from the public footer links; **82/85 chapters** — unmapped: Chemistry
  Reaction Mechanism, Differentiations & Conversions, Salt Analysis, which have no
  legacy chapter) and renders **Video Lectures** (filtered catalogue link) +
  **Chapter Journey** links in every mapped chapter panel.

### JS filter endpoint — resolved: path-based, no AJAX (2026-12-31 follow-up)

The client-side filter behind `/video-classes` was identified via Wayback CDX
captures of the per-chapter URLs (e.g. `/video-classes/126-Physics/675-Units-Measurement`,
2019-09-16 crawl). **There is no AJAX/JSON endpoint**: the Subject & Chapter
dropdowns navigate the page to a server-rendered per-chapter path:

```
/video-classes/<videoSubjectId>-<Subject>/<chapterId>-<Chapter-Slug>
```

- Video-subject path segments (distinct from questions' 53/54/55/56):
  **Botany 132, Chemistry 129, Physics 126, Zoology 135** (newer course-scoped
  variants also exist, e.g. `1844-Botany?courseId=1277`, `54-Chemistry?courseId=8`;
  the plain segment works without `courseId`).
- Chapter segment = legacy chapter ID + footer slug for the 82 footer-mapped
  chapters. The 3 chapters with no legacy questions chapter use GraphQL Topic
  IDs: Chemistry Reaction Mechanism **7464**, Differentiations & Conversions
  **7465**, Salt Analysis **11641** — completing the map to **85/85**.
- Verified live (2026-12-31, anonymous): Physics 691 (10 Hinglish lectures,
  `video-class/25044`–`25053`: Methods of Charging → Solved Problems on
  Principle of Superposition Set 1), Botany 622, Zoology 706, Chemistry
  7464/7465/11641. Salt's list is exactly the 13 `Video:31967–31979` from
  GraphQL `topic.videos` (YouTube thumbs `img.youtube.com/vi/<id>/default.jpg`),
  cross-confirming both surfaces. `?page=` and `?videoLanguage=` are ignored on
  the chapter path — the full Hinglish list is server-rendered.
- This explains every earlier dead end: all `?subjectId=&chapterId=` variants,
  `.json`, `/api/video_classes`, GraphQL `videoClasses`, and greps of the SPA
  bundles (webpack `Video.5` chunk = player page; Sprockets `application-*.js`
  custom code = login helpers only) correctly found nothing — the "filter" is a
  client-side navigation, and the inline script (stripped by text fetchers)
  merely builds this path.
- `score-booster.html` `LEGACY_MAP` chips now link the canonical chapter path
  (previously ignored query params); the Chapter Journey chip is suppressed for
  the 3 Topic-ID chapters (no `/section/chapter/<topicId>`).


### Free topics — 10 chapters play anonymously (deep probe, 2026-12-31)

GraphQL `Topic.free` was swept for all 85 topics (subjects 4980–4983). Exactly
**10 topics are `free:true`**; their legacy lecture pages render the player with
*no gate text* anonymously, while `free:false` chapters show "available for
Video Course students only / You've reached the end of your free Videos limit":

| Subject | Free chapters (legacy id · Topic id) |
|---|---|
| Physics | Systems of Particles & Rotational Motion (681 · 7967), Wave Optics (700 · 7978), Mechanical Properties of Fluids (685 · 7980) |
| Chemistry | Organic Chemistry – Some Basic Principles and Techniques (656 · 7933), Coordination Compounds (667 · 7943), Equilibrium (651 · 7944) |
| Botany | Biological Classification (623 · 7910), Principles of Inheritance & Variation (636 · 7911) |
| Zoology | Human Reproduction (716 · 7988), Chemical Coordination & Integration (714 · 7994) |

Verified lecture #1 pages **ungated**: Wave Optics `30298`, Biological
Classification `25400`, Equilibrium `26621`, Human Reproduction `25037`.
Gated controls: Electric Charges `25044`, Living World `23948`. This matches the
NewUI player logic in the archived `Video.5` chunk (non-enrolled users are
redirected unless `topic.free`).

Limits of the probe: the NewUI `topicVideo` GraphQL connection (player playlist;
Video fields `url`/`externalVideoId`/`UserVideoStat`) **errors anonymously** in
every attempted shape (`{total}`, `first:N` + `edges{node{id name}}`, plural
`topicVideos`) on both free and gated topics — inconclusive whether the
field/args differ or the resolver requires a session. Legacy stream URLs sit in
inline `<script>` (stripped by the text fetcher); proxies cannot fetch live
pages (allorigins → AWS WAF HTTP 202; Microlink blocked). So free chapters are
playable in a browser via their NEETprep pages, but no embeddable stream URL
was obtained; EduPulse chips for these 10 chapters are badged `· FREE`.

### Bottom line

No additional unauthenticated lecture *player* endpoint was found. Lecture access
paths are: (a) GraphQL `topic.videos` (Salt Analysis only, 13), (b) login-gated
NewUI scorebooster pages, (c) gated legacy `video-class` pages (Video Course
students), and (d) the public path-based `/video-classes/<seg>/<chapter>` catalogue
enumeration above (lists are public; playing is gated except the 10 free topics above).

## Question totals per batch (2026-12-31 probe)

> ⚠️ **Superseded (2026-12-31 correction):** the table below sums each course's attached `tests` list (full mocks), **not** the Question Bank. For Practice > Question Bank > Subject > Chapter numbers see “Corrected: Question Bank totals” below.


Definition: sum of `questions{total}` over every node in the course's `tests`
connection (anonymous GraphQL). Same test nodes are shared/reused across
batches, so per-batch totals overlap and are **not additive**; placeholder
tests with `questions{total:0}` exist in several batches.

| Course | Name | Public | Tests | Questions (Σ tests) |
|---|---|---|---|---|
| 8 | NEET Course – Complete Syllabus | false | 101 | **16,119** |
| 5699 | Score Booster 2026 | false | 139 | **10,374** |
| 5931 | Target Batch Vital in CBT mode – NEET'27 | true | 77 | **9,080** |
| 1508 | 2 Level (NEET & AIIMS) All India Test Series 2022 | false | 37 | **7,196** |
| 2597 | Masterclass in Biology – Class 11th & 12th Books | false | 105 | **7,000** |
| 141 | NEET Course – Complete Syllabus (English) | false | 33 | **6,199** |
| 8405 | Target Batch Ascend in CBT mode – NEET'27 | false | 30 | **2,280** |
| 7415 | Target Batch in CBT mode for NEET'28 | true | 29 | **2,180** |
| 7679 | Ignite Batch in CBT mode for NEET'28 | true | 29 | **2,180** |
| 6194 | Score Booster 2027 | false | 79 | **1,974** |
| 6228 | Combo Masterclass in Biology – NCERT Companion 2027 | true | 0 | **0** |

Notes: Score Booster 2026 = its 79 chapter tests (1,974 Q; identical node set
in the 2027 course) + 45×180 full papers + 15×20. Vital's 77 = 41×180 + 13×120
+ 7×20 + 16×0. Course 6228 has 0 entries in `tests` but 2 subjects — its
questions live in the global topic bank (subjects→topics→questionSets/tests;
census: 1,151 QS / 557 topic-tests across 85 chapters), which is separate from
this per-batch test-list accounting.

## Corrected: Question Bank totals — Practice > Question Bank > Subject > Chapter (2026-12-31)

Supersedes the per-batch table above. That table summed each course's attached `tests` list (full-length mocks), **not** the Question Bank — wrong for Vital and the other batches.

**Method.** Anonymous GraphQL, per Topic node: Σ `questionSets{edges{node{questions{total}}}}` (the practice sets listed under QB → Subject → Chapter) and, separately, Σ `tests{...}` (timed chapter tests under the same chapter). Edge counts verified against declared `total`s; set/test counts reproduce the 85-chapter census exactly (1,151 sets / 557 tests). Data: `data/neetprep-qb-bank-totals.json`.

**The bank is shared.** Vital `Course:5931` (Subjects 5867–5870), Target NEET'28 `Course:7415` (same Subjects 5867–5870), Ignite `Course:7679` (5933–5936) and Ascend `Course:8405` (4976–4979) all resolve — verified topic-by-topic for all 16 subject nodes — to the **identical 85 Topic nodes** (Physics 7953–7982, Chemistry 7921–7952 + 11641, Botany 7899–7919, Zoology 7983–7997). So every 2027/28 CBT batch shows the **same** Question Bank totals:

| Subject | Question-set questions | Chapter-test questions |
|---|---|---|
| Physics (29) | 19,255 | 4,314 |
| Chemistry (24) | 14,546 | 3,089 |
| Botany (17) | 11,204 | 3,294 |
| Zoology (15) | 10,281 | 2,609 |
| **Total (85 chapters)** | **55,286** | **13,306** |

**Caveats**

- Sets overlap: the same question can sit in several sets (e.g. PYQ sets ⊂ Recommended MCQs), so 55,286 counts questions *across sets*, not unique questions. The legacy QB chapter page advertises unique counts (Electric Charges and Fields: "Practice 347 questions" unique vs 634 across its 16 sets).
- `tests` (13,306) are separate timed tests listed under each chapter, not part of the practice question sets.
- Older/alternate trees are **not** summed yet: English `Course:141` (Subjects 476–479; Physics topics 7799–7828 — a parallel English bank), `Course:8` NEET Course (Subjects 53–56, legacy topics 622–719), Bio Masterclass `Course:2597` (Subjects 2963/2964, topics 10189+), Combo `Course:6228` (Subjects 5077/5078, topics 11982+). Score Booster `Course:5699`/`6194` and Test Series `Course:1508` have no subject tree — no Question Bank, tests only.

### Chapter-wise QB questions (question-set questions / chapter-test questions)

**Physics (29)** — total 19,255 / 4,314

| Chapter | Question-set questions | Chapter-test questions |
|---|---|---|
| Work,Energy and Power | 789 | 234 |
| Motion in A Plane | 603 | 301 |
| Thermal Properties of Matter | 598 | 84 |
| Moving Charges and Magnetism | 880 | 150 |
| Atoms | 524 | 50 |
| Laws of Motion | 797 | 282 |
| Thermodynamics | 690 | 168 |
| Magnetism and Matter | 461 | 203 |
| Nuclei | 572 | 68 |
| Kinetic Theory of Gases | 535 | 75 |
| Electromagnetic Induction | 581 | 219 |
| Semiconductor Electronics | 813 | 90 |
| Oscillations | 724 | 114 |
| Alternating Current | 666 | 150 |
| Systems of Particles and Rotational Motion | 929 | 228 |
| Gravitation | 667 | 102 |
| Waves | 664 | 74 |
| Electromagnetic Waves | 562 | 121 |
| Units and Measurement | 685 | 152 |
| Electric Charges and Fields | 634 | 160 |
| Ray Optics and Optical Instruments | 878 | 111 |
| Mathematical Tools | 293 | 243 |
| Mechanical Properties of Solids | 420 | 105 |
| Electrostatic Potential and Capacitance | 794 | 206 |
| Wave Optics | 558 | 76 |
| Current Electricity | 985 | 226 |
| Mechanical Properties of Fluids | 669 | 133 |
| Dual Nature of Radiation and Matter | 681 | 68 |
| Motion in A Straight Line | 603 | 121 |

**Chemistry (24)** — total 14,546 / 3,089

| Chapter | Question-set questions | Chapter-test questions |
|---|---|---|
| Reaction Mechanism - Organic Chemistry | 20 | 57 |
| Chemical Bonding and Molecular Structure | 910 | 205 |
| Structure of Atom | 753 | 255 |
| Chemical Kinetics | 740 | 88 |
| Aldehydes, Ketones and Carboxylic Acids | 748 | 100 |
| Classification of Elements and Periodicity in Properties | 628 | 240 |
| The p-Block Elements (XI) | 405 | 54 |
| Amines | 534 | 83 |
| Biomolecules | 466 | 30 |
| Organic Chemistry - Some Basic Principles And Techniques | 912 | 516 |
| Hydrocarbons | 730 | 149 |
| The p-Block Elements (XII) | 673 | 55 |
| Thermodynamics | 742 | 138 |
| The d and f Block Elements | 687 | 57 |
| Coordination Compounds | 725 | 105 |
| Equilibrium | 956 | 81 |
| Redox Reactions | 440 | 106 |
| Solutions | 697 | 159 |
| Some Basic Concepts Of Chemistry | 651 | 219 |
| Electrochemistry | 674 | 127 |
| Alcohols,Phenols and Ethers | 630 | 91 |
| Haloalkanes and Haloarenes | 604 | 141 |
| Differentiations & Conversions - Organic Chemistry | 0 | 33 |
| Salt Analysis | 221 | 0 |

**Botany (17)** — total 11,204 / 3,294

| Chapter | Question-set questions | Chapter-test questions |
|---|---|---|
| Photosynthesis in Higher Plants | 622 | 114 |
| Organisms and Populations | 644 | 213 |
| Ecosystem | 540 | 152 |
| Biodiversity and Conservation | 566 | 153 |
| Plant Growth and Development | 470 | 119 |
| Cell Cycle and Cell Division | 465 | 168 |
| Cell - The unit of Life | 746 | 302 |
| Respiration in Plants | 495 | 131 |
| Molecular Basis of Inheritance | 1120 | 254 |
| Biological Classification | 750 | 190 |
| Principles of Inheritance & Variation | 937 | 170 |
| Morphology of Flowering Plants | 928 | 226 |
| Plant Kingdom | 697 | 319 |
| Anatomy of Flowering Plants | 626 | 238 |
| Sexual Reproduction in Flowering Plants | 790 | 264 |
| The Living World | 295 | 185 |
| Microbes in Human Welfare | 513 | 96 |

**Zoology (15)** — total 10,281 / 2,609

| Chapter | Question-set questions | Chapter-test questions |
|---|---|---|
| Biomolecules | 793 | 93 |
| Biotechnology and its Application | 557 | 167 |
| Animal Kingdom | 781 | 247 |
| Structural Organisation in Animals | 881 | 206 |
| Biotechnology Principles and Processes | 714 | 206 |
| Human Reproduction | 857 | 261 |
| Excretory Products and their Elimination | 524 | 92 |
| Neural Control and Coordination | 494 | 202 |
| Body Fluids and Circulation | 684 | 195 |
| Breathing and Exchange of Gases | 516 | 172 |
| Human Health and Disease | 855 | 201 |
| Reproductive Health | 507 | 185 |
| Chemical Coordination and Integration | 666 | 78 |
| Locomotion and Movement | 640 | 146 |
| Evolution | 812 | 158 |

## Not probed

- Purchase/enrol flow (needs OTP login; payment via known
  `POST /api/v1/generate_txn_token` + `/reflex_payment_response.json`).
- Bulk question export — deliberately not performed; only the single-question
  samples above were fetched to verify access.
- Bare `/newui/product/8405` (only the slug form was probed).
