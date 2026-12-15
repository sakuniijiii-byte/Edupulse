#!/usr/bin/env python3
"""Atomic Structure III PDF pp.19–20 Q45–56 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex3.json').read_text())['questions']
for page, start, end in [(19, 45, 50), (20, 51, 56)]:
    spec = importlib.util.spec_from_file_location('source', ROOT / f'scripts/pdf_atomic_iii_page{page}_overrides.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expected = getattr(module, f'ATOMIC_III_PAGE{page}')
    keys = getattr(module, f'ATOMIC_III_PAGE{page}_PRINTED_KEYS')
    assert sorted(expected) == list(range(start, end+1)) and len(keys) == end-start+1
    for n in range(start, end+1):
        q, live = source[n-1], bank[n-1]
        assert q['question_number'] == live['no'] == n
        assert q['page'] == live['sourcePage'] == page
        assert (q['question_text'], list(q['options'].values())) == expected[n], (page, n)
        assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
        assert q['correct_answer'] == keys[n-start] == 'ABCD'[live['a']-1]
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[47]['options']['A'] == r'$2n^2$'
assert source[50]['options']['D'] == r'$\lambda_1=\frac12\lambda_2$'
assert r'\frac{Z^2}{n^2}' in source[55]['question_text']
assert len(source) == 56
print('PASS Atomic Structure III PDF pp.19–20 Q45–56 printed keys, spectral/quantum equations and bank')
