#!/usr/bin/env python3
"""Chemical Equilibrium III PDF p.11 Q1–7, p.17 keys and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_iii_page11_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_III_PAGE11) == list(range(1,8))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex3.json').read_text())['questions']
for n in range(1,8):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 11
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_III_PAGE11[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_III_PAGE11_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[0]['question_text'].endswith(r'$K_p=\frac{4\alpha^2P}{1-\alpha^2}$ :-')
assert source[2]['options']['B'] == r'$\frac14$ times'
assert source[5]['options']['C'] == 'P: 1 & 5; Q: 2 & 3; R: 1 & 4'
print('PASS Chemical Equilibrium III p.11 Q1–7 formula, match lists and printed keys')
