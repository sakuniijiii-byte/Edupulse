#!/usr/bin/env python3
"""Offline scanned-PDF OCR with bundled PP-OCRv6 models (RapidOCR + ONNX Runtime).

Writes per-page and combined text plus JSON with line boxes and confidences.
OCR is a draft, never a substitute for inspecting rendered formulas, keys or diagrams.
Install: .venv/bin/python -m pip install -r requirements-ocr.txt
Example: .venv/bin/python scripts/ocr-scanned-pdf.py input.pdf --pages 1-3 --columns 2
"""
import argparse
import hashlib
import json
from pathlib import Path

import pymupdf
from PIL import Image
from rapidocr import RapidOCR
import rapidocr
from importlib.metadata import version

ROOT = Path(__file__).resolve().parents[1]


def pages_arg(spec: str, total: int) -> list[int]:
    if spec == 'all':
        return list(range(1, total + 1))
    pages: list[int] = []
    for part in spec.split(','):
        bounds = part.split('-')
        if not 1 <= len(bounds) <= 2 or not all(x.isdigit() for x in bounds):
            raise ValueError(f'invalid page range: {part!r}')
        start, stop = int(bounds[0]), int(bounds[-1])
        if not 1 <= start <= stop <= total:
            raise ValueError(f'page range outside 1..{total}: {part!r}')
        pages.extend(range(start, stop + 1))
    if not pages or len(set(pages)) != len(pages):
        raise ValueError('select at least one page without repeating a page')
    return pages


def extract_page(engine: RapidOCR, page: pymupdf.Page, number: int, dpi: int,
                 columns: int, threshold: float) -> dict:
    scale = dpi / 72
    pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False, colorspace=pymupdf.csRGB)
    image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    width, height = image.size
    regions = [(0, width)] if columns == 1 else [(0, width // 2), (width // 2, width)]
    lines = []
    for column, (left, right) in enumerate(regions, 1):
        result = engine(image.crop((left, 0, right, height)), text_score=threshold)
        if result.txts is None:
            continue
        for text, confidence, box in zip(result.txts, result.scores, result.boxes):
            lines.append({
                'text': text,
                'confidence': round(float(confidence), 4),
                'column': column,
                'box_pixels': [[round(float(x) + left, 1), round(float(y), 1)] for x, y in box],
            })
    return {'page': number, 'width_pixels': width, 'height_pixels': height, 'lines': lines}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('pdf', type=Path, help='scanned or image-only PDF (also accepts mixed/text PDFs)')
    parser.add_argument('--pages', default='all', help='1-based pages: all, 1-3 or 1,3-5')
    parser.add_argument('--dpi', type=int, default=250, help='render DPI, 150–400 (default: 250)')
    parser.add_argument('--columns', type=int, choices=(1, 2), default=1,
                        help='use 2 for two-column layouts; process left column then right')
    parser.add_argument('--text-score', type=float, default=0.4,
                        help='minimum OCR line confidence, 0–1 (default: 0.4)')
    parser.add_argument('--output-dir', type=Path, help='default: .cache/ocr/<pdf-name>/')
    args = parser.parse_args()
    if not args.pdf.is_file() or args.pdf.suffix.lower() != '.pdf':
        parser.error('provide an existing PDF file')
    if not 150 <= args.dpi <= 400 or not 0 <= args.text_score <= 1:
        parser.error('DPI must be 150–400 and text score 0–1')
    with pymupdf.open(args.pdf) as document:
        try:
            selected = pages_arg(args.pages, len(document))
        except ValueError as exc:
            parser.error(str(exc))
        output = args.output_dir or ROOT / '.cache' / 'ocr' / args.pdf.stem
        output.mkdir(parents=True, exist_ok=True)
        model_dir = Path(rapidocr.__file__).resolve().parent / 'models'
        required = {'PP-OCRv6_det_small.onnx', 'PP-OCRv6_rec_small.onnx',
                    'ch_ppocr_mobile_v2.0_cls_mobile.onnx'}
        missing = sorted(name for name in required if not (model_dir / name).is_file())
        if missing:
            parser.error(f'bundled OCR models missing ({missing}); reinstall requirements-ocr.txt')
        engine = RapidOCR()  # Bundled local ONNX models only; no external OCR API.
        source_sha = hashlib.sha256(args.pdf.read_bytes()).hexdigest()
        combined = []
        for number in selected:
            result = extract_page(engine, document[number - 1], number, args.dpi,
                                  args.columns, args.text_score)
            text = '\n'.join(line['text'] for line in result['lines']) + '\n'
            (output / f'page-{number:03}.txt').write_text(text, encoding='utf-8')
            (output / f'page-{number:03}.json').write_text(
                json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            combined.append(f'=== PDF page {number} ===\n{text}')
            print(f'page {number}/{len(document)}: {len(result["lines"])} lines; '
                  f'{sum(line["confidence"] < 0.75 for line in result["lines"])} below 0.75 confidence')
        (output / 'document.txt').write_text('\n'.join(combined), encoding='utf-8')
        (output / 'metadata.json').write_text(json.dumps({
            'source_pdf': args.pdf.name, 'source_sha256': source_sha,
            'page_count': len(document), 'selected_pages': selected,
            'dpi': args.dpi, 'columns': args.columns, 'text_score': args.text_score,
            'engine': 'RapidOCR (bundled PP-OCRv6 small) + ONNX Runtime',
            'rapidocr_version': version('rapidocr'),
            'onnxruntime_version': version('onnxruntime'),
            'note': 'Unreviewed OCR; inspect the rendered source for formulas, figures, page order and answer keys.',
        }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'OCR draft saved in {output}/ (document.txt, page text and boxed-confidence JSON)')


if __name__ == '__main__':
    main()
