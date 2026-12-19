# Kinematics Exercise I PDF p.5 / printed p.135 — nine reviewed cards, three holds

The supplied source PDF matches intake SHA-256 `889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93`. I compared both rendered columns of PDF p.5 and answer-grid row Q31–45 on PDF p.22 with Q34–37/Q39/Q42–45 stems and all **36 ordered alternatives**. Q38, Q40 and Q41 are **held**, not Practice cards. All nine released publisher codes appear once in the source PDF; a similarity scan against previously published Physics questions found no duplicate above 0.53. This page has no question figures. Eight cards concern straight-line motion; the vector question Q45 belongs to Motion in a Plane. The source-locked approved-content digest is pinned in `scripts/test-kinematics-ex1-page5-staged.py`; per-question stem and ordered-choice hashes are in `data/pdf-kinematics-ex1-page5-source-review.json`.

| PDF Q | Marker | Printed key | Source/scientific check |
| --- | --- | --- | --- |
| 34 | KN0031 | 1 | Starting from x=0, moving solution of `v=α√x` gives `v∝t`; four proportionality/constant choices checked. |
| 35 | KN0032 | 4 | The source radical covers **x only**: `t=√x+3`, hence x=(t−3)² and velocity zero at x=0. Four position choices checked. |
| 36 | KN0033 | 3 | Second derivative of `s=3t³+7t²+5t+8` at 1 s is 32 m/s²; all four unit-bearing choices checked. |
| 37 | KN0034 | 2 | `x∝t²` gives constant acceleration; four acceleration/velocity descriptions checked. |
| 39 | KN0036 | 2 | `x=a+bt²` with b=3 cm/s² at 3 s gives 18 cm/sec; four numeric alternatives checked. |
| 42 | KN0039 | 3 | `x=9t²+8` alone has constant acceleration among the four printed functions, including negative powers. |
| 43 | KN0040 | 3 | `x=u(t−2)+a(t−2)²` has acceleration 2a; four statements checked. |
| 44 | KN0041 | 2 | Acceleration (20−10)/5=2 m/s²; 3 s before t₀, velocity 4 m/s. Four alternatives checked. |
| 45 | **KN0217** | 3 | Initial (3î+4ĵ), acceleration (0.4î+0.3ĵ): after 10 s velocity (7î+7ĵ), speed 7√2 units; four numeric/radical choices checked. |

**Held disputes:** Q38 asks for instantaneous **speed** from `x=at+bt²−ct³`; its keyed derivative `a+2bt−3ct²` can be negative, while speed needs an absolute value. Q40 prints `a=2(t−1)` from rest; integrating from 0 to 5 s gives **15 m/s (option 1)**, but the printed grid keys **option 3 (5 m/s)**. Q41 keys a quadratic as the only equation with constant finite acceleration, but its constants are explicitly arbitrary, so r=−1 removes the quadratic term; the other displayed forms also need interpretation. Q21's zero-distance ratio remains held from p.3. None of these four questions was published or silently corrected.

The unpublished overlay and locally built Practice site rendered the nine cards in their two chapters at **1280×900** and **390×844**, verified printed-number badges, exact text/order/key and correct-answer interaction with zero reported errors. No figures are attached. Source-gate and built-site byte checks are separate from public production verification. Chapter totals after this local release are **98 planar and 32 straight-line**; Exercise I Q46–207 and Exercises II/III remain unreviewed. The 2,540-question new-Physics intake is incomplete.
