# NEETprep — all-chapters probe (85 chapters)

**Date probed:** 2026-12-31 · **Method:** live unauthenticated GET GraphQL probes
(page-fetch tool; sandbox direct egress to neetprep.com is blocked). Read-only —
no question bodies fetched. Scope: the Target Batch Vital (`Course:5931`) chapter
tree — root `subject(id:)` for the 4 subjects, `topics` paginated `first:15`.
Machine-readable census: `data/neetprep-chapter-census.json`.
See also `docs/neetprep-endpoints.md` (API surface) and
`docs/neetprep-target-batch.md` (products, questions, lecture videos).

## TL;DR

- **85/85 chapters probed** — Physics 29 · Chemistry 24 · Botany 17 · Zoology 15.
- **Videos:** `topic.videos` is non-zero for exactly **one** chapter — Chemistry →
  **Salt Analysis** (`Topic:11641`, **13** videos, re-fetched in full today and
  unchanged: `Video:31967`–`31979`, `url` = youtu.be link, `youtubeUrl` = null).
  The other 84 chapters return `videos{total} = 0`.
- **Every chapter** exposes `questionSets` (1–17 per chapter; 1,151 total) and a
  separate `tests` count (0–27; 557 total). Totals + first question set per chapter
  are tabulated below.
- Chapter order below = source `topics` edges order; verified identical to the
  `SUBJECTS` arrays in `score-booster.html`.

## Query shapes (all GET, no auth)

```
{subject(id:"U3ViamVjdDo0OTgx"){id name topics(first:15,offset:0){total edges{node{id name videos{total} questionSets{total}}}}}}   # sweep 1: videos + QS totals
{subject(id:"U3ViamVjdDo0OTgx"){id name topics(first:15,offset:0){total edges{node{id name tests{total} questionSets(first:1){edges{node{id name numQuestions}}}}}}}}   # sweep 2: tests total + first QS
{topic(id:"VG9waWM6MTE2NDE="){id name videos(first:13){total edges{node{id name url youtubeUrl}}}}}   # Salt Analysis deep-dive
```

Subject global IDs: Zoology `Subject:4980` · Physics `Subject:4981` ·
Chemistry `Subject:4982` · Botany `Subject:4983`. Topic/Test numeric IDs below are
the base64-decoded Relay IDs (`base64("Topic:<n>")`, `base64("Test:<n>")`).

## Findings & anomalies

- **`questionSets` ≠ `tests`** — distinct connections on the same Topic node
  (Electric Charges and Fields: 16 question sets vs 8 tests). Only totals were
  probed per chapter; `topic.tests` edges were not enumerated.
- **First-set naming pattern:** Physics first sets are “Mini Q Bank – <Chapter>”
  for 26/29 chapters (exceptions: Work, Energy and Power; Laws of Motion;
  Mathematical Tools → “Recommended MCQs” 117–122 Q). Botany (17/17) and Zoology
  (15/15) first sets are all “Recommended MCQs”. Chemistry is mixed (mostly
  Recommended MCQs; p-Block XI/XII → Mini Q Bank).
- **Name count ≠ `numQuestions` in 3 cases** (trust the field): Structure of Atom
  (name 140, field 138), Classification of Elements and Periodicity in Properties
  (122 vs 119), Some Basic Concepts Of Chemistry (118 vs 117).
- **Differentiations & Conversions – Organic Chemistry** (Chemistry) is the
  thinnest chapter: 1 question set whose `numQuestions` is **0** (a JEE-Mains
  shell) — no usable bank via its first set; `tests` total 2.
- **Reaction Mechanism – Organic Chemistry**: only 4 question sets; first set is
  “Recommended PYQs (STRICTLY NCERT Based)” (9 Q; name carries a trailing space
  in the source).
- **Salt Analysis** is the only chapter with `tests{total} = 0`; its 3 question
  sets are listed in full below.
- **Organic Chemistry – Some Basic Principles And Techniques** has the highest
  `tests` total (27); **Mathematical Tools** (Physics) has the fewest Physics
  question sets (13) but the most tests (18).
