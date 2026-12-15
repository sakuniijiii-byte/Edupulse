#!/usr/bin/env python3
"""Chemical Equilibrium III PDF p.12 Q8–16, p.17 keys and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_iii_page12_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_III_PAGE12) == list(range(8,17))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex3.json').read_text())['questions']
for n in range(8,17):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 12
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_III_PAGE12[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_III_PAGE12_PRINTED_KEYS[n-8] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[10]['options']['C'] == r'$K_2=\frac1{K_1^2}$'
assert source[11]['options']['D'] == r'$1.44\times10^{-5}/(0.082\times773)^{-2}$'
print('PASS Chemical Equilibrium III p.12 Q8–16, equilibrium-constant fractions and printed keys')
