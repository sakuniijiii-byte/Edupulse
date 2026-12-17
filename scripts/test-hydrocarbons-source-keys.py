#!/usr/bin/env python3
"""Independently pin all 151 printed Hydrocarbons answer-grid cells.

The row strings below were read from the rendered source PDF pages 9, 16 and
21, not copied from the automatic parser. The source PDF is retained locally,
not committed; this regression deliberately fails when it is unavailable.
"""
import hashlib
import importlib.util
import json
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'source-pdfs/EXERCISE - HYDROCARBON.pdf'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
# Consecutive printed Ans. rows (15 columns except the last row in each grid).
PRINTED_ROWS = {
    1: ('133344413243341', '212233334322234', '312412313124323',
        '331421234144443', '42133313242'),
    2: ('344443421132234', '144323214421431', '312221324122314', '31'),
    3: ('241431421223434', '434443312243242', '314'),
}
KEY_PAGES = {1: 9, 2: 16, 3: 21}
COUNTS = {1: 71, 2: 47, 3: 33}


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    spec = importlib.util.spec_from_file_location('extractor', ROOT/'scripts/extract-exercise-pdfs.py')
    extractor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(extractor)
    pdf = pymupdf.open(SOURCE)
    for exercise in (1, 2, 3):
        rows = PRINTED_ROWS[exercise]
        assert all(len(row) == 15 for row in rows[:-1])
        expected = ''.join(rows)
        assert len(expected) == COUNTS[exercise] and set(expected) <= set('1234')
        parsed = extractor.key_for(pdf[KEY_PAGES[exercise]-1])
        assert set(parsed) == set(range(1, len(expected)+1)), (exercise, sorted(parsed))
        for n, printed in enumerate(expected, 1):
            assert parsed[n] == 'ABCD'[int(printed)-1], (exercise, n, printed, parsed[n])
        draft = ROOT / f'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex{exercise}.json'
        if draft.exists():
            qs = json.loads(draft.read_text())['questions']
            assert len(qs) == len(expected)
            for n, (q, printed) in enumerate(zip(qs, expected), 1):
                assert q['question_number'] == n and q['correct_answer'] == 'ABCD'[int(printed)-1], (exercise,n)
        print(f'PASS Exercise {exercise}: {len(expected)} independently read printed keys = PDF text/key parser' +
              (' = unpublished draft' if draft.exists() else ' (no draft to compare)'))


if __name__ == '__main__':
    main()
