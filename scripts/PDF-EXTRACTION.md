# Exercise PDF extraction

Inputs: the 19 attached Allen exercise PDFs (not committed). Place them in one directory with their original filenames. The output is 57 exercise JSON files in `data/` and non-empty, flat figure ZIPs in `images/`. Question numbering restarts per exercise, so each exercise gets a separate ZIP. The full per-image OCR record is `data/pdf-figure-ocr-audit.json` and the summary is `data/pdf-extraction-qa-report.json`.

```sh
python -m venv .venv
.venv/bin/pip install pymupdf pillow rapidocr-onnxruntime
# On headless Linux, replace OpenCV's GUI wheel if libGL.so.1 is unavailable:
.venv/bin/pip uninstall -y opencv-python
.venv/bin/pip install opencv-python-headless
.venv/bin/python scripts/extract-exercise-pdfs.py /path/to/pdf-directory
OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/audit-exercise-figures.py
```

The extractor reads PDF text and both bitmap and vector figures, crops at 300 DPI, strips the publisher's colored watermark, maps answer-key tables, and performs conservative LaTeX normalization. `source_transcription` retains the unformatted PDF extraction. Multi-baseline expressions and selected missing vector diagrams were corrected against the printed pages with explicit source-specific overrides in the extractor. `option_figures` maps visual answer choices A–D to filenames in the exercise ZIP; a blank option is permitted only when this mapping supplies an image. The audit checks question and key sequences, choice/figure mappings, ZIP integrity, balanced math delimiters, and screens every figure with OCR. Flagged crops must be inspected/re-cropped before the audit exits successfully.

**Publication and verification:** Run `.venv/bin/python scripts/publish-pdf-exercises.py` to build 57 browser-schema banks, `data/pdf-site-manifest.json`, and 782 directly served PNGs in `images/pdf-figures/`. The manifest maps the 19 PDFs to 17 site chapters. With `node server.mjs` serving port 4173, run `.venv/bin/python scripts/audit-pdf-site.py --base-url http://127.0.0.1:4173` to compare every published bank to its source JSON and every served PNG to its ZIP bytes. `node scripts/test-pdf-site-loader.mjs` checks the actual page loader and normalizer with complete and stale GitHub listings; `node scripts/test-pdf-practice.mjs` checks both application copies' option-image markup and accepted-answer helpers. Exam-year footers and dangling next-question markers are removed from displayed choices while remaining available in `source_transcription`. OCR results are reused only for identical figure SHA-256 bytes. Three duplicate-choice pairs (kinetics ex3 Q25, coordination ex1 Q20, p-block ex1 Q18) are printed identically in the source PDFs and are deliberately retained.

**Verification boundary:** The latest structural audit covers 57 exercise JSONs, 2,642 questions and 782 figures. Zero unresolved OCR flags do **not** certify figure purity or mathematical fidelity: OCR can miss image text, and PDF custom fonts, superscripts, multi-line fractions and reaction layout may still be transcribed incorrectly. Selected complex choices and diagram crops were compared against PDF pages; a page-by-page mathematical proofread of all questions and a source comparison of **every** crop have not been completed. The two corresponding QA flags in `data/pdf-extraction-qa-report.json` must remain `false` until those reviews are actually done. Local served-asset checks do not establish deployment to edupulse.cc.cd.
