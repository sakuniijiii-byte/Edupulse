# Offline OCR for scanned PDFs

Installed in the repository's ignored `.venv`: **RapidOCR 3.10.1** using bundled **PP-OCRv6 small** detection/recognition ONNX models and **ONNX Runtime 1.24.4**. Unlike a cloud API, it can run entirely locally; the installer downloads packages from PyPI, and the wheel includes its OCR models. PyMuPDF renders each page before OCR, so image-only and mixed PDFs both work. The OCR CLI checks that the bundled models exist before running.

To reinstall in a new workspace:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-ocr.txt
```

Use it:

```bash
.venv/bin/python scripts/ocr-scanned-pdf.py 'source-pdfs/scan.pdf' --pages 1-3 --columns 2
.venv/bin/python scripts/ocr-scanned-pdf.py 'source-pdfs/scan.pdf' --pages all --dpi 300 --output-dir .cache/ocr/my-scan
```

`--columns 2` processes the left half of a two-column page before the right half. The default is one full-page region. `--pages` takes 1-based numbers/ranges; DPI may be 150–400 (default 250). Output defaults to `.cache/ocr/<PDF stem>/`, which is ignored by Git. Each selected page gets `page-NNN.txt` and `page-NNN.json`; `document.txt` concatenates the text; `metadata.json` records the input PDF SHA-256 and OCR settings. JSON retains per-line confidence, reading-region number and pixel coordinates so you can compare uncertain text with the rendered page.

**Smoke test:** an image-only PDF was made from a rendered EMW question page (`page.get_text()` returned no text). The CLI extracted 85 text lines from it at 250 DPI, including “Greenhouse effect” and “ANSWER KEY”. This tests that the local models run; it is **not** a proof of complete or correct transcription.

**Review boundary:** OCR can confidently misread mathematical signs, radicals, subscripts, answer-grid alignment, two-column reading order and diagrams. Even a high confidence score does **not** certify a scientific answer. For born-digital PDFs, prefer PyMuPDF's embedded text plus the rendered page. For scanned questions, inspect the page image and every ordered alternative/key before publishing. This CLI creates OCR drafts only; it never writes Practice banks.
