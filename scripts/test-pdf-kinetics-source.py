#!/usr/bin/env python3
"""Regression for seven printed rate-law rows across Chemical Kinetics I–III.

Not a proofread of the remaining kinetics questions or the 2,642-question bank.
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('pages', ROOT / 'scripts/pdf_kinetics_source_overrides.py')
pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pages)
assert len(pages.KINETICS_REVIEWED) == 7
for (exercise, number), (stem, options, printed_key, source_page) in pages.KINETICS_REVIEWED.items():
    source = json.loads((ROOT / 'data' / f'chemistry-chemical-kinetics-ex{exercise}.json').read_text())['questions'][number - 1]
    bank = json.loads((ROOT / 'data' / f'chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex{exercise}.json').read_text())['questions'][number - 1]
    assert source['question_number'] == bank['no'] == number
    assert source['page'] == bank['sourcePage'] == source_page
    assert source['correct_answer'] == printed_key == 'ABCD'[bank['a'] - 1]
    assert source['question_text'] == bank['q'] == stem
    assert list(source['options'].values()) == bank['o'] == options
    assert not source['figures'] and not bank['img']
    for value in [stem] + options:
        assert value.count('$') % 2 == 0
        assert '\\\\' not in value, (exercise, number, value)
assert pages.KINETICS_REVIEWED[2, 12][1][2] == r'$-\dfrac{d[\mathrm{N_2}]}{dt}=\dfrac12\dfrac{d[\mathrm{NH_3}]}{dt}$'
assert pages.KINETICS_REVIEWED[3, 2][1][1].endswith(r'$-\dfrac{3}{5}\dfrac{d[\mathrm{Br}^-]}{dt}$')
assert pages.KINETICS_REVIEWED[3, 20][1][2].endswith(r'$+\dfrac{E_a}{RT^2}$')
print('PASS: seven PDF-page rate-law rows, fractions, printed keys and published banks match')
