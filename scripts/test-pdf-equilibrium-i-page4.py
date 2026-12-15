#!/usr/bin/env python3
"""Chemical Equilibrium I PDF p.4 Q22–31 vs source keys and Practice."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_i_page4_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_I_PAGE4) == list(range(22,32))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex1.json').read_text())['questions']
for n in range(22,32):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_I_PAGE4[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_I_PAGE4_PRINTED_KEYS[n-22] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\frac{-\Delta H}{2.303R}' in source[24]['question_text']
assert source[27]['options']['D'] == r'$\frac{1}{2\sqrt2}$ its original concentration'
print('PASS Chemical Equilibrium I p.4 Q22–31 key grid, van’t Hoff and square-root choices')
