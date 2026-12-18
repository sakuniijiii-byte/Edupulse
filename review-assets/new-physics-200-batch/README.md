# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

This remains the original batch of **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. All 200 selected printed answer-grid cells were independently read from the rendered source tables (Wave PDF p.11; Thermal PDF p.25). The 200 displayed stems and 800 options are **parser drafts, never canonical cards**.

Separately transcribed from rendered Wave Optics PDF pp.2–7, **65 Exercise I questions** are now locally published in four source-locked banks. **63** of their printed question numbers occur in the 200-row queue; Q24 and Q30 were excluded by rapid parser filters but reviewed directly from print. Queue entries for 63 have `canonical_release` links, which do **not** approve their displayed draft strings. **Nine printed Wave questions are held**: Q5/Q11/Q23 from pp.2–3 and Q44/Q47/Q50/Q53/Q59/Q64 from pp.5–6. Eight of those have queue entries; Q23 does not. Q60 and Q62 preserve source diagrams. Review ledgers: `data/pdf-wave-optics-ex1-pages2-3-source-review.json`, `data/pdf-wave-optics-ex1-page4-source-review.json`, `data/pdf-wave-optics-ex1-pages5-6-source-review.json`, `data/pdf-wave-optics-ex1-page7-source-review.json`.

All remaining source cells require full review. **Local Physics: 272/2,540 published, 2,268 unpublished**. The entire Thermal Physics source remains unreviewed and unpublished; public production is unverified.

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
python3 scripts/test-wave-optics-ex1-pages2-3-published.py
python3 scripts/test-wave-optics-ex1-page4-published.py
python3 scripts/test-wave-optics-ex1-pages5-6-published.py
python3 scripts/test-wave-optics-ex1-page7-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source ledger as the release record. The browser's “locally inspected” bookmark is personal, not approval. For remaining questions, compare every stem, ordered choice, formula, figure and publisher code with rendered print; check the scientific answer, chapter and duplicates, and hold disputes. Do not bulk-import the queue. A passing local build or preview status does not verify public production.
