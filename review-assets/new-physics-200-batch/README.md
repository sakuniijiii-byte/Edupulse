# Physics 200-question rapid **review queue** — NOT a Practice release

User-requested single 200-cell batch, staged for fast source review from two supplied PDFs: **100 Wave Optics Exercise I** (printed Q1–105 with flagged rows skipped) and **100 Thermal Physics Exercise I** (printed Q1–127 with flagged rows skipped). The exact 200 candidates, four text-layer choices each, publisher-code candidates, source PDF SHA-256 digests and candidate answer-grid page numbers are in [`queue.json`](queue.json). Selection excludes fragments where the text-layer parser flagged obvious figure/symbol/marker errors or missing/duplicate choices, but that exclusion is **not** proof the remaining rows are accurate. Automated hints prioritize **75 math/unit rows** and **22 cross-reference rows** (overlapping sets), but a row without hints is not approved. The **200 selected printed-grid cells** have now been visually checked against the rendered Wave Optics PDF p.11 and Thermal Physics PDF p.25 tables, recorded in `scripts/new-physics-200-print-keys.py`, and matched against text-layer candidates. These are verified *printed grid values*, not verified correct scientific answers. No question stem, option order, diagram, formula, topic, scientific answer or duplicate status has been approved. Do not import these rows into live Practice.

Run from repository root:

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

Open `/` on that server. It shows each candidate alongside an on-demand rendering of its source PDF page; use the answer-grid button to compare the **printed** key. The source PDFs are supplied attachments under `source-pdfs/` and are deliberately not committed to Git. The source viewer renders image bytes on demand. The browser's “locally inspected” marker is an ephemeral personal bookmark, **not** an approval or publication workflow. Long formulas and row continuations require direct print comparison. Reviewer UI does not route to Practice or alter `data/practice-bank-index.json`.

Before any publication, independently compare all 200 stems and **800 options** with rendered source pages; then verify the keyed choices scientifically, calculations, figure placements, duplicates and chapter routes; document or hold mismatches; only then create source-locked bank manifests and run desktop/mobile, build, served-byte, CI and hosted checks. This queue does not change the current **207/2,540 locally published** total. Public production remains unverified for PR #178.
