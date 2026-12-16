#!/usr/bin/env python3
"""PDF Chemical Kinetics Exercise I p.2 Q1–9 vs printed p.11 keys."""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
spec = importlib.util.spec_from_file_location('extract', ROOT / 'scripts/extract-exercise-pdfs.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_SOURCE_MATH) == list(range(1, 10))
assert module.KINETICS_PAGE2_PRINTED_KEYS == 'AACCADAAB'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(1, 10):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_SOURCE_MATH[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    assert q['question_text'] == live['q'] == stem, n
    if choices is not None:
        assert list(q['options'].values()) == live['o'] == choices, n
    else:
        assert list(q['options'].values()) == live['o'], n
    key = module.KINETICS_PAGE2_PRINTED_KEYS[n-1]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'-\frac13\frac{d[\mathrm{H}_2]}{dt}' in source[0]['options']['A']
assert source[1]['options']['B'] == r'$-2.25\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$'
assert r'\mathrm{mole\,L^{-1}\,s^{-1}}' in source[2]['question_text']
assert source[2]['options']['C'] == r'$3.75\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$'
assert r'$\frac12$' in source[3]['options']['B']
assert r'-\frac{d[\mathrm{N_2O_5}]}{dt}=K_1' in source[4]['question_text']
assert source[5]['options']['D'] == r'$1.28\times10^{-3}\,\mathrm{kg\,L^{-1}\,min^{-1}}$'
assert source[6]['options']['D'] == r'$r_1^2=2r_2^2$'
assert source[7]['options']['A'] == r'$-\frac13\frac{d[C]}{dt}$'
assert source[8]['options']['B'] == r'$+\frac{d[\mathrm{NH_3}]}{dt}=-\frac23\frac{d[\mathrm{H_2}]}{dt}$'
print('PASS Kinetics I PDF p.2 Q1–9, printed rate expressions, units and p.11 keys')
