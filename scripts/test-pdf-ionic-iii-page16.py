#!/usr/bin/env python3
"""Ionic Equilibrium III printed p.16 Q14–27, p.19 key and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_iii_page16_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_III_PAGE16) == list(range(14, 28))
assert module.IONIC_III_PAGE16_PRINTED_KEYS == 'BADACACCBCADBD'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex3.json').read_text())['questions']
for n in range(14, 28):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 16
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_III_PAGE16[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_III_PAGE16_PRINTED_KEYS[n-14] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{AgIO_3}_{(s)}\rightleftharpoons' in source[16]['question_text']
assert source[22]['options']['C'] == r'$\sqrt[4]{1.6\times10^{-30}/27}$'
assert source[24]['question_text'].endswith('acid is :-')
print('PASS Ionic Equilibrium III p.16 Q14–27 fractions, radicals, powers and printed keys')
