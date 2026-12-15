#!/usr/bin/env python3
"""Chemical Equilibrium III PDF p.14 Q30–41 vs p.17 key and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_iii_page14_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_III_PAGE14) == list(range(30,42))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex3.json').read_text())['questions']
for n in range(30,42):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 14
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_III_PAGE14[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_III_PAGE14_PRINTED_KEYS[n-30] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[31]['options']['C'] == r'$\frac{[C]^2}{[A]^2[B]^3}$'
assert source[35]['options']['D'] == r'$-\frac12$'
print('PASS Chemical Equilibrium III p.14 Q30–41 ratios, fractions, powers and printed keys')
