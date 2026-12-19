#!/usr/bin/env python3
"""Split a local PDF at page boundaries into parts smaller than a chosen upload cap.

Default cap is 9,000,000 bytes (<10 MB/file). Preserve PDF pages; never discard
or rasterize content. Image-only pages have no embedded text and need OCR.
"""
import argparse
import hashlib
import json
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path, help='input PDF (including .cache/pdf-inbox/<upload ID>.pdf)')
    parser.add_argument('--max-bytes', type=int, default=9_000_000,
                        help='max bytes per PDF part; default 9,000,000 (<10 MB)')
    parser.add_argument('--output-dir', type=Path, help='default .cache/pdf-split/<source name>/')
    parser.add_argument('--no-text', action='store_true', help='skip extracting embedded PDF text')
    args = parser.parse_args()
    if not args.pdf.is_file() or args.pdf.suffix.lower() != '.pdf':
        parser.error('provide an existing PDF')
    if args.max_bytes < 100_000:
        parser.error('max-bytes must be at least 100,000')
    out = args.output_dir or ROOT / '.cache' / 'pdf-split' / args.pdf.stem
    out.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(args.pdf) as source:
        if source.needs_pass:
            parser.error('encrypted PDF: provide an unlocked copy')
        if not source.is_pdf or not len(source):
            parser.error('input has no PDF pages')
        for stale in out.glob('part-*.pdf'):
            parser.error(f'output contains previous parts ({stale.name}); choose a fresh output directory')
        parts = []
        current = pymupdf.open()
        start = 1
        previous_bytes = None
        extracted = []
        def write_part(raw, first, last):
            filename = f'part-{len(parts)+1:03}-pages-{first:04}-{last:04}.pdf'
            (out / filename).write_bytes(raw)
            parts.append({'file': filename, 'first_page': first, 'last_page': last,
                          'bytes': len(raw), 'sha256': sha(raw)})
            print(f'{filename}: {len(raw):,} bytes')

        def oversized_page(number):
            # A later oversized page must not leave a misleading partial split.
            for part in parts:
                (out / part['file']).unlink(missing_ok=True)
            current.close()
            parser.error(f'page {number} alone exceeds {args.max_bytes:,} bytes; '
                         'it cannot be split at a page boundary without recompression')
        for number, page in enumerate(source, 1):
            if not args.no_text:
                extracted.append(f'=== Source PDF page {number} ===\n{page.get_text(sort=True)}')
            current.insert_pdf(source, from_page=number-1, to_page=number-1)
            raw = current.tobytes(garbage=4, deflate=True)
            if len(raw) > args.max_bytes:
                if previous_bytes is None:
                    oversized_page(number)
                write_part(previous_bytes, start, number-1)
                current.close()
                current = pymupdf.open()
                current.insert_pdf(source, from_page=number-1, to_page=number-1)
                raw = current.tobytes(garbage=4, deflate=True)
                if len(raw) > args.max_bytes:
                    oversized_page(number)
                start = number
            previous_bytes = raw
        if previous_bytes is not None:
            write_part(previous_bytes, start, len(source))
        current.close()
        with args.pdf.open('rb') as f:
            digest = hashlib.file_digest(f, 'sha256').hexdigest()
        manifest = {'source_pdf': args.pdf.name, 'source_sha256': digest,
                    'source_pages': len(source), 'max_bytes': args.max_bytes,
                    'parts': parts, 'embedded_text_pages': (None if args.no_text else
                    sum(bool(x.split('\n', 1)[1].strip()) for x in extracted))}
        assert sum(p['last_page']-p['first_page']+1 for p in parts) == len(source)
        assert all(p['bytes'] <= args.max_bytes for p in parts)
        (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
        if not args.no_text:
            (out / 'embedded-text.txt').write_text('\n'.join(extracted), encoding='utf-8')
        print(f'Wrote {len(parts)} part(s) for {len(source)} source pages to {out}')
        print('Scanned pages with no embedded text require scripts/ocr-scanned-pdf.py; inspect equations and keys visually.')


if __name__ == '__main__':
    main()
