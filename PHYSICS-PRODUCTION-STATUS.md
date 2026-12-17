# New Physics PDF release status

## Latest public checkpoint — Work, Energy and Power through Exercise I Q25 (with held gaps)

PR [#165](https://github.com/sakuniijiii-byte/Edupulse/pull/165) merged the reviewed Work/Energy Exercise I Q9–17 and Q19–25 banks into `main` at **`1f215d4af0656fbe1113edc1ad9ad4f559f5fcb3`**. Vercel project `prj_LGsRPQe8NHPiTdhI8e13WVQ3VMTQ` deployed that exact SHA as production deployment **`dpl_DigqfSAiMFHkVs8N8xWg4obph71w`**, which reached **READY / PROMOTED** for its assigned public domain `https://edupulse.cc.cd`. The Work, Energy and Power chapter now has **52 public cards**: 29 Exercises II/III and 23 reviewed Exercise I cards (Q1–7, Q9–17, Q19–25), with **eight** complete assigned diagrams across these releases.

Two GitHub Actions runs on that same SHA and public origin succeeded:

- [Public bank/figure byte verification, run 50133561566](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50133561566): the overall site audit and all four Work/Energy release-bank gates (II/III, Q1–7, Q9–17, Q19–25) passed against `https://edupulse.cc.cd`.
- [Production browser rendering, run 50133939317](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50133939317): the all-PDF desktop/mobile sweep and the separate Work/Energy release-card sweeps passed at both viewport sizes. This run also covers the previously merged 64 Circular Motion Exercise I cards and five figures via its chapter-specific sweep.

`data/pdf-work-energy-ex1-production-checkpoint.json` records the deployment and run IDs. **Exercise I Q8, Q18 and Q26–76 (53 source cells) remain held**, not live. Across 15 incomplete new Physics PDFs, **2,592 candidate cells** still require review. The attached standalone EMI PDF repeats 143 previously published EMI keys under a section permutation and must not be republished; the attached Reproductive Health PDF is byte-identical to its existing published source. See `PHYSICS-PDF-INTAKE.md` for the source holds.

A *different* Vercel GitHub status context on PR #165 failed, while the assigned-domain production deployment above was READY / PROMOTED and the independent public-origin checks passed. The older Vercel HTTP 402 quota failure for a prior release remains a historical warning, not evidence that this SHA is absent from the public domain. These gates verify served bytes and browser rendering, **not** independent scientific proof of every printed key or a second human transcription of every choice. Any subsequent commit needs a fresh deployment-specific verification.

## Previous public checkpoint — Atoms, Nuclei and partial Circular Motion

The earlier public `https://edupulse.cc.cd` deployment **`dpl_91AX4SpgPgPMcju3SVur64LEBym5`** reached **READY / PROMOTED** for `main` SHA **`d06c34155c15e6c44f4f601e8a4b7ab6f057373a`** (PR #158): 42 Atoms, 82 Nuclei and 25 Circular Motion Exercises II/III cards, eight banks and six crops. [Live bank/figure verification, run 50104179074](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50104179074) and [production browser sweep, run 50104179542](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50104179542) passed on that exact SHA. `data/pdf-new-physics-production-checkpoint.json` preserves that earlier evidence, which must not be mistaken for the newer release.
