# Hydrocarbons PDF — intake, review and publication

**Status: source reviewed 151/151; published as three Practice banks; production byte and browser checks passed separately.** See `data/pdf-hydrocarbons-chapter-manifest.json` for the independently reviewed chapter and `data/pdf-hydrocarbons-source-review.json` for the question-by-question source ledger. The prior 19-PDF `data/pdf-site-manifest.json` and `data/pdf-site-audit.json` retain their **legacy-only** scope; they are not an aggregate including this chapter. The raw automated draft under ignored `.cache/pdf-drafts/chemistry-hydrocarbons/` is not a publication source.

## Source inventory

- Original attachment: `EXERCISE - HYDROCARBON.pdf`; retained locally at Git-ignored `source-pdfs/EXERCISE - HYDROCARBON.pdf` (not committed).
- SHA-256: `d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6`.
- 21 PDF pages: cover p.1; Exercise I Q1–71 on pp.2–9; Exercise II Q1–47 on pp.10–16; Exercise III Q1–33 on pp.17–21. Printed page = PDF page + 134. Printed key grids: PDF pp.9, 16, 21.
- Draft: 151 numbered candidates, 151 extracted key cells, **227 unverified candidate crops** (65/81/81). Independent transcription of all 151 printed key cells agrees with the draft and review ledger (`scripts/test-hydrocarbons-source-keys.py`). This alone does not establish fidelity of question text or structures.
- Reviewed: all 151 source question IDs, choices and keys in twenty `scripts/pdf_hydrocarbons_page*_review.py` files, aggregated by `scripts/generate-hydrocarbons-source-review.py`. **236** final source-aligned PNG panels (61 stem, 175 option) were prepared at 300 DPI; all are SHA-256 pinned in the ledger and bound to their precise Practice slot.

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

## Confirmed draft mistakes and prevention

These are defects in the **unpublished automated extraction**, not errors in the printed PDF. This list documents confirmed examples, not a claim that every other draft question was flawless.

| Draft issue | Source-backed correction | Prevention gate for later PDFs |
| --- | --- | --- |
| I Q7 omitted the cyclopentanone → cyclopentane graphic | Reviewed full stem panel, PDF p.2 | Compare every graphic-containing stem with rendered print, including vector paths; zero missing-panel tolerance. |
| I Q70 repeated its number and lost part of the reaction; Q71 displaced structure labels and option text | Complete print-aligned p.9 stem and choice records | Check each ID boundary, page transition and text/graphic adjacency; inspect final card. |
| II Q1 split each brominated-aromatic structure pair into fragments | Complete stem and four separately assigned compound-pair choices from p.10 | Verify each image-only answer is *one whole, correctly lettered* answer; check rendered choice A–D individually. |
| III Q2 and Q4–5 mixed neighbouring reagents/structures into text fields | Source-aligned p.17 transcriptions and whole diagrams, including four separate Q4 choices | Audit two-column reading order and next-question boundaries, then visually compare each final crop and its card. |
| Overlapping/clipped candidate crops and potentially ambiguous option assignment on pp.7, 14, 15 and 17 | Refined bounds, reviewed named p.7 Q52/Q59 stems; p.14 Q36 A–D; p.15 Q40 C/D; p.17 Q3 C/D individually | Inspect individually named PNGs, not only montages or parallel-image displays; record crop SHA and exact stem/choice slot. |

The general mistake ledger and updated reusable master prompt live in `PDF-Mistakes-and-Prevention.md` and `Enhanced PDF Extraction & Figure Cropping Master Prompt.md`; `AGENTS.md` requires a desktop/mobile local Practice review for every subsequent chapter.

## Verification evidence and release boundary

- `.venv/bin/python scripts/generate-hydrocarbons-source-review.py --check`: 151 contiguous IDs, zero missing, source hash-pinned. `.venv/bin/python scripts/test-hydrocarbons-source-keys.py`: all 151 independently read printed key cells pass.
- KaTeX: **149** dollar-delimited expressions render with `throwOnError`; 0 parse failures (local test). The *actual app* chapter preview additionally detected no `.katex-error` or `.ep-math-raw` on any of the 151 cards.
- The separate unpublished overlay, followed by the **locally published** build, was tested in the actual Practice app at 1280×900 and 390×844. Each viewport loaded and rendered **151/151** cards, decoded **236/236** figures, and reported no content/key/figure-placement/math/visible horizontal-overflow errors. Results and representative screenshots are local cache evidence in `.cache/hydrocarbons-preview/`; the Tailwind CDN is unavailable in this sandbox and its unrelated `tailwind is not defined` warning was recorded, not counted as a chapter rendering failure.
- `.venv/bin/python scripts/test-hydrocarbons-published.py --base-url http://127.0.0.1:8770`: every published bank/figure matched the source-review slot and hash; 241 locally served assets byte-matched. Existing legacy `scripts/audit-pdf-site.py` passed 2,642 questions/686 figures and 744 locally served legacy assets; the 218 Python PDF fixtures passed. The Practice catalog has 160 banks, 78 chapter counts, and **Hydrocarbons 151**. Web build copied all three banks and figure assets.
- **Production was checked separately after release.** PR #139 merged as `97200bc4bf980d3b19b6baac3ee578a907dc6982`. The Vercel production deployment was READY/PROMOTED for `edupulse.cc.cd`; the [desktop/mobile browser workflow](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50029768242) rendered all 151 Hydrocarbons cards and decoded all 236 figures at each width, alongside 2,642 prior PDF questions. The first live-byte audit [failed](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50029764199) without accessible diagnostic logs; it must not be counted as success. The same deployed content subsequently [passed both legacy and Hydrocarbons byte checks](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50030080133). After PR #140's diagnostics-only deployment was READY/PROMOTED, a fresh [main-branch production audit](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50030915019) again passed both, including 241 Hydrocarbons and 744 legacy served-asset comparisons. Do not infer successful checks from the local preview alone. `production_verified: false` in the checked-in *build-time* manifest is intentionally not self-attestation of a future deployment; these externally run workflows are the production evidence.
