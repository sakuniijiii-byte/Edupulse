# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

The original batch contains **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. Its displayed stems and 800 option strings remain **parser drafts, never canonical cards**. The 200 selected printed-grid cells were visually read from rendered Wave PDF p.11 and Thermal PDF p.25; the **entire Wave Exercise I printed grid Q1–120** was independently transcribed in `scripts/new-physics-200-print-keys.py`.

Wave Optics Exercise I Q1–120 was reviewed from rendered PDF pp.2–11. **105 separately transcribed canonical questions** are locally published in six source-locked banks; **15 disputed printed questions are held**: Q5/Q11/Q23/Q44/Q47/Q50/Q53/Q59/Q64/Q81/Q82/Q85/Q105/Q116/Q119. All **100 selected Wave queue rows** have a `canonical_release` link (88) or `held_source_dispute` (12). Another 17 published and 3 held Wave cells were outside the rapid selection. Queue draft strings remain unapproved, including linked rows. Q60/Q62 retain source diagrams. Wave review ledgers: `data/pdf-wave-optics-ex1-{pages2-3,page4,pages5-6,page7,pages8-9,pages10-11}-source-review.json`.

Thermal Physics Exercise I **PDF pp.2–22 Q1–227** has been separately source-reviewed against rendered print. **204 canonical cards** (98 Thermal Properties of Matter + 68 Kinetic Theory of Gases + 38 Thermodynamics) are locally published, retaining 816 ordered choices and 54 source graphics. Q33/Q90/Q91/Q104/Q113/Q123/Q203/Q213 preserve ordered graph choices; Q113/Q132, five Q193–199 P–V paths, Q200's four labeled cycles, Q201's P–V triangle and Q222's two sets of curves retain source stem diagrams. Q180–181 include their shared printed helium/hydrogen context in each card. **Twenty-three source questions held**: Q14/Q41/Q42/Q43/Q48/Q68/Q70/Q94/Q111/Q125/Q141/Q154/Q155/Q158/Q160/Q166/Q174/Q175/Q216/Q217/Q218/Q221/Q224; keys, codes and reasons remain in per-page ledgers. The entire Exercise I printed key grid Q1–245 was independently read from rendered PDF p.25 and matches the text layer; this does not approve unreleased question strings. Selected Thermal queue cells: 91 links and nine holds, **no selected rows unreviewed**; 113 releases and fourteen holds lie outside selection. Q228 onward and Exercises II/III remain unreviewed. Ledgers: `data/pdf-thermal-physics-ex1-page{2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22}-source-review.json` and `data/pdf-thermal-physics-ex1-pages6-7-source-review.json`. Printed KTG starts at Q107 and Thermodynamics at Q185.

**Local new-Physics intake: 516/2,540 published; 2,024 unpublished.** Public production remains unverified.

```sh
.venv/bin/python scripts/stage-new-physics-200-review.py
python3 scripts/test-new-physics-200-review-queue.py
python3 scripts/test-thermal-physics-ex1-page12-published.py
python3 scripts/test-thermal-physics-ex1-page13-published.py
python3 scripts/test-thermal-physics-ex1-page14-published.py
python3 scripts/test-thermal-physics-ex1-page15-published.py
python3 scripts/test-thermal-physics-ex1-page16-published.py
python3 scripts/test-thermal-physics-ex1-page17-published.py
python3 scripts/test-thermal-physics-ex1-page18-published.py
python3 scripts/test-thermal-physics-ex1-page19-published.py
python3 scripts/test-thermal-physics-ex1-page20-published.py
python3 scripts/test-thermal-physics-ex1-page21-published.py
python3 scripts/test-thermal-physics-ex1-page22-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source ledger as the release record. The browser's “locally inspected” bookmark is personal, not approval. For remaining sources compare every stem, ordered choice, formula, figure and code against rendered print; check scientific answers, chapter and duplicates, and hold disputes. Do not bulk-import the queue. A passing local build or preview status does not verify public production.
