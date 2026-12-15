#!/usr/bin/env python3
"""Ionic Equilibrium I p.10 Q118–135, p.11 printed keys and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page10_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE10) == list(range(118, 136))
assert module.IONIC_I_PAGE10_PRINTED_KEYS == 'ADBABABCCBAACCBDDA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(118, 136):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 10
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE10[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE10_PRINTED_KEYS[n-118] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\rightleftharpoons' in source[117]['question_text']
assert source[119]['options']['C'] == r'$\mathrm{N^{-3}}$'
assert r'\mathrm{HC_2O_4^{-}+PO_4^{3-}\rightleftharpoons' in source[125]['question_text']
assert r'\frac{1}{2}' in source[129]['options']['C']
assert source[134]['correct_answer'] == 'A'
print('PASS Ionic Equilibrium I p.10 Q118–135 reactions, acid-base ions and printed keys')
