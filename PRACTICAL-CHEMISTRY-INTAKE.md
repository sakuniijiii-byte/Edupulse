# Chemistry — Principles Related to Practical Chemistry: MCQ intake

**Scope chosen by user: all printed MCQs. Status: source inventory and independent printed answer-grid audit complete; 192 stems/four-choice sets and all figures still need source comparison. No questions or images have been published.** The public `Chemistry|Principles Related to Practical Chemistry` count remains **0**. Do not convert Class 11 prose or open-ended self-checks into invented MCQs.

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

Each MCQ has exactly one unique printed `CRP` / `CPI` / `CRO` code, and 192 key cells were independently read from the three rendered printed grids (not merely accepted from the PDF text layer). `scripts/test-practical-chemistry-source-keys.py` independently compares those digits to the parser candidates; **192/192 matched**. This does **not** check text, figures, key validity in scientific terms, or UI availability.

## Known review blockers (source visual vs text-layer)

- Physical Q35–38 on PDF p.12 have complete matching-column **tables**, with Q35's numbered response codes continuing at the **top of the opposite column**. Raw clipped text is not a faithful row/column representation. Physical Q47 on p.13 has a four-vessel stem graphic with labels (I)–(IV), which must be compared, cropped and assigned to the stem.
- Inorganic p.31 contains charged ions with upper/lower glyphs and formulae (`CPI002`, `CPI012`–`CPI015`) that the text layer flattens or disorders. Later inorganic pages require the same raised/lowered-symbol and image inspection; the full figure inventory has **not** been established.
- Organic p.48 has custom-font dropped letters in extracted text, e.g. `CRO005` “sed for al ohol” instead of printed “used for alcohol”, `CRO009` “sol tion” instead of “solution”, and `CRO014` “t rn” instead of “turn”. Organic p.49 `CRO018` has an extracted `(  )` where the third printed choice marker must be checked visually. On p.52 `CRO049`–`CRO051` and `CRO055` contain structures/answer-choice artwork that cannot be reconstructed from OCR fragments.
- These are **identified review needs, not completed repairs**. Preserve the original publisher wording and answer cells even when unusual; no guessed diagram or incomplete answer choice may enter Practice.

## Required next gates

1. Review all **192 stems and 768 ordered choice slots**, each formula, table, reaction and graphic against the rendered PDF. Record per-ID repairs/uncertainties and source page rectangles; distinguish candidate extraction from independent print review. Any printed key discrepancy must be investigated rather than silently fixed.
2. Produce complete figures as lossless, individually inspected source crops mapped to stem or exact choice A–D; include pixel/byte hashes and check every final image visually against print. Keep the original Class 11 theory separate from the MCQ source.
3. Only after each exercise section is source-reviewed, build an **isolated unpublished** real-Practice preview at desktop and mobile sizes; verify all 47/90/55 rendered IDs, four ordered choices, decoded graphics, maths, keys and no dropped questions. Record this checkpoint before starting the next section or marking it complete.
4. Publish the chapter with guarded source-to-bank/asset/index tests; preserve existing reviewed Biomolecules/Hydrocarbons and legacy banks. Following merge and an actual Vercel production deployment, independently byte-check the public domain and browser-render the published chapter. Local preview and published production are separate evidence states.

Do not report this chapter as live based on the intake or the successful key audit. The publisher's supplied filenames are misleading; the source hashes and printed exercise headings determine the scope.
