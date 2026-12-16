#!/usr/bin/env python3
"""Chemical Kinetics Exercise I PDF p.6 Q44–57, p.11 answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page6_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE6) == list(range(44, 58))
assert module.KINETICS_I_PAGE6_PRINTED_KEYS == 'CBADABBDDDCBCD'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(44, 58):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE6[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE6_PRINTED_KEYS[n-44]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[43]['options']['D'] == r'$\mathrm{atm^2\,s^2}$'
assert source[45]['options']['A'] == r'$8\times10^{-5}\,\mathrm{M\,s^{-1}}$'
assert source[47]['options']['A'] == r'$\dfrac{2.303\times3\log2}{10}$'
assert source[47]['options']['B'] == r'$\dfrac{2.303\times2\log3}{10}$'
assert source[47]['options']['C'] != source[47]['options']['D']
assert r'a/(a-x)' in source[47]['question_text']
assert source[49]['options']['B'] == r'$10^{-3}\,\mathrm{M\,s^{-1}}$'
assert r'\mathrm{mol\,L^{-1}\,min^{-1}}' in source[50]['question_text']
assert source[56]['question_text'].count(r't_{1/2}') == 1
print('PASS Kinetics I PDF p.6 Q44–57, rate fractions, units and printed keys')
