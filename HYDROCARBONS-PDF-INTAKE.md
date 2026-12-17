# Hydrocarbons PDF — intake and release hold

**Status: partial source review; NOT published, NOT chapter-complete.** The automated draft is deliberately kept under ignored `.cache/pdf-drafts/chemistry-hydrocarbons/`; it is not a Practice bank. PDF pages 2–3 (Exercise I Q1–23) now have local source-reviewed records; the remaining **128 questions** still need question-by-question source comparison. No chapter preview has been performed because the whole chapter and figures are not ready. Do not publish the draft or count its questions as live.

## Source inventory

- Original attachment: `EXERCISE - HYDROCARBON.pdf`; working copy: ignored `source-pdfs/EXERCISE - HYDROCARBON.pdf` (retained locally outside Git).
- SHA-256: `d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6`.
- 21 PDF pages, cover at PDF page 1; question pages 2–21 correspond to printed pages 136–155. Text layer plus bitmap and vector chemical structures; two-column layout. The printed key grids are on PDF pages 9, 16 and 21, respectively.
- Chemistry → Hydrocarbons (the Practice chapter currently exists but the PDF is not yet published there).

| Exercise | PDF question pages | Printed pages | Printed numbered questions | Key-grid page | Automated candidate crops (unreviewed) |
| --- | --- | --- | ---: | ---: | ---: |
| I, Conceptual | 2–9 | 136–143 | 1–71 | 9 (143) | 65 |
| II, Previous Year | 10–16 | 144–150 | 1–47 | 16 (150) | 81 |
| III, Analytical | 17–21 | 151–155 | 1–33 | 21 (155) | 81 |
| **Total** | | | **151** | **151 machine-read key cells** | **227 candidate crops** |

The three 1-based question sequences and draft counts were checked automatically against page regions. **All 151 printed answer-key cells were then read independently from rendered PDF pages 9/16/21 and compared with the PDF text layer and unpublished draft** using `.venv/bin/python scripts/test-hydrocarbons-source-keys.py` (pass). This is a key-grid check, **not** a question-by-question source proofread or a certification of crop completeness/placement. The 227 crops are raw *candidates*, not the count of correct or distinct published figures. PDF pp.2–3 / Exercise I Q1–23 have separate local review records at `.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page{2,3}/reviewed-questions.json`, regenerable with the two `scripts/pdf_hydrocarbons_page*_review.py` scripts. Ten corrected stem/option panels on those pages were compared against print; all other candidate crops remain unreviewed.

Per-page extracted question ranges (PDF page → printed page → exercise and IDs):

| PDF/print | Exercise | IDs | PDF/print | Exercise | IDs |
| --- | --- | --- | --- | --- | --- |
| 2/136 | I | 1–12 | 3/137 | I | 13–23 |
| 4/138 | I | 24–33 | 5/139 | I | 34–43 |
| 6/140 | I | 44–51 | 7/141 | I | 52–59 |
| 8/142 | I | 60–69 | 9/143 | I | 70–71 |
| 10/144 | II | 1–6 | 11/145 | II | 7–14 |
| 12/146 | II | 15–22 | 13/147 | II | 23–31 |
| 14/148 | II | 32–38 | 15/149 | II | 39–45 |
| 16/150 | II | 46–47 | 17/151 | III | 1–5 |
| 18/152 | III | 6–14 | 19/153 | III | 15–22 |
| 20/154 | III | 23–30 | 21/155 | III | 31–33 |

## Confirmed draft blockers (examples, not an exhaustive question audit)

Comparison of rendered printed pages with the **unpublished draft** immediately found source-fidelity problems. These are problems with the preliminary extraction, **not** evidence that the printed PDF is wrong:

- Exercise I Q7 (PDF p.2 / printed p.136): printed cyclopentanone → cyclopentane structures disappear from the **raw** draft stem; the local p.2 review now retains the complete printed conversion as a checked stem panel. This correction is **not yet published**.
- Exercise I Q70–71 (PDF p.9 / printed p.143): Q70's draft repeats the question number inside the stem and lacks a faithful whole reaction; Q71 has misplaced structure labels and partial option text, despite candidate crops.
- Exercise II Q1 (PDF p.10 / printed p.144): the printed stem and four *pairs* of distinct brominated aromatic structures are not faithfully represented by the extracted text; the draft splits each paired option across multiple unverified image fragments.
- Exercise III Q2 and Q4–5 (PDF p.17 / printed p.151): draft text carries stray reagent/structure fragments into neighbouring fields; Q4's four complete aromatic-order options and Q5's ester/NO₂ structures require source-aligned, separately checked full panels.
- Additional image-only-option candidates occur in all three exercises; merely obtaining four option slots and a parsed key does not show that the correct images are attached to them. Exercise I Q23 now has four separately source-compared option panels in the local review; the **remaining unreviewed questions and candidate crops** still need stem/choice/placement checking.

## Required before publication

1. Correct the draft question by question against rendered PDF pages and all three printed key grids; keep stable `(EXERCISE - HYDROCARBON.pdf, exercise, question number)` IDs. Explicitly inspect superscripts, reaction conditions, molecular structures and every answer option; record uncertain fields rather than guessing.
2. Recrop or reassign all needed bitmap **and** vector panels at 300 DPI. Inventory, OCR and visually compare each final crop to print, and ensure each image-only option has its *own* decodable image. A candidate ZIP does not satisfy this gate.
3. Produce reviewed source JSON/ZIP per exercise, QA record and regression fixtures; then publish in the app's schema, regenerate the PDF manifest and local Practice catalog, and reconcile existing non-PDF Hydrocarbons questions.
4. Run extractor/figure/loader/count/browser/build regressions. After this chapter is completed, review the actual Hydrocarbons Practice UI at desktop and mobile widths, traversing **every question and option**, checking all images and recording the chapter-specific local-preview checkpoint. Only then assess public release and deployment separately.

`all_math_proofread: false`; `all_crops_visually_reviewed: false`; `local_chapter_preview_complete: false`; `public_domain_verified: false`. The preliminary draft must not be used as a publication source without the reviews above.
