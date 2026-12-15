#!/usr/bin/env python3
"""Chemical Equilibrium I PDF p.2 Q1–10 vs p.8 keys and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_i_page2_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_I_PAGE2) == list(range(1,11))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex1.json').read_text())['questions']
for n in range(1,11):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_I_PAGE2[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_I_PAGE2_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[8]['question_text'].count('10^{-4}') == 1
assert source[9]['options']['C'] == r'$k_fk_b^{-1}[A]_e$'
print('PASS Chemical Equilibrium I p.2 Q1–10 printed keys, rate exponent and Kc choices')
