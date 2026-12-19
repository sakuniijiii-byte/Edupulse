# Physics 200-cell draft snapshot — mixed review status, NOT a Practice bank

The original batch contains **100 Wave Optics + 100 Thermal Physics** Exercise I text-layer candidates. Its displayed stems and 800 option strings remain **parser drafts, never canonical cards**. The 200 selected printed-grid cells were visually read from rendered Wave PDF p.11 and Thermal PDF p.25; the **entire Wave Exercise I printed grid Q1–120** was independently transcribed in `scripts/new-physics-200-print-keys.py`.

Wave Optics Exercise I Q1–120 was reviewed from rendered PDF pp.2–11. **105 separately transcribed canonical questions** are locally published in six source-locked banks; **15 disputed printed questions are held**: Q5/Q11/Q23/Q44/Q47/Q50/Q53/Q59/Q64/Q81/Q82/Q85/Q105/Q116/Q119. All **100 selected Wave queue rows** have a `canonical_release` link (88) or `held_source_dispute` (12). Another 17 published and 3 held Wave cells were outside the rapid selection. Queue draft strings remain unapproved, including linked rows. Q60/Q62 retain source diagrams. Wave review ledgers: `data/pdf-wave-optics-ex1-{pages2-3,page4,pages5-6,page7,pages8-9,pages10-11}-source-review.json`.

Thermal Physics Exercise I **PDF pp.2–24 Q1–245** has been separately source-reviewed against rendered print. **221 canonical cards** (98 Thermal Properties of Matter + 68 Kinetic Theory of Gases + 55 Thermodynamics) are locally published, retaining 884 ordered choices and 62 source graphics. Q33/Q90/Q91/Q104/Q113/Q123/Q203/Q213/Q239 preserve ordered graph choices; Q113/Q132, five Q193–199 P–V paths, Q200's four labeled cycles, Q201's P–V triangle, Q222's curves, Q231/Q234 process graphs, Q238's free-expansion vessel and Q240–241's shared Carnot graph retain source stem diagrams. Q180–181 retain their shared printed helium/hydrogen context. **Twenty-four source questions held**: Q14/Q41/Q42/Q43/Q48/Q68/Q70/Q94/Q111/Q125/Q141/Q154/Q155/Q158/Q160/Q166/Q174/Q175/Q216/Q217/Q218/Q221/Q224/Q232; keys, codes and reasons remain in per-page ledgers. The entire Exercise I printed key grid Q1–245 was independently read from rendered PDF p.25 and matches the text layer; printed-grid agreement alone does not approve question strings. Selected Thermal queue cells: 91 links and nine holds, **no selected rows unreviewed**; 130 releases and fifteen holds lie outside selection. Exercises II/III remain unreviewed. Ledgers: `data/pdf-thermal-physics-ex1-page{2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22}-source-review.json`, `data/pdf-thermal-physics-ex1-pages6-7-source-review.json` and `data/pdf-thermal-physics-ex1-pages23-24-source-review.json`. Printed KTG starts at Q107 and Thermodynamics at Q185.

Thermal Physics Exercise II PDF pp.26–33 Q1–71 has 63 additional locally published cards in three chapters, including ten source diagrams/tables; Q13/Q14/Q30/Q36/Q39/Q40/Q48/Q56 are held with reasons; its independent 71-answer grid and per-page ledger are described in `PHYSICS-THERMAL-PHYSICS-EX2-REVIEW.md`. The rapid 200-row queue selects Exercise I only, so all 63 releases are outside its selection.

Thermal Physics Exercise III PDF pp.34–36 Q1–23 has nineteen further source-reviewed releases and four held cells (Q5/Q7/Q9/Q10), in `data/pdf-thermal-physics-ex3-page34-source-review.json`. Its 23-key answer grid was independently read from rendered PDF p.36.

Wave Optics Exercise III pp.16–17 adds 14 source-reviewed cards; Q9 (ambiguous polarizer input) and Q12 (duplicate central fringe) are held.

Wave Optics Exercise II pp.12–15 is reviewed: thirty source-locked cards, Q19 held for unspecified interface direction.

Kinematics Exercise III pp.28–30 is reviewed: twenty cards released, five disputed cells held (Q3/Q12/Q13/Q19/Q23); two launch diagrams retained.

Kinematics Exercise II pp.23–27 is reviewed: 31 published cards and four holds (Q6/Q11/Q20/Q33); source x–t figures and ordered graphic choices are retained.

SHM Exercise III pp.15–17 is reviewed: eighteen source-locked cards, Q6 held for conflicting printed energy key, two source figures retained.

