# Biology exercise PDFs — two Practice chapters

**State: production-verified at `https://edupulse.cc.cd`.** The Practice catalog indexes **152** questions in `Biology|Cell Cycle and Cell Division` and **192** in `Biology|Cell: The Unit of Life`. No other Biology chapters were changed.

| Source (in ignored `source-pdfs/`) | PDF pages | Ex I | Ex II | Ex III | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| `Cell Cycle And Cell Division - Exercise (2).pdf` | 19 | 55 | 57 | 40 | **152** |
| `Cell_ The Unit Of Life - Exercise (1).pdf` | 23 | 70 | 52 | 70 | **192** |

The two PDFs are SHA-256-locked in `data/pdf-cell-biology-intake.json`. Codes `CD`/`CL` are noncontiguous and printed numbering restarts in each exercise. The release contains six banks, **344 distinct MCQs, 1,376 ordered choice slots, 344 printed keys, 13 distinct diagram crops and 17 figure assignments** (the diagram at Unit-of-Life PDF p.15 is shared by Exercise III Q3–7).

## Source checks and limits

- The PDFs contain digital type-set text. Across all 42 pages, a second character-level extraction (`rawdict`) matched the page text extraction **glyph-for-glyph after whitespace normalization**. Each of the 344 code/printed-number pairs, stems, four ordered choices, source pages and figure references is checked against a source-review ledger (`data/pdf-cell-biology-source-review.json`). No artificial explanations or shuffled options were inserted.
- All **six printed answer-key grids** were independently transcribed from rendered pages (Cycle PDF pp.6, 14, 19; Unit PDF pp.7, 14, 23), and all 344 key cells agree with their candidate rows (`data/pdf-cell-biology-answer-grid-review.json`).
- Column-wrapped matching tables (`CD0161`, `CL0236`, `CL0273`, `CL0285`) and the side-by-side option table (`CD0111`) were corrected from rendered pages. Diagram labels removed from duplicated text remain visible in the assigned crops. The 13 crops and their assignments were inspected on the corresponding rendered pages; content image blocks on every PDF page are required to be covered by an assigned crop.
- This is a digital-glyph/source-layout audit with visual inspection of figures and layout exceptions, **not** a separate human re-transcription of every word on all 344 rendered cards. `pdfReviewComplete: false` remains as in earlier PDF-derived banks; it does not mean the answer key was guessed.

## Release gates

```sh
python3 scripts/test-cell-biology-published.py
node scripts/generate-practice-bank-index.mjs --check
npm run build
python3 scripts/test-cell-biology-published.py --base-url http://127.0.0.1:4173
CELL_BIOLOGY_PUBLISHED=1 SITE_ORIGIN=http://127.0.0.1:4173 \
 LD_LIBRARY_PATH=.cache/pdf-browser/chromium-libs CHROMIUM_EXECUTABLE=/tmp/chromium \
 node scripts/test-cell-biology-preview.mjs
```

The unpublished overlay was separately checked at 1280×900 and 390×844 before the one-shot `scripts/publish-reviewed-cell-biology.py` was run. Do **not** rerun that fail-closed publisher on the published tree. The same browser guard passed all **344 published local cards** at both viewport sizes, decoded all 13 PNGs, and found zero card/figure/overflow errors.

PR **#147** merged at `e41f3b17d07599da919ef138de36255a8150fc70`. The intended Vercel production deployment `dpl_GSY5toRQHsGB6EjKdRwYVL63fkUH` reached READY/PROMOTED and was assigned to `edupulse.cc.cd`. Public-domain GitHub Actions byte run **50057976183**, passing attempt 2, checked all 24 Biology files; its first attempt had an unrelated transient Hydrocarbons TLS handshake timeout. Browser run **50057981633** passed all 344 Biology cards and 13 diagrams at both desktop and mobile sizes, alongside the original 2,642 PDF cards. See `data/pdf-cell-biology-production-verification.json` for the release attestation. The attestation is specific to this deployment; later deployments require fresh checks.
