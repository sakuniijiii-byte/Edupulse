# New Physics PDF release status

The public `https://edupulse.cc.cd` Vercel deployment **`dpl_91AX4SpgPgPMcju3SVur64LEBym5`** reached **READY / PROMOTED** for `main` merge **`d06c34155c15e6c44f4f601e8a4b7ab6f057373a`** (PR #158). This includes the previously merged Atoms (42), Nuclei (82), and Circular Motion Exercises II/III (25): **149 new Physics cards, eight banks and six diagram crops**.

GitHub Actions on that exact SHA passed:

- [Live bank/figure byte verification, run 50104179074](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50104179074): the public-domain asset audit and chapter-specific Atoms, Nuclei and partial Circular Motion served-byte checks succeeded.
- [Production browser sweep, run 50104179542](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50104179542): all-PDF rendering and chapter-specific desktop/mobile runs for 42 Atoms, 82 Nuclei and 25 Circular cards succeeded.

The underlying details are recorded in `data/pdf-new-physics-production-checkpoint.json`. These checks verify deployed bytes and rendering, **not** the scientific correctness of every publisher answer or a second independent transcription of every stem and choice. This evidence applies to the deployed SHA, not to the later documentation/test-only EMI duplicate guard on `main`.

## Still not finished

**2,708 candidate question cells across 16 incomplete new Physics source PDFs are not published.** This includes 64 held questions from Circular Motion Exercise I. Mixed-chapter sources, formulas, ordered alternatives, printed-key exceptions, diagrams and duplicate checks still require page-by-page review. The standalone EMI attachment's 143 keys match existing EMI banks under an Exercise II/III permutation and must **not** be republished. The attached Reproductive Health PDF is byte-identical to its already-published source. `PHYSICS-PDF-INTAKE.md` lists the remaining sources and exact holds.

Do not describe those 2,708 text-layer candidate cells as reviewed or live. A complete release requires source-page review, corrected choices and figures, both viewport sweeps, and production served-byte verification per approved chapter.
