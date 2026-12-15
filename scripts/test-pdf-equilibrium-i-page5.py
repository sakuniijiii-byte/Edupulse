#!/usr/bin/env python3
"""Chemical Equilibrium I PDF p.5 Q32–40 vs printed p.8 keys and bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_i_page5_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_I_PAGE5) == list(range(32,41))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex1.json').read_text())['questions']
for n in range(32,41):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_I_PAGE5[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_I_PAGE5_PRINTED_KEYS[n-32] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\frac13-0.3' in source[38]['options']['A']
assert r'\frac{\Delta H}{2.303R}' in source[32]['question_text']
print('PASS Chemical Equilibrium I p.5 Q32–40, match-list, fractions and printed keys')
