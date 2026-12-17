# Chemistry — Principles Related to Practical Chemistry: MCQ intake

**Scope chosen by user: all printed MCQs. Status: 192 answer-grid cells checked independently; Physical Chemistry 47 stems/188 ordered choices and five figures source-reviewed and separately browser-previewed, Inorganic 90 and Organic 55 still unreviewed. No questions or images have been published.** The public `Chemistry|Principles Related to Practical Chemistry` count remains **0**. Do not convert Class 11 prose or open-ended self-checks into invented MCQs.

## Source identity and exercise map

- `206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf` and `207_Physical_Chemistry_Principles_Related_To_Practical_Chemistry.pdf` are **byte-for-byte identical** 52-page Class 12 booklets, SHA-256 `408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae`. Filename prefixes do **not** restrict their contents: each contains physical, inorganic **and** organic chemistry exercises. Use the `206` copy once, not both copies as separate sources.
- `208_Organic_Chemistry_Principles_Related_To_Practical_Chemistry.pdf` is a distinct 18-page Class 11 theory booklet, SHA-256 `2914085d3f92f4a5332936c59bd9d9a196eb79e581b3a23648287b7caf30a90f`; it has no printed four-choice exercise/answer grid. It is reference material, not a 193rd question source.
- The original PDFs are retained under ignored `source-pdfs/`, not committed. The candidate per-code spans are at ignored `.cache/pdf-drafts/chemistry-practical-chemistry/candidate-questions.json`; **they are not a publishable bank**. `scripts/inventory-practical-chemistry.py` regenerates the inventory with source-hash and contiguous-code assertions. Persistent `data/pdf-practical-chemistry-intake.json` records the scope and incomplete fields.

| Class 12 section | Code prefix and IDs | PDF MCQ pages | Printed pages | Key PDF page | Printed questions |
| --- | --- | --- | --- | --- | ---: |
| Physical | CRP001–CRP047 | 10–13 | 48–51 | 13 | 47 |
| Inorganic | CPI001–CPI090 | 31–37 | 69–75 | 37 | 90 |
| Organic | CRO001–CRO055 | 48–52 | 86–90 | 52 | 55 |
| **Total distinct** | | | | | **192** |

Each MCQ has exactly one unique printed `CRP` / `CPI` / `CRO` code, and 192 key cells were independently read from the three rendered printed grids (not merely accepted from the PDF text layer). `scripts/test-practical-chemistry-source-keys.py` independently compares those digits to the parser candidates; **192/192 matched**. This grid audit alone does **not** check text, figures, key validity in scientific terms, or UI availability.

## Physical Chemistry section checkpoint — completed locally, still unpublished

All **47 CRP questions** on PDF pp.10–13 were compared one by one with the rendered original: 47 printed stems, **188 ordered choices**, 47 independently transcribed printed keys and all five non-text stem panels. `data/pdf-practical-physical-source-review.json` records their source hash, page, printed key, final text, source text-layer candidate and crop SHA-256. `scripts/review-practical-physical.py` regenerates it using the ignored original and parser candidates. `scripts/test-practical-physical-source.py` guards 47 IDs, 188 choice slots, all 47 keys, all five figure hashes/slots and the public chapter count still being **0**.

The source-specific repairs include a text-layer option-marker boundary at CRP009; the left-to-right-column split for CRP035; complete matching-table panels (CRP035–038); the whole four-vessel labelled diagram *plus* assertion/reason text at CRP047; and raised/lowered chemical indices and charge notation in relevant physical MCQs. Publisher spelling, including “neutratization” and “litums”, and the printed keys were retained. Five individual 300-DPI source crops were visually inspected against their pages and are persisted under `review-assets/practical-physical/`, **not public images**.

