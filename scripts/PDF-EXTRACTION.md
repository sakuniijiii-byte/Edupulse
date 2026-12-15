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

**Verification boundary:** The latest automated run covers 57 exercise JSONs, 2,642 questions and 715 figures in 29 ZIPs. Its zero unresolved OCR flags do **not** certify figure purity or mathematical fidelity: OCR can miss image text, and PDF custom fonts, superscripts, multi-line fractions and reaction layout may still be transcribed incorrectly. Some selected complex choices and diagram crops were compared against PDF pages; a page-by-page mathematical proofread of all questions and a source comparison of **every** crop have not been completed. The two corresponding QA flags in `data/pdf-extraction-qa-report.json` must remain `false` until those reviews are actually done.