- Topic numeric IDs ascend in source order within each subject (small gaps);
  Salt Analysis (`Topic:11641`) sits far above the Chemistry block — it was
  created later than the rest.

## Physics — 29 chapters (Subject:4981)

| # | Chapter | Topic # | Videos | Q.Sets | Tests | First question set |
|---|---|---|---|---|---|---|
| 1 | Work,Energy and Power | 7953 | 0 | 16 | 12 | Recommended MCQs - 122 Questions (Test 1165512 · 122 Q) |
| 2 | Motion in A Plane | 7954 | 0 | 16 | 16 | Mini Q Bank - Motion in a Plane (Test 2327306 · 45 Q) |
| 3 | Thermal Properties of Matter | 7955 | 0 | 16 | 5 | Mini Q Bank - Thermal Properties of Matter (Test 2327426 · 45 Q) |
| 4 | Moving Charges and Magnetism | 7956 | 0 | 17 | 8 | Mini Q Bank - Moving Charges and Magnetism (Test 2327702 · 43 Q) |
| 5 | Atoms | 7957 | 0 | 16 | 3 | Mini Q Bank - Atoms (Test 2327894 · 34 Q) |
| 6 | Laws of Motion | 7958 | 0 | 16 | 13 | Recommended MCQs - 120 Questions (Test 1164380 · 120 Q) |
| 7 | Thermodynamics | 7959 | 0 | 16 | 8 | Mini Q Bank - Thermodynamics (Test 2327446 · 44 Q) |
| 8 | Magnetism and Matter | 7960 | 0 | 17 | 11 | Mini Q Bank - Magnetism And Matter (Test 2327727 · 27 Q) |
| 9 | Nuclei | 7961 | 0 | 16 | 4 | Mini Q Bank - Nuclei (Test 2327911 · 29 Q) |
| 10 | Kinetic Theory of Gases | 7962 | 0 | 17 | 4 | Mini Q Bank - Kinetic Theory of Gases (Test 2327465 · 39 Q) |
| 11 | Electromagnetic Induction | 7963 | 0 | 16 | 12 | Mini Q Bank - Electromagnetic Induction (Test 2327759 · 45 Q) |
| 12 | Semiconductor Electronics | 7964 | 0 | 16 | 5 | Mini Q Bank - Semiconductor Electronics (Test 2327938 · 33 Q) |
| 13 | Oscillations | 7965 | 0 | 17 | 6 | Mini Q Bank - Oscillations (Test 2327484 · 42 Q) |
| 14 | Alternating Current | 7966 | 0 | 17 | 9 | Mini Q Bank - Alternating Current (Test 2327788 · 39 Q) |
| 15 | Systems of Particles and Rotational Motion | 7967 | 0 | 17 | 12 | Mini Q Bank - Systems of Particles and Rotational Motion (Test 2327359 · 35 Q) |
| 16 | Gravitation | 7969 | 0 | 16 | 6 | Mini Q Bank - Gravitation (Test 2327374 · 45 Q) |
| 17 | Waves | 7970 | 0 | 17 | 4 | Mini Q Bank - Waves (Test 2327499 · 42 Q) |
| 18 | Electromagnetic Waves | 7971 | 0 | 16 | 7 | Mini Q Bank - Electromagnetic Waves (Test 2327812 · 34 Q) |
| 19 | Units and Measurement | 7972 | 0 | 16 | 8 | Mini Q Bank - Units and Measurement (Test 2327181 · 45 Q) |
| 20 | Electric Charges and Fields | 7973 | 0 | 16 | 8 | Mini Q Bank - Electric Charges and Fields (Test 2327648 · 45 Q) |
| 21 | Ray Optics and Optical Instruments | 7974 | 0 | 16 | 6 | Mini Q Bank - Ray Optics and Optical Instruments (Test 2327835 · 45 Q) |
| 22 | Mathematical Tools | 7975 | 0 | 13 | 18 | Recommended MCQs - 117 Questions (Test 1191884 · 117 Q) |
| 23 | Mechanical Properties of Solids | 7976 | 0 | 16 | 6 | Mini Q Bank - Mechanical Properties of Solids (Test 2327393 · 45 Q) |
| 24 | Electrostatic Potential and Capacitance | 7977 | 0 | 16 | 11 | Mini Q Bank - Electrostatic Potential and Capacitance (Test 2327667 · 45 Q) |
| 25 | Wave Optics | 7978 | 0 | 17 | 5 | Mini Q Bank - Wave Optics (Test 2327853 · 36 Q) |
| 26 | Current Electricity | 7979 | 0 | 17 | 11 | Mini Q Bank - Current Electricity (Test 2327683 · 43 Q) |
| 27 | Mechanical Properties of Fluids | 7980 | 0 | 16 | 8 | Mini Q Bank - Mechanical Properties of Fluids (Test 2327410 · 45 Q) |
| 28 | Dual Nature of Radiation and Matter | 7981 | 0 | 16 | 4 | Mini Q Bank - Dual Nature of Radiation and Matter (Test 2327872 · 43 Q) |
| 29 | Motion in A Straight Line | 7982 | 0 | 16 | 6 | Mini Q Bank - Motion in a Straight Line (Test 2327261 · 45 Q) |

