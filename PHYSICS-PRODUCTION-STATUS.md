# New Physics PDF release status

The public `https://edupulse.cc.cd` Vercel deployment **`dpl_91AX4SpgPgPMcju3SVur64LEBym5`** reached **READY / PROMOTED** for `main` merge **`d06c34155c15e6c44f4f601e8a4b7ab6f057373a`** (PR #158). This includes the previously merged Atoms (42), Nuclei (82), and Circular Motion Exercises II/III (25): **149 new Physics cards, eight banks and six diagram crops**.

GitHub Actions on that exact SHA passed:

- [Live bank/figure byte verification, run 50104179074](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50104179074): the public-domain asset audit and chapter-specific Atoms, Nuclei and partial Circular Motion served-byte checks succeeded.
- [Production browser sweep, run 50104179542](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50104179542): all-PDF rendering and chapter-specific desktop/mobile runs for 42 Atoms, 82 Nuclei and 25 Circular cards succeeded.

The underlying details are recorded in `data/pdf-new-physics-production-checkpoint.json`. These checks verify deployed bytes and rendering, **not** the scientific correctness of every publisher answer or a second independent transcription of every stem and choice. This evidence applies to the deployed SHA, not to the later documentation/test-only EMI duplicate guard on `main`.

## New repository releases after the verified deployment

Circular Motion Exercise I's **64 cards and five diagram crops** have since been transcribed from PDF pp.2–9, checked against the printed key grid, and published into the merged repository under Motion in a Plane (chapter total 89). Desktop/mobile browser sweeps and local served-byte checks passed. See `PHYSICS-CIRCULAR-EX1-REVIEW.md` and `data/pdf-circular-ex1-chapter-manifest.json`. **This new release is not yet verified on public production**; the earlier SHA-specific deployment and live runs above cover only its original 25 Circular cards.

## Still not finished

A further **29 Work/Energy II/III cards and five diagrams** were source-transcribed from PDF pp.10–14 and merged into Physics / Work, Energy and Power. Twenty-three Exercise I cards (Q1–7, Q9–17 and Q19–25) and three complete source diagrams have since been locally published (chapter total **52**); Q8, Q18 and Q26–76 (53 questions) remain held. Source, keys, crops and desktop/mobile browser checkpoints are in `PHYSICS-WORK-ENERGY-REVIEW.md`, `PHYSICS-WORK-ENERGY-EX1-FIRST-PAGE-REVIEW.md`, `PHYSICS-WORK-ENERGY-EX1-NEXT-PAGE-REVIEW.md` and `PHYSICS-WORK-ENERGY-EX1-KINETIC-REVIEW.md`. These newer releases lack public production verification. Vercel rejected a production deployment request for the 29-card release with HTTP 402 `api-deployments-free-per-day`; do not treat a merged commit as a live site.

**2,592 candidate question cells across 15 incomplete new Physics source PDFs are not published.** Mixed-chapter sources, formulas, ordered alternatives, printed-key exceptions, diagrams and duplicate checks still require page-by-page review. The standalone EMI attachment's 143 keys match existing EMI banks under an Exercise II/III permutation and must **not** be republished. The attached Reproductive Health PDF is byte-identical to its already-published source. `PHYSICS-PDF-INTAKE.md` lists the remaining sources and exact holds.

Do not describe those 2,708 text-layer candidate cells as reviewed or live. A complete release requires source-page review, corrected choices and figures, both viewport sweeps, and production served-byte verification per approved chapter.