SHM Exercise II pp.11–14 is fully reviewed: 24 source-locked cards, four ordered Q1 acceleration graphs and the original circular projection, match table and x–t graph.

SHM Exercise I pp.2–10 is fully source-reviewed: 95 released, six held (Q6/Q10/Q13/Q15 unspecified phase or initial conditions; Q96/Q97 unspecified Earth-scale geometry). All source graph choices, spring figures and the shared energy graph legend are preserved.

Wave Motion Exercises II–III are fully source-reviewed: II 21/21 released; III 27/28 released with Q12 held for a double-key containing a false frequency. Exercise I pp.2–11 fully reviewed: 98 released, Q17 held for unspecified dispersion and Q80 for nonunique plucked-string modes; III Q2 retains its source snapshot.

**Local new-Physics intake: 993/2,540 published; 1,547 unpublished.** Public production remains unverified.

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
python3 scripts/test-thermal-physics-ex1-pages23-24-published.py
python3 scripts/test-thermal-physics-ex2-page26-published.py
python3 scripts/test-thermal-physics-ex2-page27-published.py
python3 scripts/test-thermal-physics-ex2-page28-published.py
python3 scripts/test-thermal-physics-ex2-page29-published.py
python3 scripts/test-thermal-physics-ex2-page30-published.py
python3 scripts/test-thermal-physics-ex2-page31-published.py
python3 scripts/test-thermal-physics-ex2-page32-published.py
python3 scripts/test-thermal-physics-ex2-page33-published.py
python3 scripts/test-thermal-physics-ex3-page34-published.py
python3 scripts/test-thermal-physics-ex3-page35-published.py
python3 scripts/test-thermal-physics-ex3-page36-published.py
python3 scripts/test-wave-optics-ex3-published.py
python3 scripts/test-wave-optics-ex2-page12-published.py
python3 scripts/test-wave-optics-ex2-page13-published.py
python3 scripts/test-wave-optics-ex2-pages14-15-published.py
python3 scripts/test-kinematics-ex3-page28-published.py
python3 scripts/test-kinematics-ex3-page29-published.py
python3 scripts/test-kinematics-ex3-page30-published.py
python3 scripts/test-kinematics-ex2-page23-published.py
python3 scripts/test-kinematics-ex2-page24-published.py
python3 scripts/test-kinematics-ex2-page25-published.py
python3 scripts/test-kinematics-ex2-pages26-27-published.py
python3 scripts/test-shm-ex3-page15-published.py
python3 scripts/test-shm-ex3-pages16-17-published.py
python3 scripts/test-shm-ex2-page11-published.py
python3 scripts/test-shm-ex2-page12-published.py
python3 scripts/test-shm-ex2-pages13-14-published.py
python3 scripts/test-shm-ex1-page2-published.py
python3 scripts/test-shm-ex1-page3-published.py
python3 scripts/test-shm-ex1-page4-published.py
python3 scripts/test-shm-ex1-page5-published.py
python3 scripts/test-shm-ex1-page6-published.py
python3 scripts/test-shm-ex1-page7-published.py
python3 scripts/test-shm-ex1-page8-published.py
python3 scripts/test-shm-ex1-pages9-10-published.py
python3 scripts/test-wave-motion-ex3-page15-published.py
python3 scripts/test-wave-motion-ex3-pages16-17-published.py
python3 scripts/test-wave-motion-ex2-page12-published.py
python3 scripts/test-wave-motion-ex2-pages13-14-published.py
python3 scripts/test-wave-motion-ex1-page2-published.py
python3 scripts/test-wave-motion-ex1-page3-published.py
python3 scripts/test-wave-motion-ex1-page4-published.py
python3 scripts/test-wave-motion-ex1-page5-published.py
python3 scripts/test-wave-motion-ex1-page6-published.py
python3 scripts/test-wave-motion-ex1-page7-published.py
python3 scripts/test-wave-motion-ex1-page8-published.py
python3 scripts/test-wave-motion-ex1-page9-published.py
python3 scripts/test-wave-motion-ex1-pages10-11-published.py
PORT=8875 .venv/bin/python scripts/serve-new-physics-200-review.py
```

The reviewer at `/` shows candidate **drafts** beside on-demand PDF page images. A linked canonical card may differ from the displayed draft; use its bank file and source ledger as the release record. The browser's “locally inspected” bookmark is personal, not approval. For remaining sources compare every stem, ordered choice, formula, figure and code against rendered print; check scientific answers, chapter and duplicates, and hold disputes. Do not bulk-import the queue. A passing local build or preview status does not verify public production.
