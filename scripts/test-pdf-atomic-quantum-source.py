#!/usr/bin/env python3
"""Source-to-published-bank regression for Atomic Structure I PDF pp. 8, 10."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('quantum_pages', ROOT / 'scripts/pdf_atomic_quantum_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert len(module.ATOMIC_QUANTUM_OVERRIDES) == 14
keys = {94:'A',98:'A',101:'D',102:'A',104:'B',118:'A',119:'D',120:'C',121:'B',123:'D',124:'A',126:'B',127:'C',128:'B'}
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex1.json').read_text())['questions']
for number, (stem, options) in module.ATOMIC_QUANTUM_OVERRIDES.items():
    q, live = source[number - 1], bank[number - 1]
    assert q['question_number'] == live['no'] == number
    assert q['page'] == live['sourcePage'] == (8 if number < 118 else 10)
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o']
    if options is not None:
        assert list(q['options'].values()) == options
    assert q['correct_answer'] == keys[number] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img']
assert 's=+\\frac12' in source[93]['options']['A']
assert source[97]['options']['A'].startswith('$\\sqrt{s(s+1)}')
assert source[101]['options']['A'] == '$4d_{z^2}$'
assert source[103]['options']['D'] == '6'
assert source[117]['options']['D'] == '$\\frac32$'
assert 's=-\\frac12' in source[120]['options']['D']
assert '$\\mathrm{Fe}^{2+}$' in source[127]['question_text']
print('PASS: 14 PDF-checked Atomic Structure quantum-number, spin and ion rows match source and bank')
