#!/usr/bin/env python3
"""Ionic Equilibrium I printed p.11 Q136–140/key grid and published bank."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page11_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE11) == list(range(136, 141))
assert module.IONIC_I_PAGE11_PRINTED_KEYS == 'BABCB'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(136, 141):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 11
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE11[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE11_PRINTED_KEYS[n-136] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{NH_4^{+}+S^{-2}\rightleftharpoons' in source[137]['question_text']
assert source[135]['options']['D'] == r'$\mathrm{OH}^{-1}$'
print('PASS Ionic Equilibrium I p.11 Q136–140 acids, ions, choices and printed keys')