Subject totals: 470 question sets · 236 tests · 0 videos.

## Chemistry — 24 chapters (Subject:4982)

| # | Chapter | Topic # | Videos | Q.Sets | Tests | First question set |
|---|---|---|---|---|---|---|
| 1 | Reaction Mechanism - Organic Chemistry | 7921 | 0 | 4 | 3 | Recommended PYQs (STRICTLY NCERT Based) (Test 8961950 · 9 Q) |
| 2 | Chemical Bonding and Molecular Structure | 7922 | 0 | 15 | 11 | Recommended MCQs - 159 Questions (Test 1162306 · 159 Q) |
| 3 | Structure of Atom | 7923 | 0 | 15 | 13 | Recommended MCQs - 140 Questions (Test 1160741 · 138 Q) |
| 4 | Chemical Kinetics | 7925 | 0 | 16 | 5 | Recommended MCQs - 128 Questions (Test 1161121 · 128 Q) |
| 5 | Aldehydes, Ketones and Carboxylic Acids | 7926 | 0 | 15 | 6 | Recommended MCQs - 170 Questions (Test 1156768 · 170 Q) |
| 6 | Classification of Elements and Periodicity in Properties | 7927 | 0 | 15 | 10 | Recommended MCQs - 122 Questions (Test 1162257 · 119 Q) |
| 7 | The p-Block Elements (XI) | 7929 | 0 | 14 | 3 | Mini Q Bank - The p-Block Elements (Test 2324890 · 44 Q) |
| 8 | Amines | 7930 | 0 | 15 | 5 | Recommended MCQs - 69 Questions (Test 1155788 · 69 Q) |
| 9 | Biomolecules | 7932 | 0 | 13 | 1 | Recommended MCQs - 73 Questions (Test 1165313 · 73 Q) |
| 10 | Organic Chemistry - Some Basic Principles And Techniques | 7933 | 0 | 14 | 27 | Recommended MCQs - 171 Questions (Test 1157854 · 171 Q) |
| 11 | Hydrocarbons | 7935 | 0 | 14 | 9 | Recommended MCQs - 123 Questions (Test 1157177 · 123 Q) |
| 12 | The p-Block Elements (XII) | 7936 | 0 | 15 | 3 | Mini Q Bank - The p-Block Elements (XIIth) (Test 2327048 · 45 Q) |
| 13 | Thermodynamics | 7938 | 0 | 15 | 8 | Recommended MCQs - 129 Questions (Test 1158356 · 129 Q) |
| 14 | The d and f Block Elements | 7940 | 0 | 15 | 3 | Recommended MCQs - 121 Questions (Test 1163851 · 121 Q) |
| 15 | Coordination Compounds | 7943 | 0 | 15 | 4 | Recommended MCQs - 118 Questions (Test 1163953 · 118 Q) |
| 16 | Equilibrium | 7944 | 0 | 15 | 7 | Recommended MCQs - 192 Questions (Test 1158395 · 192 Q) |
| 17 | Redox Reactions | 7945 | 0 | 14 | 7 | Recommended MCQs - 86 Questions (Test 1158324 · 86 Q) |
| 18 | Solutions | 7946 | 0 | 16 | 8 | Recommended MCQs - 134 Questions (Test 116129 · 134 Q) |
| 19 | Some Basic Concepts Of Chemistry | 7947 | 0 | 15 | 12 | Recommended MCQs - 118 Questions (Test 1157949 · 117 Q) |
| 20 | Electrochemistry | 7949 | 0 | 16 | 8 | Recommended MCQs - 117 Questions (Test 1161248 · 117 Q) |
| 21 | Alcohols,Phenols and Ethers | 7950 | 0 | 15 | 5 | Recommended MCQs - 124 Questions (Test 1157019 · 124 Q) |
| 22 | Haloalkanes and Haloarenes | 7951 | 0 | 15 | 8 | Recommended MCQs - 123 Questions (Test 1157090 · 123 Q) |
| 23 | Differentiations & Conversions - Organic Chemistry | 7952 | 0 | 1 | 2 | JEE-Mains MCQs (2014-2026) (Test 8995503 · 0 Q) |
| 24 | Salt Analysis | 11641 | 13 | 3 | 0 | Salt Analysis - Recommended Questions (Test 3488087 · 198 Q) |

