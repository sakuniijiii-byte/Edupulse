# Kinematics Exercise I printed p.2 — Q1–11 source review

Scope: supplied `source-pdfs/EXERCISE - KINEMATICS (1).pdf`, SHA-256 `889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93`. Exercise I Q1–11 are on **PDF p.2 / printed p.132**; the answer grid is on **PDF p.22 / printed p.152**. I compared the rendered page's left and right columns and answer grid directly with all 11 staged stems, all **44 ordered choices**, printed code markers, chapters and printed keys. The rendered p.2 panels and p.22 grid were inspected independently of the PDF text layer, which drops radical signs. In particular, source Q2 (3) prints `11 : √2 × 7`, Q8 (4) prints `v/√2`, and Q9 (4) prints `v/√2`; none may be simplified into another printed choice. Punctuation/wording and the unusual `37s` in Q10 (3) are preserved. Fractions and radicals are typeset as equivalent TeX.

| PDF Q | Code | Key | Chapter | Direct print and scientific cross-check |
| --- | --- | --- | --- | --- |
| 1 | KN0001 | 1 | Motion in a Plane | North 30 m, east 20 m, then southwest 30√2 m: 10 m west; all four compass/distance choices checked. |
| 2 | KN0002 | 3 | Motion in a Plane | Quarter-circle arc/chord is π/(2√2), approximately 11/(7√2); ratio-choice order checked. |
| 3 | KN0003 | 3 | Motion in a Plane | P traverses 3πR/2, Q traverses 2R: 3π/4; all four fraction choices and P/Q/R arrows checked. |
| 4 | KN0004 | 2 | Motion in a Straight Line | Zero displacement can occur with zero or nonzero distance; four prose choices checked. |
| 5 | KN0005 | 1 | Motion in a Straight Line | Zero distance requires zero displacement; four prose choices checked. |
| 6 | KN0006 | 1 | Motion in a Straight Line | Changed location entails both nonzero distance and displacement; four prose choices checked. |
| 7 | KN0007 | 1 | Motion in a Plane | 2 min 20 s equals seven 20-second laps: zero displacement; all R/π choices checked. |
| 8 | KN0008 | 4 | Motion in a Plane | Equal times east and north give average-velocity magnitude v/√2; all four v choices checked. |
| 9 | **KN0212** | 1 | Motion in a Plane | Equal-height projectile landing changes vertical velocity by √2v; both 45° labels, axes, arrowheads and four choices checked. Preserve the printed out-of-sequence code; it appears once in this supplied PDF. |
| 10 | KN0009 | 1 | Motion in a Straight Line | After 24 steps at x=6 m, five forward steps reach pit at t=29 s; all four time choices checked. |
| 11 | KN0010 | 2 | Motion in a Plane | One lap: 2π·10/6.28 ≈ 10 m/s average speed, zero average velocity; all four velocity/speed pairs checked. |

The printed grid's first eleven answer cells read **1,3,3,2,1,1,1,4,1,1,2**. Every one of these 11 publisher codes appears exactly once in the supplied 30-page PDF; comparison of normalized stems with existing Physics Practice banks found no duplicate for this batch. All two source illustrations are **stem** diagrams (none belongs to an answer choice). Q3's crop `[122,437,207,512]` includes the full circle, P/Q/R arrows and labels A/B/O; Q9's `[335,437,504,507]` includes both velocity arrows, x/y axes and both angle labels. The cropped PNGs were visually compared with p.2 and exclude adjacent question material. Their immutable hashes and the 11 transcribed stem/choice hashes are in the release ledger `data/pdf-kinematics-ex1-page2-source-review.json` after publication; a second approval digest is pinned in `scripts/test-kinematics-ex1-page2-published.py`.

The page mixes planar and straight-line motion: Q1–3/Q7–9/Q11 go in **Motion in a Plane**; Q4–6/Q10 in **Motion in a Straight Line**. Their chapter totals become 96 and 4 (from 89 and 0), respectively. The printed number is shown separately from its position in a combined Practice session. The desktop (1280×900) and mobile (390×844) unpublished overlay gate rendered all 11 cards per viewport, decoded both figures, verified text/order/key and correct-answer interaction with zero browser errors. The existing floating Pulse assistant can cover blank right-hand areas of lower options in a mobile screenshot, while the choice label/text remains readable; this is a pre-existing Practice UI behavior, not source content.

**Only this page's 11 cells are in scope.** Exercise I Q12–207 and all Exercise II Q1–35 / Exercise III Q1–25 remain held, not guessed or silently marked reviewed. Local publication and passing pull-request preview are not verification of public production. The intake of 2,540 candidate Physics cells remains incomplete.
