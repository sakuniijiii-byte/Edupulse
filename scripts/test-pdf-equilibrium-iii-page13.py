#!/usr/bin/env python3
"""Chemical Equilibrium III PDF p.13 Q17–29 vs p.17 key and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_iii_page13_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_III_PAGE13) == list(range(17,30))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex3.json').read_text())['questions']
for n in range(17,30):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 13
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_III_PAGE13[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_III_PAGE13_PRINTED_KEYS[n-17] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{Fe}^{3+}' in source[16]['question_text']
assert r'\frac32\mathrm{H_2}' in source[24]['question_text']
print('PASS Chemical Equilibrium III p.13 Q17–29 charges, fractions and printed keys')
