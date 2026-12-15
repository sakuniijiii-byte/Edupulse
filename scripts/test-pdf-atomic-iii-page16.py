#!/usr/bin/env python3
"""Atomic Structure III PDF p.16 Q14–24 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_iii_page16_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.ATOMIC_III_PAGE16) == list(range(14, 25))
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex3.json').read_text())['questions']
for n in range(14, 25):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 16
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_III_PAGE16[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_III_PAGE16_PRINTED_KEYS[n-14] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\frac{Z^2}{n^2}' in source[15]['question_text']
assert source[22]['options']['D'] == '1/2'
assert '8.72\\times10^{-18}' in source[23]['question_text']
print('PASS Atomic Structure III PDF p.16 Q14–24 energy formula, ions, matching and printed keys')