A separate noindex Practice overlay at `.cache/practical-physical-preview/` (port 8772 when running) loaded and normalized all 47, displayed every stem/four choices/key/assigned panel at **1280×900 and 390×844**, decoded all five figures at both sizes and found **zero** content/figure/math/overflow errors. Actual screenshot cards CRP017, CRP035, CRP038 and CRP047 were inspected at desktop/mobile sizes. This checkpoint fulfills the section-level local preview gate; the app's public catalog and legacy manifest were unchanged. Remaining unresolved source-review IDs: **CPI001–CPI090 and CRO001–CRO055**; do not call the combined chapter complete.

## Known review blockers (source visual vs text-layer)

- Physical Q35–38 on PDF p.12 have complete matching-column **tables**, with Q35's numbered response codes continuing at the **top of the opposite column**. Raw clipped text is not a faithful row/column representation. Physical Q47 on p.13 has a four-vessel stem graphic with labels (I)–(IV). **Resolved in the separate physical source ledger/preview** with five stem panels; do not reuse the raw candidate spans.
- Inorganic p.31 contains charged ions with upper/lower glyphs and formulae (`CPI002`, `CPI012`–`CPI015`) that the text layer flattens or disorders. PDF p.32 `CPI029` and p.33 `CPI034`–`CPI035` contain *two distinct sets* of `(1)`–`(4)` markers: matching-list entries **and** actual answer codes, so naïve four-option parsing makes eight false choices. `CPI036` starts at the bottom of the left column while its four answers continue at the top of the right. `CPI038`–`CPI040` share a two-arrow chemical passage/diagram; `CPI041`–`CPI042` share another reaction passage across the page boundary. These must be complete stem context, not omitted or attached to the wrong option. Later inorganic pages require the same raised/lowered-symbol and image inspection; the full figure inventory has **not** been established.
- Organic p.48 has custom-font dropped letters in extracted text, e.g. `CRO005` “sed for al ohol” instead of printed “used for alcohol”, `CRO009` “sol tion” instead of “solution”, and `CRO014` “t rn” instead of “turn”. On p.49 `CRO018` has an extracted `(  )` where print clearly shows choice **(3)**. PDF p.51 `CRO034` prints four different aromatic structures; `CRO035` prints four benzene-sulphonyl/chloro reagent alternatives, not just text. `CRO045`–`CRO046` have charged complex formulae corrupted by the custom text layer. On p.52 `CRO049`–`CRO051` and `CRO055` contain structures/answer-choice artwork that cannot be reconstructed from OCR fragments.
- The Inorganic and Organic items above are **identified review needs, not completed repairs**. Preserve the original publisher wording and answer cells even when unusual; no guessed diagram or incomplete answer choice may enter Practice.

## Required next gates

1. Finish the **remaining 145 stems and 580 ordered choice slots** (90 inorganic + 55 organic), each formula, table, reaction and graphic against the rendered PDF. Record per-ID repairs/uncertainties and source page rectangles; distinguish candidate extraction from independent print review. Any printed key discrepancy must be investigated rather than silently fixed.
2. Produce complete figures as lossless, individually inspected source crops mapped to stem or exact choice A–D; include pixel/byte hashes and check every final image visually against print. Keep the original Class 11 theory separate from the MCQ source.
3. The isolated physical-section preview (47/47 at desktop/mobile) has passed. After each remaining section is source-reviewed, repeat the **isolated unpublished** real-Practice browser preview at desktop and mobile sizes; verify all 90/55 rendered IDs, four ordered choices, decoded graphics, maths, keys and no dropped questions. Record each checkpoint before starting the next section or marking it complete.
4. Publish the chapter with guarded source-to-bank/asset/index tests; preserve existing reviewed Biomolecules/Hydrocarbons and legacy banks. Following merge and an actual Vercel production deployment, independently byte-check the public domain and browser-render the published chapter. Local preview and published production are separate evidence states.

Do not report this chapter as live based on the intake or the successful key audit. The publisher's supplied filenames are misleading; the source hashes and printed exercise headings determine the scope.
