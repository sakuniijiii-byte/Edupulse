# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

The original batch contains **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. Its displayed stems and 800 option strings remain **parser drafts, never canonical cards**. The 200 selected printed-grid cells were visually read from rendered Wave PDF p.11 and Thermal PDF p.25; the **entire Wave Exercise I printed grid Q1–120** was independently transcribed in `scripts/new-physics-200-print-keys.py`.

Wave Optics Exercise I Q1–120 was reviewed from rendered PDF pp.2–11. **105 separately transcribed canonical questions** are locally published in six source-locked banks; **15 disputed printed questions are held**: Q5/Q11/Q23/Q44/Q47/Q50/Q53/Q59/Q64/Q81/Q82/Q85/Q105/Q116/Q119. All **100 selected Wave queue rows** have a `canonical_release` link (88) or `held_source_dispute` (12). Another 17 published and 3 held Wave cells were outside the rapid selection. Queue draft strings remain unapproved, including linked rows. Q60/Q62 retain source diagrams. Wave review ledgers: `data/pdf-wave-optics-ex1-{pages2-3,page4,pages5-6,page7,pages8-9,pages10-11}-source-review.json`.

Thermal Physics Exercise I **PDF pp.2–5 Q1–36** is separately source-reviewed. **35 canonical questions** are locally published in **Thermal Properties of Matter**, preserving 140 ordered alternatives and twelve rendered source graphics, including Q29's matching table/graph and Q33's **four separately cropped, ordered graph choices**. **Q14 is held**: printed key C (zero) applies to mechanical strain, while the unqualified longitudinal strain can mean nonzero thermal strain A; see p.3 ledger. Q6 retains the exceptional printed HT0293 code and Q33 HT0311; other publisher-code gaps are preserved. Twenty-five selected Thermal queue rows are linked, one is held, and ten published cards are outside the rapid selection. The other **74 selected Thermal rows remain unreviewed**; Q37 onward and Exercises II/III are not published by this release. Canonical banks: `data/physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z0{1,2,3,4}.json`; ledgers: `data/pdf-thermal-physics-ex1-page{2,3,4,5}-source-review.json`.

**Local new-Physics intake: 347/2,540 published; 2,193 unpublished.** Public production remains unverified.

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
python3 scripts/test-thermal-physics-ex1-page2-published.py
python3 scripts/test-thermal-physics-ex1-page3-published.py
python3 scripts/test-thermal-physics-ex1-page4-published.py
python3 scripts/test-thermal-physics-ex1-page5-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source ledger as the release record. The browser's “locally inspected” bookmark is personal, not approval. For remaining sources compare every stem, ordered choice, formula, figure and code against rendered print; check scientific answers, chapter and duplicates, and hold disputes. Do not bulk-import the queue. A passing local build or preview status does not verify public production.
