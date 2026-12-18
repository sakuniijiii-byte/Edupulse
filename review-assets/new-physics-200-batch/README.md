# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

This is the original batch of **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. Its displayed stems and 800 option strings remain **parser drafts, never canonical cards**. The 200 selected printed-grid cells were visually read from the rendered Wave PDF p.11 and Thermal PDF p.25; the **entire Wave Exercise I printed grid Q1–120** has since been transcribed independently in `scripts/new-physics-200-print-keys.py`.

Wave Optics Exercise I Q1–120 has been reviewed directly from rendered PDF pp.2–11. **105 separately transcribed canonical questions** are locally published in six source-locked banks; **15 disputed printed questions are held**: Q5/Q11/Q23/Q44/Q47/Q50/Q53/Q59/Q64/Q81/Q82/Q85/Q105/Q116/Q119. All **100 selected Wave queue rows** now have a `canonical_release` link (88) or `held_source_dispute` (12). The other 17 published Wave cells and 3 held cells were not selected for the rapid queue and were reviewed directly from print. The queue's *draft fields* remain unapproved, including on linked rows. Q60 and Q62 retain source diagrams. Review ledgers: `data/pdf-wave-optics-ex1-pages2-3-source-review.json`, `data/pdf-wave-optics-ex1-page4-source-review.json`, `data/pdf-wave-optics-ex1-pages5-6-source-review.json`, `data/pdf-wave-optics-ex1-page7-source-review.json`, `data/pdf-wave-optics-ex1-pages8-9-source-review.json`, and `data/pdf-wave-optics-ex1-pages10-11-source-review.json`.

**Thermal Physics's 100 queue rows and the remaining Physics source exercises are still unreviewed/unpublished.** Local new-Physics intake: **312/2,540 published; 2,228 unpublished**. Public production remains unverified.

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
python3 scripts/test-wave-optics-ex1-pages10-11-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source ledger as the release record. The browser's “locally inspected” bookmark is personal, not approval. For remaining sources compare every stem, ordered choice, formula, figure and code against rendered print; check scientific answers, chapter and duplicates, and hold disputes. Do not bulk-import the queue. A passing local build or preview status does not verify public production.
