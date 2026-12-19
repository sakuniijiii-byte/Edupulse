# Electromagnetic Waves — six-page new attachment, local source-reviewed release

The newly attached `EECTROMAGNETICS WAVES (EMW).pdf` is a **different PDF** from the misleadingly named older `Electromagnetic Induction and EM Waves - Exercise (1).pdf` (which is EMI only and duplicates 143 legacy EMI cards). The new six-page document is headed **Electromagnetic Waves**, with 20/24/4 numbered cells in Exercises I/II/III. Its source SHA-256 is `802ce12eaeb596335a52dda1afc2d64ca02c22f5e0ca2a814d3a6195960784db`. It contains no printed publisher-code markers; provenance is its immutable hash, printed exercise and number, PDF page and three answer-grid pages (2, 5, 6).

The rendered pages, four ordered alternatives, equations and printed answer grids were inspected. **41/48 cells have unique locally published Practice cards**, across three new banks in **Physics / Electromagnetic Waves**; **7/48 remain numbered scientific/source holds**. Source tables for Exercise II Q22 and Exercise III Q2/Q4 are preserved as three direct, SHA-pinned PDF crops. Exercise III Q1 has identical printed distractors 1 and 4, but its keyed option 2 is different, so no alternatives were reordered or invented. The 110 inline math expressions parse with the bundled KaTeX.

| Exercise | Source cells | Local cards | Numbered holds | Question PDF pages | Key PDF page |
| --- | ---: | ---: | ---: | --- | ---: |
| I | 20 | 16 | 4 | 1–2 | 2 |
| II | 24 | 21 | 3 | 3–5 | 5 |
| III | 4 | 4 | 0 | 6 | 6 |
| **Total** | **48** | **41** | **7** | **1–6** | |

## Holds — never publish these as printed single-answer cards

- **I Q10 (PDF p.1, key 3):** ozone *absorbs* harmful UV, it does not reflect UV as the keyed choice says.
- **I Q13 (p.1, key 1):** ordinary AM frequencies satisfy **both** “less than 30 MHz” (1) and “more than 20,000 Hz” (4).
- **I Q15 (p.1, key 3):** microwaves are used for telecommunications, but so is infrared (optical fibre), and visible light can be used for optical links. The unrestricted wording is not unique.
- **I Q20 (p.2, key 3):** equality of conduction and displacement currents depends on the circuit, where measured and whether DC is transient or steady; the source supplies none of these qualifiers.
- **II Q7 (p.3, key 2):** microwave-oven heating at ordinary frequencies is dielectric loss, not necessarily matching a molecular water resonance as the keyed choice states.
- **II Q8 (p.3, key 2):** a 15 keV photon can be an X-ray or a low-energy gamma ray; its production mechanism, needed to distinguish the two, is unstated.
- **II Q11 (p.4, key 3):** a series RC is specified across AC, but “when the capacitor is 50% charged” does not define a steady-AC phase or a reference full charge. Key 3 is the sinusoidal peak only after discarding that qualifier.

`data/pdf-electromagnetic-waves-emw-source-review.json` records each printed key, page, card digest and substantive hold. `data/pdf-emw-chapter-manifest.json` pins three bank paths and three source tables. `scripts/test-emw-published.py` reconciles all 48 identities, checks the SHA-pinned banks/figures and optionally the ignored source PDF; `scripts/test-emw-math.mjs` checks KaTeX. The older 19-PDF intake **remains** 2,857 nonduplicate cells = 2,606 cards + 251 holds. Including this *additional* source gives **2,905 distinct cells = 2,647 local cards + 258 numbered holds**, with no new duplicate EMI cards. The 200-cell rapid parser queue remains separately unapproved; its snapshot counts exclude this additional EMW source. **Public production of these new EMW cards is not verified.** The older 19-PDF local web audit totals (2,642 legacy-site questions, 686 figures) are a separate scope, not the EMW Practice count.