Subject totals: 320 question sets · 168 tests · 13 videos.

## Botany — 17 chapters (Subject:4983)

| # | Chapter | Topic # | Videos | Q.Sets | Tests | First question set |
|---|---|---|---|---|---|---|
| 1 | Photosynthesis in Higher Plants | 7899 | 0 | 11 | 4 | Recommended MCQs - 173 Questions (Test 1159044 · 173 Q) |
| 2 | Organisms and Populations | 7900 | 0 | 12 | 5 | Recommended MCQs - 123 Questions (Test 1156923 · 123 Q) |
| 3 | Ecosystem | 7901 | 0 | 12 | 4 | Recommended MCQs - 96 Questions (Test 1156962 · 96 Q) |
| 4 | Biodiversity and Conservation | 7902 | 0 | 11 | 4 | Recommended MCQs - 162 Questions (Test 1156987 · 162 Q) |
| 5 | Plant Growth and Development | 7904 | 0 | 11 | 3 | Recommended MCQs - 70 Questions (Test 1159146 · 70 Q) |
| 6 | Cell Cycle and Cell Division | 7905 | 0 | 11 | 4 | Recommended MCQs - 92 Questions (Test 1158181 · 92 Q) |
| 7 | Cell - The unit of Life | 7907 | 0 | 11 | 7 | Recommended MCQs - 197 Questions (Test 1158104 · 197 Q) |
| 8 | Respiration in Plants | 7908 | 0 | 11 | 4 | Recommended MCQs - 132 Questions (Test 1159079 · 132 Q) |
| 9 | Molecular Basis of Inheritance | 7909 | 0 | 11 | 7 | Recommended MCQs - 272 Questions (Test 1155455 · 272 Q) |
| 10 | Biological Classification | 7910 | 0 | 11 | 5 | Recommended MCQs - 250 Questions (Test 1157810 · 250 Q) |
| 11 | Principles of Inheritance & Variation | 7911 | 0 | 11 | 5 | Recommended MCQs - 237 Questions (Test 1155609 · 237 Q) |
| 12 | Morphology of Flowering Plants | 7913 | 0 | 11 | 5 | Recommended MCQs - 360 Questions (Test 1157965 · 360 Q) |
| 13 | Plant Kingdom | 7915 | 0 | 12 | 7 | Recommended MCQs - 207 Questions (Test 1157849 · 207 Q) |
| 14 | Anatomy of Flowering Plants | 7916 | 0 | 12 | 5 | Recommended MCQs - 178 Questions (Test 1158021 · 178 Q) |
| 15 | Sexual Reproduction in Flowering Plants | 7917 | 0 | 11 | 6 | Recommended MCQs - 227 Questions (Test 1156486 · 227 Q) |
| 16 | The Living World | 7918 | 0 | 12 | 5 | Recommended MCQs - 66 Questions (Test 1155764 · 66 Q) |
| 17 | Microbes in Human Welfare | 7919 | 0 | 11 | 3 | Recommended MCQs - 112 Questions (Test 1156799 · 112 Q) |

