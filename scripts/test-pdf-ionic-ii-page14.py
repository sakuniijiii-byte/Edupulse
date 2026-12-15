#!/usr/bin/env python3
"""Ionic Equilibrium II p.14 Q22–27 and printed keys in both banks."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_ii_page14_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_II_PAGE14) == list(range(22, 28))
assert module.IONIC_II_PAGE14_PRINTED_KEYS == 'BDBCCA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex2.json').read_text())['questions']
for n in range(22, 28):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 14
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_II_PAGE14[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_II_PAGE14_PRINTED_KEYS[n-22] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[24]['question_text'].startswith('0.01 M acetic acid')
assert source[26]['options']['D'] == "strong acid and it's salt with weak base"
assert 'p}K_a' in source[26]['question_text'] and 'p}K_b' in source[26]['question_text']
print('PASS Ionic Equilibrium II p.14 Q22–27 acids, ions, answer grid and four clean choices')
