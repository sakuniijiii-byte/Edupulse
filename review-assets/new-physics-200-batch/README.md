# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

This is the same single batch of **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. All 200 selected printed answer-grid cells were independently read from the rendered source tables (Wave PDF p.11; Thermal PDF p.25). The 200 stems and 800 option strings *in this queue* are still parser drafts and have **not** been promoted or approved as source-accurate copy.

Since the original queue was staged, **39 separately transcribed Wave Optics Exercise I Q1–42 cards were locally published** after rendering and reviewing PDF pp.2–4, checking choices/keys, scientific answers, figure placements, chapter and duplicate stems. **37** of those source question numbers occur in this 200-row queue; Q24 and Q30 were excluded by the rapid parser filter but reviewed directly from print. Queue rows for the 37 have `canonical_release` links; those links do **not** approve their displayed draft wording. Wave Q5, Q11 and Q23 are **held** for documented printed-source disputes; Q5/Q11 have queue rows, Q23 does not. Canonical banks and content digests are recorded in `data/pdf-wave-optics-ex1-pages2-3-source-review.json` and `data/pdf-wave-optics-ex1-page4-source-review.json`.

All remaining source questions and candidate rows need full review. The local Physics count is **246/2,540** (previously 207), with **2,294** still unpublished; public production remains unverified.

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
python3 scripts/test-wave-optics-ex1-pages2-3-published.py
python3 scripts/test-wave-optics-ex1-page4-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand source-PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source review as the release record. The browser's “locally inspected” bookmark is personal and **not** a review approval. For remaining rows, compare every stem, ordered alternative, formula, figure and publisher code against rendered print, validate scientific answers and chapter routes, check duplicates and hold disputes. Do not import queue drafts as Practice cards. A local build or passing preview status does not verify public production.
