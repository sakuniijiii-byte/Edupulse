#!/usr/bin/env python3
"""Kinetics Exercise II PDF p.12 Q1–11, p.15 printed answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_ii_page12_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_II_PAGE12) == list(range(1, 12))
assert module.KINETICS_II_PAGE12_PRINTED_KEYS == 'BABADCCABBC'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex2.json').read_text())['questions']
for n in range(1, 12):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_II_PAGE12[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 12
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_II_PAGE12_PRINTED_KEYS[n-1]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[0]['options']['B'] == r'$\ln k$ v/s $\dfrac1T$'
assert source[0]['options']['C'] == r'$\dfrac{T}{\ln k}$ v/s $\dfrac1T$'
assert r'0.6\times10^{-3}\,\mathrm{M\,s^{-1}}' in source[2]['question_text']
assert r'0.03\,\mathrm{mol\,L^{-1}\,s^{-1}}' in source[3]['question_text']
assert r'\mathrm{X_2}\rightleftharpoons X+X' in source[6]['question_text']
assert r'10^{-2}\,\mathrm{s^{-1}}' in source[7]['question_text']
assert r'$[A]_0$' in source[8]['options']['B']
assert source[10]['options']['C'] == r'$t=4.606/k$'
print('PASS Kinetics II PDF p.12 Q1–11, printed plots, rates, mechanism and p.15 keys')
