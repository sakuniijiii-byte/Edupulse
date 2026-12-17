# Chemistry Biomolecules — source review and release checklist

**Status: 98/98 source-reviewed questions locally published to three Practice banks; production NOT YET VERIFIED.** The original attachment is Git-ignored at `source-pdfs/EXERCISE- BIOMOLECULES (2).pdf` and was not committed. The raw candidate extraction under `.cache/pdf-drafts/chemistry-biomolecules/` is **not** the publication source; the committed question-by-question source review is `data/pdf-biomolecules-source-review.json`.

- Original SHA-256: `d9b70c944fe54d9a345bd680f047882b3173f08f73dbe7c1ee2e5bfa14ec451a`.
- 11 pages: PDF p.1 cover; Exercise I Q1–45 on pp.2–5 (printed 181–184); Exercise II Q1–20 on pp.6–7 (printed 185–186); Exercise III Q1–33 on pp.8–11 (printed 187–190). Printed page = PDF page + 179. Printed answer grids: PDF pp.5, 7, 11.
- Independently read **98 printed key cells** from those three rendered grids; all match the parsed draft and reviewed final records (`scripts/test-biomolecules-source-keys.py`). Publisher keys, question wording and genuine printed mistakes are retained rather than scientifically rewritten.
- The automated draft had 98 contiguous IDs but only seven unverified figure candidates (1/6/0), not the correct student-visible image inventory. The reviewed chapter contains **10** independently slotted 300-DPI PNG panels: two stems and eight answer choices. Every final bank reference and crop hash is checked against the source ledger by `scripts/test-biomolecules-published.py`.

## Confirmed automated extraction mistakes and prevention

These are defects in the unpublished **draft**, not allegations of PDF publisher errors. The source ledger documents the question-level repairs; this is the identifiable repair inventory, not a claim that undocumented historical mistakes are known.

| PDF / question | Confirmed failure and source-backed repair | Gate for later PDFs |
| --- | --- | --- |
| p.2, I Q5 | Text extraction flattened four different peptide bond diagrams into meaningless atom fragments; all four whole diagrams were separately cropped and assigned A–D. | Compare each image-only choice *visually* with the printed choice; never rely on nonempty OCR fragments or a four-slot count. |
| p.2, I Q13 | Lysine's NH₂ group was displaced, and the lone candidate figure was assigned to option A instead of the stem. Replaced by a complete stem structure and faithful text choices. | Record exact stem/choice slot and inspect the final card, not only the crop inventory. |
| p.2, I Q11; p.3, I Q27; p.6, II Q8; p.10, III Q31 | Stray text-layer slash inserted into option or stem text. Removed only after checking the rendered print. | Compare OCR artifacts and page furniture with the actual printed glyphs before cleaning. |
| p.3, I Q19 | A printed `(3` without a closing parenthesis caused the parser to absorb all four answers into the stem. Restored four distinct options and kept the printed key D. | Check every question for four *printed* choices; do not silently drop a malformed-marker question. |
| p.6, II Q1 | Four Fischer-projection choices were interleaved and fragmented across six raw candidate crops; final four complete structures are each assigned to their own option. | Compare whole visual panels and A–D order, including stereochemical OH placement, individually. |
| p.7, II Q11–13 and Q16–19 | Year/section heading markers `( )` leaked into student-facing question text. Q19 also misread `1'` as lowercase `l'`. Repaired after page comparison. | Visually inspect headings and prime marks around page/column boundaries; keep original raw transcription in the ledger. |
| p.3, I Q20; p.7, II Q16; p.10, III Q32; p.8, III Q2 | Flattened vitamin-B subscripts and optical rotation $[\alpha]_D$ notation. Restored the printed raised/lowered glyphs and parsed them using bundled KaTeX. | Proofread every chemical index, subscript and mathematical symbol at readable zoom; test real browser rendering. |
| p.9, III Q20 | The proteins → polypeptides → amino acids two-enzyme sequence was scrambled into a single line. Replaced by a whole, stem-assigned reaction panel. | Review vector arrows, above-arrow enzyme labels and complete reaction extent as one source panel. |

The general mistake ledger and reusable master prompt remain `PDF-Mistakes-and-Prevention.md` and `Enhanced PDF Extraction & Figure Cropping Master Prompt.md`. The mandatory separate local chapter-preview gate is also in `AGENTS.md`.

## Separate verification states

1. **Source review:** 98 IDs (45/20/33), four choices each, 98 independent printed keys; source hash pinned. Ten final crop PNGs have recorded source-page rectangles and SHA-256s. Source review script can regenerate the ledger from the ignored original and ignored draft with `.venv/bin/python scripts/generate-biomolecules-source-review.py --check`.
2. **Unpublished separate Practice overlay:** the real application loaded/normalized/rendered all 98 at **1280×900 and 390×844**, decoded all ten images at each width and found no content/key/choice assignment/math-render/measured-overflow errors. Representative cards (I Q5/Q13, II Q1, III Q20) were inspected in `.cache/biomolecules-preview/`. This overlay did not alter public banks.
3. **Local published build:** repeated the desktop/mobile 98-card/ten-image pass against the actual local published files; the catalog has 163 banks, 78 chapter counts, Chemistry Biomolecules **98**. All **15 locally served** Biomolecules files byte-matched. Twenty-seven math expressions parsed under the bundled KaTeX. Existing Hydrocarbons banks/236 panels and legacy 19-source banks/686 panels remained intact: 218 Python PDF fixtures passed, and all 2,642 prior PDF questions rendered at both widths (5,284 renders, zero issues). `npm run build`/`node scripts/build-web.mjs` copied the new banks/figures.
4. **Production is separate and pending.** After merging and deployment, run `scripts/test-biomolecules-published.py --base-url https://edupulse.cc.cd` on the deployed commit and the desktop/mobile production browser workflow. The checked-in chapter manifest has `production_verified: false` by design; a build artifact cannot attest to a future deployment. Do not call it live solely from local checks or a PR preview.

The pre-existing `data/pdf-site-manifest.json` and `data/pdf-site-audit.json` retain their explicit **19-source legacy scope**; Biomolecules and Hydrocarbons have independent source ledgers, chapter manifests, byte audits and browser audits. The legacy publisher is guarded to preserve both reviewed chapters' figure files.
