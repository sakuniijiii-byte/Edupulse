#!/usr/bin/env python3
"""Ionic Equilibrium II printed p.13 Q10–21, p.14 answer grid and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_ii_page13_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_II_PAGE13) == list(range(10, 22))
assert module.IONIC_II_PAGE13_PRINTED_KEYS == 'AACCCCBDACAB'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex2.json').read_text())['questions']
for n in range(10, 22):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 13
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_II_PAGE13[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_II_PAGE13_PRINTED_KEYS[n-10] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert all(r'\mathrm{mol^2\,L^{-2}}' in o for o in source[9]['options'].values())
assert r'\mathrm{AgI_{(s)}\rightleftharpoons' in source[19]['question_text']
assert source[15]['options']['A'] == r'$1\times10^{8}$ M'  # publisher prints a positive exponent
print('PASS Ionic Equilibrium II p.13 Q10–21 units, reactions, choices and printed keys')
