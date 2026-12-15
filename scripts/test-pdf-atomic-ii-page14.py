#!/usr/bin/env python3
"""Atomic Structure II PDF p.14 source-to-Practice comparison (Q24–28)."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_ii_page14_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert len(module.ATOMIC_II_PAGE14) == 5
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex2.json').read_text())['questions']
for n in range(24,29):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 14
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_II_PAGE14[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_II_PAGE14_PRINTED_KEYS[n-24] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img']
assert source[25]['options']['D'] == r'$l=\frac{n_m-1}{2}$'
assert 'm_l=-2,-1,+1,+2' in source[26]['options']['B']
print('PASS: Atomic Structure II PDF p.14 Q24–28 math, labels, printed keys and live bank')
