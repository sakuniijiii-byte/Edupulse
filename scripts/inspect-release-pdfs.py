#!/usr/bin/env python3
"""Extract ordered embedded text and a small offline OCR sample from release PDFs.

Run in GitHub Actions, where GitHub release assets are reachable. Inputs and all
outputs are local to that runner. The output artifact is a DRAFT for manual
source review, not a Practice bank or a verified transcription.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pymupdf


def ranges(numbers):
    result = []
    for n in numbers:
        if result and n == result[-1][-1] + 1:
            result[-1][-1] = n
        else:
            result.append([n, n])
    return [f'{start}-{end}' if start != end else str(start) for start, end in result]


def inspect(pdf_path, output, sample_ocr, full_ocr):
    with pdf_path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    label = pdf_path.stem.replace(' ', '_')
    missing = []
    output_file = output / f'{label}.embedded-text.txt'
    with pymupdf.open(pdf_path) as pdf, output_file.open('w', encoding='utf-8') as text_out:
        if pdf.needs_pass:
            raise ValueError(f'encrypted PDF: {pdf_path.name}')
        if not pdf.is_pdf or not len(pdf):
            raise ValueError(f'not a readable PDF: {pdf_path.name}')
        pages = len(pdf)
        for number, page in enumerate(pdf, 1):
            text = page.get_text(sort=True).strip()
            if not text:
                missing.append(number)
                text = '[NO EMBEDDED TEXT: OCR REQUIRED]'
            text_out.write(f'=== Source PDF page {number} ===\n{text}\n\n')
    record = {'file': pdf_path.name, 'source_bytes': pdf_path.stat().st_size,
              'source_sha256': digest, 'pages': pages,
              'pages_with_embedded_text': pages - len(missing),
              'pages_without_embedded_text': len(missing),
              'pages_requiring_ocr_ranges': ranges(missing),
              'embedded_text_file': output_file.name}
    if missing and (sample_ocr or full_ocr):
        selected = missing if full_ocr else missing[:2]
        kind = 'full' if full_ocr else 'sample'
        ocr_out = output / f'{label}.ocr-{kind}'
        spec = 'all' if len(selected) == pages else ','.join(ranges(selected))
        command = [sys.executable, str(Path(__file__).with_name('ocr-scanned-pdf.py')),
                   str(pdf_path), '--pages', spec,
                   '--columns', '2', '--dpi', '200', '--output-dir', str(ocr_out)]
        subprocess.run(command, check=True, timeout=10800 if full_ocr else 360)
        record[f'ocr_{kind}_pages'] = len(selected) if full_ocr else selected
        record[f'ocr_{kind}_text_file'] = str(ocr_out.relative_to(output) / 'document.txt')
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdfs', nargs='+', type=Path)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--no-ocr-sample', action='store_true')
    parser.add_argument('--full-ocr-missing', action='store_true',
                        help='OCR every page without an embedded text layer (unreviewed draft)')
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = {'status': 'unreviewed extraction draft',
              'note': 'Text extraction/OCR can lose two-column order, equations, figures, and keys. Compare with rendered PDF pages.',
              'files': []}
    for pdf in args.pdfs:
        report['files'].append(inspect(pdf, args.output_dir, not args.no_ocr_sample,
                                       args.full_ocr_missing))
    (args.output_dir / 'report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
