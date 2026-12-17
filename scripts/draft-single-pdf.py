#!/usr/bin/env python3
"""Extract one *unreviewed* Allen PDF into ignored scratch files, never live banks.

Example:
  .venv/bin/python scripts/draft-single-pdf.py \
    'source-pdfs/EXERCISE - HYDROCARBON.pdf' \
    chemistry-hydrocarbons Hydrocarbons Chemistry

The generated JSON/ZIP files are raw candidates, not approved source material.
See Enhanced PDF Extraction & Figure Cropping Master Prompt.md before publication.
"""
import argparse
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('slug')
    parser.add_argument('chapter')
    parser.add_argument('subject', choices=['Physics', 'Chemistry', 'Biology'])
    args = parser.parse_args()
    pdf = args.pdf.resolve(strict=True)
    if pdf.suffix.lower() != '.pdf':
        parser.error('Input must be a PDF')
    spec = importlib.util.spec_from_file_location('allen_extractor', ROOT / 'scripts/extract-exercise-pdfs.py')
    extractor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(extractor)
    scratch = ROOT / '.cache' / 'pdf-drafts' / args.slug
    extractor.DATA = scratch / 'data'
    extractor.IMAGES = scratch / 'images'
    extractor.DATA.mkdir(parents=True, exist_ok=True)
    extractor.IMAGES.mkdir(parents=True, exist_ok=True)
    extractor.CHAPTERS = {pdf.name: (args.slug, args.chapter, args.subject)}
    slug, audits, candidates = extractor.extract(pdf)
    print(f'DRAFT ONLY: {slug} — {candidates} candidate crops; {sum(v["questions"] for v in audits.values())} extracted rows')
    for exercise, audit in audits.items():
        print(f'{exercise}: {audit}')
    print(f'Unreviewed files: {scratch}; no live data or figure assets changed')


if __name__ == '__main__':
    main()
