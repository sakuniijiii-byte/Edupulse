# Large-PDF intake (chat attachments cap at 10 MB/file)

## Reliable browser-only option (no temporary sandbox required)

Open `/pdf-split.html` on the deployed EduPulse site. Choose a PDF and click **Split PDF on this device**. Download each numbered PDF part (each at most 9,000,000 bytes) and attach them here in chat in page order. The PDF is **never uploaded to the site**; splitting happens in the browser, and the assistant extracts/OCRs the resulting attachments after they are sent. Download and optionally attach the SHA-256 manifest as well. If a single page is over the cap, ask for another transfer method; page-boundary splitting alone cannot fix it. Mobile browsers can run out of memory on large files; try a desktop for documents above 80 MiB.

## Temporary direct-to-workspace upload (only while the live sandbox exists)

This route can receive the entire PDF without downloading/reattaching parts, but **sandbox preview links can expire and show “sandbox not found” even when the code still exists**. Do not treat an old preview URL as a permanent upload address. Start the temporary PDF upload form in the currently running sandbox:

```bash
.venv/bin/python scripts/pdf-inbox-server.py --port 8889
```

Open the **PDF Inbox** live preview, choose/drop a PDF (up to 500 MiB), and click **Upload PDF**. The browser sends it to this sandbox as sequential **4 MiB chunks**, rather than one large chat attachment. The form displays a random **upload ID**. Tell the assistant that ID in chat; the full PDF will be at ignored `.cache/pdf-inbox/<ID>.pdf`, with a `<ID>.json` receipt including SHA-256, page count and count of pages with embedded text. Nothing is placed in the public web build or published as Practice material by uploading it. The temporary preview URL is not an authenticated private vault: avoid confidential documents and don't share the link.

If parts under 10 MB are needed to attach elsewhere, split *by whole pages* after upload:

```bash
.venv/bin/python scripts/split-pdf-under-limit.py .cache/pdf-inbox/<ID>.pdf
```

Parts default to at most **9,000,000 bytes** (below 10 MB, regardless of MB/MiB interpretation). `manifest.json` pins original and part SHA-256s and page ranges; `embedded-text.txt` extracts an existing text layer. If a *single page* is already over the cap, the splitter stops rather than silently rasterizing or omitting it. The original complete PDF is still available in the inbox for processing.

For image-only/scanned pages, use the offline OCR engine installed via `requirements-ocr.txt`:

```bash
.venv/bin/python scripts/ocr-scanned-pdf.py .cache/pdf-inbox/<ID>.pdf --columns 2
```

OCR produces **draft** text and confidence/box JSON in ignored `.cache/ocr/`; check all equations, diagrams and printed keys against the rendered pages. OCR outputs and PDF uploads are ignored by Git and should not be committed. See `OCR-SCANNED-PDFS.md` for OCR options.
