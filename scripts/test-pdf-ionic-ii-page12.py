#!/usr/bin/env python3
"""Ionic Equilibrium II printed p.12 Q1–9, p.14 answer grid and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_ii_page12_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_II_PAGE12) == list(range(1, 10))
assert module.IONIC_II_PAGE12_PRINTED_KEYS == 'CCCCBDDCD'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex2.json').read_text())['questions']
for n in range(1, 10):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 12
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_II_PAGE12[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_II_PAGE12_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[8]['question_text'].count(r'\frac{\mathrm M}{10}') == 6
assert source[8]['question_text'].count(r'\frac{\mathrm M}{5}') == 2
assert r'\mathrm{C_5H_5N^{+}H}' in source[5]['question_text']
assert r'\mathrm{mol\,L^{-1}}' in source[7]['question_text']
print('PASS Ionic Equilibrium II p.12 Q1–9 buffer salts, fractions and printed keys')
