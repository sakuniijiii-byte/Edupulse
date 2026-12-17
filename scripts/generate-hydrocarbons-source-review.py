#!/usr/bin/env python3
"""Rebuild/check the *partial*, source-backed Hydrocarbons review ledger.

Requires the locally retained, Git-ignored original PDF. It never publishes a
Practice bank. New reviewed pages must be added explicitly; a green check for
23 reviewed IDs must never be mistaken for all 151 questions being reviewed.
"""
import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT/'data/pdf-hydrocarbons-source-review.json'
REVIEW_SCRIPTS = ('pdf_hydrocarbons_page2_review.py', 'pdf_hydrocarbons_page3_review.py')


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
        record = ROOT/f'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page{page}/reviewed-questions.json'
        reviewed.extend(json.loads(record.read_text())['questions'])
    ids = [q['id'] for q in reviewed]
    assert len(reviewed) == 23 and len(ids) == len(set(ids))
    assert ids == [f'chemistry-hydrocarbons-ex1-q{n}' for n in range(1, 24)]
    report = {
        'status': 'PARTIAL SOURCE REVIEW — DO NOT PUBLISH',
        'source_pdf': 'EXERCISE - HYDROCARBON.pdf',
        'source_sha256': reviewed[0]['source_sha256'],
        'expected_questions': {'ex1': 71, 'ex2': 47, 'ex3': 33},
        'independently_checked_printed_key_cells': 151,
        'printed_key_fixture': 'scripts/test-hydrocarbons-source-keys.py',
        'source_reviewed_ids': ids,
        'unreviewed_question_count': 151-len(ids),
        'all_math_proofread': False, 'all_crops_visually_reviewed': False,
        'local_chapter_preview_complete': False, 'public_domain_verified': False,
        'questions': reviewed,
    }
    expected = json.dumps(report, ensure_ascii=False, indent=2)+'\n'
    if args.write:
        DEST.write_text(expected)
    else:
        assert DEST.read_text() == expected, 'source review ledger stale; rerun --write'
    print(f'PASS {len(ids)}/151 source-reviewed Hydrocarbons IDs; '
          f'{report["unreviewed_question_count"]} remain; not published')


if __name__ == '__main__':
    main()
