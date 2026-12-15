#!/usr/bin/env python3
"""Ionic Equilibrium I printed p.2 Q1–15 and p.11 answer grid, source and Practice."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page2_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE2) == list(range(1, 16))
assert module.IONIC_I_PAGE2_PRINTED_KEYS == 'BBDBDAABDACDDDA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(1, 16):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE2[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE2_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[3]['question_text'].count(r'\mathrm{H_3O}^{+}') == 1
assert source[5]['question_text'].count(r'C^{-1}') == 1
assert source[12]['options']['D'] == '0.2222'
print('PASS Ionic Equilibrium I p.2 Q1–15 source notation, options and printed keys')
