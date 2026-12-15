#!/usr/bin/env python3
"""Guard PDF-checked Chemical Equilibrium I p.3 and its printed key."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('page3', ROOT / 'scripts/pdf_equilibrium_i_page3_overrides.py')
page3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(page3)
assert len(page3.EQUILIBRIUM_I_PAGE3) == 7
assert len(page3.EQUILIBRIUM_I_PAGE3_PRINTED_KEYS) == 11
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex1.json').read_text())['questions']
for n in range(11,22):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    assert q['correct_answer'] == page3.EQUILIBRIUM_I_PAGE3_PRINTED_KEYS[n-11] == 'ABCD'[live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert not q['figures'] and not live['img']
    if n in page3.EQUILIBRIUM_I_PAGE3:
        assert (q['question_text'], list(q['options'].values())) == page3.EQUILIBRIUM_I_PAGE3[n]
assert source[11]['options']['D'] == r'$5\times10^{-5}\times R^{-1}$'
assert 'K/' not in source[14]['options']['D']
assert r'\frac{1}{(K_1)^4}' in source[17]['options']['A']
assert 'K p17.' not in source[16]['question_text']
print('PASS: Chemical Equilibrium I PDF p.3 Q11–21 keys, seven repaired formulas and bank')