Subject totals: 192 question sets · 83 tests · 0 videos.

## Zoology — 15 chapters (Subject:4980)

| # | Chapter | Topic # | Videos | Q.Sets | Tests | First question set |
|---|---|---|---|---|---|---|
| 1 | Biomolecules | 7983 | 0 | 12 | 3 | Recommended MCQs - 230 Questions (Test 1155398 · 230 Q) |
| 2 | Biotechnology and its Application | 7984 | 0 | 11 | 5 | Recommended MCQs - 120 Questions (Test 1156911 · 120 Q) |
| 3 | Animal Kingdom | 7985 | 0 | 12 | 6 | Recommended MCQs - 245 Questions (Test 1157921 · 245 Q) |
| 4 | Structural Organisation in Animals | 7986 | 0 | 12 | 6 | Recommended MCQs - 253 Questions (Test 1158057 · 253 Q) |
| 5 | Biotechnology Principles and Processes | 7987 | 0 | 11 | 5 | Recommended MCQs - 154 Questions (Test 1156846 · 154 Q) |
| 6 | Human Reproduction | 7988 | 0 | 11 | 6 | Recommended MCQs - 235 Questions (Test 1156619 · 235 Q) |
| 7 | Excretory Products and their Elimination | 7989 | 0 | 11 | 3 | Recommended MCQs - 139 Questions (Test 1159299 · 139 Q) |
| 8 | Neural Control and Coordination | 7990 | 0 | 12 | 5 | Recommended MCQs - 100 Questions (Test 1159390 · 100 Q) |
| 9 | Body Fluids and Circulation | 7991 | 0 | 11 | 6 | Recommended MCQs - 171 Questions (Test 1159233 · 171 Q) |
| 10 | Breathing and Exchange of Gases | 7992 | 0 | 11 | 5 | Recommended MCQs - 144 Questions (Test 1159266 · 144 Q) |
| 11 | Human Health and Disease | 7993 | 0 | 11 | 5 | Recommended MCQs - 190 Questions (Test 1156728 · 190 Q) |
| 12 | Reproductive Health | 7994 | 0 | 11 | 5 | Recommended MCQs - 107 Questions (Test 1155777 · 107 Q) |
| 13 | Chemical Coordination and Integration | 7995 | 0 | 11 | 2 | Recommended MCQs - 173 Questions (Test 1159528 · 173 Q) |
| 14 | Locomotion and Movement | 7996 | 0 | 11 | 4 | Recommended MCQs - 164 Questions (Test 1159338 · 164 Q) |
| 15 | Evolution | 7997 | 0 | 11 | 4 | Recommended MCQs - 182 Questions (Test 1156678 · 182 Q) |

Subject totals: 169 question sets · 70 tests · 0 videos.

## Salt Analysis deep-dive (re-verified 2026-12-31)

- `videos(first:13)` returned the same 13 edges, in sequence, as the earlier
  probe (`docs/neetprep-target-batch.md`): `Video:31967` … `Video:31979`,
  each `url` = `https://youtu.be/<id>`, `youtubeUrl` = null. No additions.
- All 3 question sets:

| # | Question set | Test # | Questions |
|---|---|---|---|
| 1 | Salt Analysis - Recommended Questions | 3488087 | 198 |
| 2 | JEE-Mains MCQs (2014-2026) | 8995504 | 22 |
| 3 | NCERT Exemplar (Objective) Based MCQs | 8995539 | 1 |

