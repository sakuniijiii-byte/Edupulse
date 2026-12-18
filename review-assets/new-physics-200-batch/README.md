# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

The original batch contains **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. Its displayed stems and 800 option strings remain **parser drafts, never canonical cards**. The 200 selected printed-grid cells were visually read from rendered Wave PDF p.11 and Thermal PDF p.25; the **entire Wave Exercise I printed grid Q1–120** was independently transcribed in `scripts/new-physics-200-print-keys.py`.

Wave Optics Exercise I Q1–120 was reviewed from rendered PDF pp.2–11. **105 separately transcribed canonical questions** are locally published in six source-locked banks; **15 disputed printed questions are held**: Q5/Q11/Q23/Q44/Q47/Q50/Q53/Q59/Q64/Q81/Q82/Q85/Q105/Q116/Q119. All **100 selected Wave queue rows** have a `canonical_release` link (88) or `held_source_dispute` (12). Another 17 published and 3 held Wave cells were outside the rapid selection. Queue draft strings remain unapproved, including linked rows. Q60/Q62 retain source diagrams. Wave review ledgers: `data/pdf-wave-optics-ex1-{pages2-3,page4,pages5-6,page7,pages8-9,pages10-11}-source-review.json`.

Thermal Physics Exercise I **PDF pp.2–17 Q1–177** has been separately source-reviewed against rendered print. **159 canonical cards** (98 Thermal Properties of Matter + 61 Kinetic Theory of Gases) are locally published, retaining 636 ordered choices and 38 source graphics. Q33/Q90/Q91/Q104/Q113/Q123 preserve ordered graph choices; Q113 and Q132 retain source stem diagrams. **Eighteen source questions held**: Q14/Q41/Q42/Q43/Q48/Q68/Q70/Q94/Q111/Q125/Q141/Q154/Q155/Q158/Q160 plus Q166 (unqualified energy density), Q174 (unqualified heat-capacity temperature independence), Q175 (process-dependent specific heat). Printed keys, codes and reasons remain in per-page ledgers. The entire Exercise I printed key grid Q1–245 was independently read from rendered PDF p.25 and matches the text layer; this does not approve unreleased question strings. Selected Thermal queue cells: 91 links and nine holds, **no selected rows unreviewed**; 68 releases and nine holds lie outside selection. Q178 onward and Exercises II/III remain unreviewed. Ledgers: `data/pdf-thermal-physics-ex1-page{2,3,4,5,8,9,10,11,12,13,14,15,16,17}-source-review.json` and `data/pdf-thermal-physics-ex1-pages6-7-source-review.json`. The printed KTG/gas-laws heading starts at Q107.

**Local new-Physics intake: 471/2,540 published; 2,069 unpublished.** Public production remains unverified.

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
python3 scripts/test-thermal-physics-ex1-page12-published.py
python3 scripts/test-thermal-physics-ex1-page13-published.py
python3 scripts/test-thermal-physics-ex1-page14-published.py
python3 scripts/test-thermal-physics-ex1-page15-published.py
python3 scripts/test-thermal-physics-ex1-page16-published.py
python3 scripts/test-thermal-physics-ex1-page17-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source ledger as the release record. The browser's “locally inspected” bookmark is personal, not approval. For remaining sources compare every stem, ordered choice, formula, figure and code against rendered print; check scientific answers, chapter and duplicates, and hold disputes. Do not bulk-import the queue. A passing local build or preview status does not verify public production.
