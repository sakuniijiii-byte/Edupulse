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

The extractor reads PDF text and both bitmap and vector figures, crops at 300 DPI, strips the publisher's colored watermark, maps answer-key tables, and performs conservative LaTeX normalization. `source_transcription` retains the unformatted PDF extraction. The audit checks question and key sequences, four options per question, ZIP integrity, image links, balanced math delimiters, and screens every figure with OCR. Flagged crops must be inspected/re-cropped before the audit exits successfully.

**Limitations:** PDF custom fonts and multi-line fraction layout cannot always be reconstructed exactly from embedded text. OCR can miss image text. The automated checks do not amount to a human visual comparison of every figure or a full mathematical proofread of every question; the JSON QA fields record this distinction.
