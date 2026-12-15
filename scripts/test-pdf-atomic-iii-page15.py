#!/usr/bin/env python3
"""Atomic Structure III PDF p.15 Q1–13 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_iii_page15_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.ATOMIC_III_PAGE15) == list(range(1, 14))
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex3.json').read_text())['questions']
for n in range(1, 14):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 15
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_III_PAGE15[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_III_PAGE15_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    if n != 2:
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
q, live = source[1], bank[1]
assert q['figures'] == [f'Q2_fig{i}.png' for i in range(1, 5)]
assert q['option_figures'] == {letter: [f'Q2_fig{i}.png'] for i, letter in enumerate('ABCD', 1)}
assert live['optionImages'] == [[f'pdf-figures/chemistry-atomic-structure-ex3-Q2_fig{i}.png'] for i in range(1, 5)]
assert all(not v for v in q['options'].values())
assert source[3]['question_text'].startswith(r'$\frac{h}{2\pi}$')
assert r'\frac{-1312}{n^2}' in source[10]['question_text']
print('PASS Atomic Structure III PDF p.15 Q1–13 four orbital choices, exponents, fraction and printed keys')
