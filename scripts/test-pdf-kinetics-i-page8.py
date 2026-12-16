#!/usr/bin/env python3
"""Kinetics Exercise I PDF p.8 Q69–79 and p.11 printed answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page8_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE8) == list(range(69, 80))
assert module.KINETICS_I_PAGE8_PRINTED_KEYS == 'DBABDDCCBCC'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(69, 80):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE8[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 8
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE8_PRINTED_KEYS[n-69]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[68]['options']['A'] == r'$\dfrac{K}{2.303}\log\dfrac43$'
assert source[68]['options']['D'] == r'$\dfrac{2.303}{K}\log\dfrac43$'
assert r'\mathrm{mol\,dm^{-3}\,h^{-1}}' in source[69]['question_text']
assert source[72]['options']['D'] == r'$0.034\,\mathrm{min^{-1}}$'
assert source[73]['options']['B'] == r'$t_{1/2}\propto\frac1a$'
assert source[73]['options']['D'] == r'$t_{1/2}\times K=\mathrm{constant}$ (at given temperature)'
assert r'2\mathrm{NO}+\mathrm{O_2}\rightarrow2\mathrm{NO_2}' in source[77]['options']['C']
assert r'2\mathrm{CO}+\mathrm{O_2}\rightarrow2\mathrm{CO_2}' in source[77]['options']['C']
print('PASS Kinetics I PDF p.8 Q69–79, printed rate fractions, units, reactions and keys')
