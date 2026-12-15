#!/usr/bin/env python3
"""PDF p.6 Q41–52 source-key and live-bank regression."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('page6', ROOT / 'scripts/pdf_equilibrium_i_page6_overrides.py')
page6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(page6)
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex1.json').read_text())['questions']
assert len(page6.EQUILIBRIUM_I_PAGE6_PRINTED_KEYS) == 12 and len(page6.EQUILIBRIUM_I_PAGE6) == 3
for n in range(41,53):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    assert q['correct_answer'] == 'ABCD'[int(page6.EQUILIBRIUM_I_PAGE6_PRINTED_KEYS[n-41])-1] == 'ABCD'[live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    if n in page6.EQUILIBRIUM_I_PAGE6:
        assert (q['question_text'], list(q['options'].values())) == page6.EQUILIBRIUM_I_PAGE6[n]
assert source[46]['options']['D'] == r'$\frac49$'
assert source[45]['options']['A'] == r'$\frac{1}{(18)^2}$'
print('PASS: Chemical Equilibrium I p.6 Q41–52 printed keys, Q46–48 fractions and bank')
