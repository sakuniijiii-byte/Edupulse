#!/usr/bin/env python3
"""Rebuild/check the source-backed Hydrocarbons review ledger.

Requires the locally retained, Git-ignored original PDF. It never publishes a
Practice bank. A complete source transcription does not certify final figure
assets, the chapter preview, or publication.
"""
import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT/'data/pdf-hydrocarbons-source-review.json'
REVIEW_SCRIPTS = ('pdf_hydrocarbons_page2_review.py', 'pdf_hydrocarbons_page3_review.py',
                  'pdf_hydrocarbons_page4_review.py', 'pdf_hydrocarbons_page5_review.py',
                  'pdf_hydrocarbons_page6_review.py', 'pdf_hydrocarbons_page7_review.py',
                  'pdf_hydrocarbons_page8_review.py', 'pdf_hydrocarbons_page9_review.py',
                  'pdf_hydrocarbons_page10_review.py', 'pdf_hydrocarbons_page11_review.py',
                  'pdf_hydrocarbons_page12_review.py', 'pdf_hydrocarbons_page13_review.py',
                  'pdf_hydrocarbons_page14_review.py', 'pdf_hydrocarbons_page15_review.py',
                  'pdf_hydrocarbons_page16_review.py', 'pdf_hydrocarbons_page17_review.py',
                  'pdf_hydrocarbons_page18_review.py', 'pdf_hydrocarbons_page19_review.py',
                  'pdf_hydrocarbons_page20_review.py', 'pdf_hydrocarbons_page21_review.py')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    reviewed = []
    for script in REVIEW_SCRIPTS:
        spec = importlib.util.spec_from_file_location(script[:-3], ROOT/'scripts'/script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.main()  # ensure source hash and independently read printed keys match
        page = int(script.split('page')[1].split('_')[0])
        exercise = 1 if page <= 9 else 2 if page <= 16 else 3
        record = ROOT/f'.cache/pdf-reviews/chemistry-hydrocarbons/ex{exercise}-page{page}/reviewed-questions.json'
        reviewed.extend(json.loads(record.read_text())['questions'])
    ids = [q['id'] for q in reviewed]
    assert len(reviewed) == 151 and len(ids) == len(set(ids))
    assert ids == ([f'chemistry-hydrocarbons-ex1-q{n}' for n in range(1, 72)]
                   + [f'chemistry-hydrocarbons-ex2-q{n}' for n in range(1, 48)]
                   + [f'chemistry-hydrocarbons-ex3-q{n}' for n in range(1, 34)])
    report = {
        'status': 'SOURCE REVIEW LEDGER — SEE CHAPTER MANIFEST FOR PUBLICATION STATE',
        'source_pdf': 'EXERCISE - HYDROCARBON.pdf',
        'source_sha256': reviewed[0]['source_sha256'],
        'expected_questions': {'ex1': 71, 'ex2': 47, 'ex3': 33},
        'independently_checked_printed_key_cells': 151,
        'printed_key_fixture': 'scripts/test-hydrocarbons-source-keys.py',
        'source_reviewed_ids': ids,
        'unreviewed_question_count': 151-len(ids),
        'certifies_source_transcription_only': True,
        'publication_status_record': 'data/pdf-hydrocarbons-chapter-manifest.json',
        'questions': reviewed,
    }
    expected = json.dumps(report, ensure_ascii=False, indent=2)+'\n'
    if args.write:
        DEST.write_text(expected)
    else:
        assert DEST.read_text() == expected, 'source review ledger stale; rerun --write'
    print(f'PASS {len(ids)}/151 source-reviewed Hydrocarbons IDs; '
          f'{report["unreviewed_question_count"]} remain; see separate publication manifest')


if __name__ == '__main__':
    main()
