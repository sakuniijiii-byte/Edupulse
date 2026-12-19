# Properties of Matter and Fluid Mechanics — Exercises II–III source review

Source: `source-pdfs/Properties of Matter and Fluid Mechanics - Exercise (1).pdf`. Rendered PDF pp.12–19 (printed pp.287–294) were inspected, with Exercise II's full printed grid on PDF p.16 and Exercise III's on p.19. The ordered, pinned transcriptions and individual scientific checks reside in `data/pdf-properties-ex{2,3}-page*-source-review.json`; the corresponding manifests identify the chapter banks and the ten preserved source crops. This is **local publication only, not public-production verification**. Draft parser text was never promoted.

| Section | Printed cells | Published | Held | Figures |
| --- | ---: | ---: | ---: | ---: |
| Exercise II, pp.12–16 | 42 | 39 | 3 | 4 |
| Exercise III, pp.17–19 | 23 | 18 | 5 | 6 |
| Combined | 65 | 57 | 8 | 10 |

Held cells and source-key checks:

- **II Q1 (key 2)**: fixed-volume wire extension ∝ length² duplicates Exercise I Q6.
- **II Q5 (key 3)**: spray-pump continuity calculation duplicates Exercise I Q44.
- **II Q9 (key 4)**: keyed density assumes all the remaining cylinder is immersed in the upper liquid; this is not specified by the source.
- **III Q2 (key 2)**: equal-volume two-wire stretch exactly duplicates II Q15 (9F), with reordered options.
- **III Q9 (key 1)**: bubble expansion and pressure decrease duplicates II Q30.
- **III Q12 (key 3)**: keyed lake-depth 7H presumes isothermal expansion of rising bubble, without a stated thermal condition.
- **III Q19 (key 3)**: Stokes-law result 4.6 m/s for a 1 mm aluminium sphere is inconsistent with the printed laminar-flow assumption at that speed (Reynolds number ≫1).
- **III Q23 (key 3)**: capillary mass at twice the radius duplicates II Q22.

Additional source details: II Q8 carries publisher code **WE0089** but belongs to fluid pressure/power; III Q22 prints density in kg/m², a dimensional typo. Its 0.84 cm option follows the intended density of 1000 kg/m³, which is made explicit in the card and the source review. II Q39 is treated as the standard idealized weightless-wire stress result W/A; III Q17 uses the *gauge* pressure difference between tank bottom and atmosphere. III Q6's labelled graph **C**, unlike II Q29's **B**, approaches terminal speed from above after entry with nonzero initial speed. These choices and their figure crops are pinned in `scripts/test-properties-ex2-ex3-published.py`.

Together with Exercise I, this PDF has **144/173 locally published**, **29 held**, **23 preserved source figures**. Chapter routing: 32 Solids and 112 Fluids cards. The 200-draft queue remains unapproved; none of these cells were part of that queue.