## Deep probe: Vital > Score Booster > Electric Charges and Fields (2026-12-31)

Path probed: Vital (`Course:5931`) → Score Booster → Physics → **Electric Charges
and Fields** (`Topic:7973`). The NEETprep app drawer’s “Score Booster” entry opens
the web route `/newui/scorebooster/coaching-aligned` in a WebView; fetched
unauthenticated it redirects to login (`/login?next=…coaching-aligned`) — the
coaching-aligned UI is gated, so chapter content was probed via GraphQL instead.

- Score Booster course (`Course:5699`, “Score Booster 2026”, `public:false`):
  `subjects{total} = 0` (empty tree), `tests{total} = 139` (full-length tests).
- `topic.videos` for Topic:7973: **total 0, edges []** — no structured lectures
  for this chapter. Candidate fields `test.videos` (on Mini Q Bank `Test:2327648`
  and Level 0.5 `Test:7685941`) and `topic.children` failed generically
  (inconclusive/nonexistent via GET text-render).
- `score-booster.html` now deep-links here
  (`?subject=Physics&chapter=Electric Charges and Fields`) and lists the banks
  below inside the chapter panel.

All 16 question sets (634 questions; 5 free):

| # | Question set | Test # | Questions | Free |
|---|---|---|---|---|
| 1 | Mini Q Bank - Electric Charges and Fields | 2327648 | 45 |  |
| 2 | Recommended MCQs - (NEW NCERT PATTERN) | 2670446 | 89 |  |
| 3 | Absorb Before You Solve MCQs | 2856267 | 30 |  |
| 4 | Level 0.5 | 7685941 | 85 |  |
| 5 | Recommended PYQs (STRICTLY NCERT Based) | 8961921 | 50 | yes |
| 6 | NCERT Exercise Based MCQs | 8993943 | 28 |  |
| 7 | Past Year (2019 onward - NTA Papers) MCQs | 8994025 | 21 | yes |
| 8 | Past Year (2016 - 2018) MCQs | 8994122 | 5 | yes |
| 9 | Past Year (2006 - 2015) MCQs | 8994219 | 14 | yes |
| 10 | NCERT Solved Examples Based MCQs | 8994310 | 18 |  |
| 11 | Padma Shri H C Verma (Objective Exercises) Based MCQs | 8994377 | 20 |  |
| 12 | AR & Other Type MCQs | 8994543 | 19 |  |
| 13 | NCERT Exemplar (Objective) Based MCQs | 8994573 | 13 |  |
| 14 | Past Year (1998 - 2005) MCQs | 8994698 | 12 | yes |
| 15 | NEET 2025 Level | 8995404 | 25 |  |
| 16 | JEE-Mains MCQs (2014-2026) | 8995520 | 160 |  |

All 8 `topic.tests` (mostly live-session tests from 2020; none free):

| # | Test | Test # | Questions | Minutes |
|---|---|---|---|---|
| 1 | Electric Charges & Fields - Live Session | 141 | 20 | 60 |
| 2 | Electric Charges and Fields - Live Session - NEET 2020 | 482 | 24 | 35 |
| 3 | Electric Charges & Fields - Live Session - 09 June 2020 | 13933 | 20 | 30 |
| 4 | Electric Charges & Fields - Live Session - 11 June 2020 | 14196 | 20 | 30 |
| 5 | Electric Charges and Fields - Super Live Session | 36946 | 20 | 30 |
| 6 | 20 March - Electric Charges & Fields and Electrostatic Potential & Capacitance | 143857 | 16 | 25 |
| 7 | Electric Charges and Fields (Coulomb's Law and Electric Field) | 898732 | 20 | — |
| 8 | Electric Charges & Fields (Gauss's Law & Dipole) | 898752 | 20 | — |

## Not probed

- Full `questionSets` / `tests` edge lists per chapter (only totals + first set).
- Question bodies beyond the earlier single-question samples.
- Other content types on Topic (candidate fields beyond `videos`/`questionSets`/`tests`).
