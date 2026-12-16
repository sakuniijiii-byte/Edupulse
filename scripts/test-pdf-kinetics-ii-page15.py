#!/usr/bin/env python3
"""Chemical Kinetics Exercise II PDF p.15 Q27–30 and complete printed key grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_ii_page15_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_II_PAGE15) == list(range(27, 31))
assert module.KINETICS_II_PAGE15_PRINTED_KEYS == 'BCCD'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex2.json').read_text())['questions']
for n in range(27, 31):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_II_PAGE15[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 15
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_II_PAGE15_PRINTED_KEYS[n-27]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'k[A]^2[B]' in source[26]['question_text']
assert 'Reasons R :' in source[27]['question_text']
assert r'$\dfrac{\Delta[B]}{\Delta t}$' in source[28]['question_text']
assert r'$-\dfrac{2\Delta[A]}{3\Delta t}$' == source[28]['options']['C']
assert source[29]['options']['D'] == r'$\mathrm{Rate}=k[A]^{-1/2}[B]^{3/2}$'
all_keys = ''.join(q['correct_answer'] for q in source)
assert len(source) == 30 and all_keys == 'BABADCCABBC' + 'CDBDAABB' + 'ABABCBA' + 'BCCD'
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 768
print('PASS all 30 Kinetics II printed keys and p.15 Q27–30 source/Practice rate laws')
