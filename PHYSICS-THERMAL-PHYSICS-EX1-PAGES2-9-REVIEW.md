# Thermal Physics · Exercise I · PDF pp.2–9 (printed pp.74–81)

Source: `source-pdfs/EXERCISE- THERMAL PHYSICS (1).pdf` (SHA-256 `74b4838bd859d1dc34f0c4f7d567457a823bb0bb1f8aa8b61805c20682a5e4f9`). Printed keys independently read from rendered answer grid PDF p.25 via `scripts/new-physics-200-print-keys.py`. This review transcribes the rendered question pages, not the 200-row lossy draft queue.

| PDF p. | Printed Qs | Published | Held | Chapter | Figures |
|---|---|---:|---|---|---|
| 2 | Q1–8 | 8 | — | Thermal Properties of Matter | Q3 graph; Q4 axes; Q8 four solids |
| 3 | Q9–18 | 9 | Q14 | Thermal Properties of Matter | Q9 frame and rod; Q12 source table |
| 4 | Q19–28 | 10 | — | Thermal Properties of Matter | Q25 slope DE; Q26 125°C vaporization plateau |
| 5 | Q29–36 | 8 | — | Thermal Properties of Matter | Q29 matching table/graph; Q33 four ordered graph choices |
| 6 | Q37–46 | 7 | Q41/Q42/Q43 | Thermal Properties of Matter | Q37 composite bar; Q38 four-layer slab; Q39 three-rod junction |
| 7 | Q47–57 | 10 | Q48 | Thermal Properties of Matter | Formula choices and two-wall interface |
| 8 | Q58–68 | 10 | Q68 | Thermal Properties of Matter | Convection, radiation and emissivity |
| 9 | Q69–80 | 11 | Q70 | Thermal Properties of Matter | Stefan and Kirchhoff laws |

Printed publisher codes are nonsequential: Q6 is **HT0293**, Q10 is HT0011, Q12 is HT0014, Q18 is HT0020, Q22 is HT0025, Q33 is **HT0311**; each released question retains its own printed code and order. Source-reviewed cells and stem/choice hashes are in `data/pdf-thermal-physics-ex1-page{2,3,4,5}-source-review.json` and `data/pdf-thermal-physics-ex1-pages6-7-source-review.json`, plus `data/pdf-thermal-physics-ex1-page{8,9}-source-review.json`; diagram PNG hashes and original PDF crop coordinates are locked by the one-shot publishers and guards. The calorimetry, conduction and radiation questions Q15–80 also belong to Thermal Properties of Matter, not Thermodynamics.

**Hold Q14:** The bar rests on a *smooth* horizontal floor and is heated through 20°C with α=5×10⁻⁵/°C. The printed question asks for "longitudinal strain developed" and the printed key selects **(3) Zero**. Free thermal strain is ΔL/L=αΔT=10⁻³, **(1)**, whereas zero describes mechanically constrained/elastic strain (there is no restraint). With no qualifier in the stem, both readings exist. Do not silently overwrite the printed key or publish a corrected answer without an explicit source decision. The held Q14 remains out of the live bank; its dispute is recorded in the p.3 ledger and in the selected rapid-queue row.

**Additional holds on pp.6–7:** Q41 does not specify that the rods have the same thermal conductivity, so radius and length alone cannot determine which conducts most. Q42 asks whether gravity is required for convection without limiting the term to *natural* convection; forced convection works in microgravity. Q43 attributes heating of all atmospheric layers to convection, although stratospheric UV absorption is radiative heating. Q48 asserts a steady-state body must have spatially *different* temperatures, although thermal equilibrium is also a steady state. Their printed keys, publisher codes and source-page references remain in the pp.6–7 review ledger; none is a live card.

**Hold Q68:** The printed key selects "Only utensil will shine" for a hot black utensil with white carving. A white surface has lower emissivity but is not a non-emitter; at sufficiently high temperature both surfaces may glow visibly. Because the question gives no temperature or visibility threshold, the absolute exclusion of the carving is not justified. Retain the printed key in the hold ledger, not the live bank.

**Hold Q70:** The source asserts that skin color alone determines experiencing both more heat and more cold. Thermal comfort depends on multiple unspecified physiological and environmental factors; the printed choice is not a defensible scientific conclusion. Its code and printed key remain in the held ledger, not a Practice card.

**Release boundary:** 73 canonical cards (292 ordered choices) and fifteen figures/graphic options are **locally published**, but public production is **unverified**. Q81 onward on later pages, plus Exercises II/III, remain unreviewed. The queue has 59 selected Thermal canonical links, seven selected Thermal holds and 34 selected Thermal unreviewed drafts; fourteen additional released Thermal cards are outside the rapid queue. The overall new-Physics tally is **385/2,540 locally published; 2,155 unpublished**. PR #178's `idk-eefd` Vercel check failed on an earlier Wave commit; the connected account exposes only the different `idk-b232` team, so that failure's logs cannot be inspected with this connection. At the preceding 5515a6c commit both GitHub PDF-count CI and its `idk-b232` Vercel preview check passed; this release requires its own checks and does not verify public production.
