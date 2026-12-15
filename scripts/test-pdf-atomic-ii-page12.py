#!/usr/bin/env python3
"""Atomic Structure II PDF p.12 Q1–12 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_ii_page12_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.ATOMIC_II_PAGE12) == list(range(1, 13))
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex2.json').read_text())['questions']
for n in range(1, 13):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 12
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_II_PAGE12[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_II_PAGE12_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert 'ClO_3^-' in source[3]['options']['A']
assert source[6]['options']['D'] == r'$\sqrt6\,\hbar$'
assert source[11]['options']['D'].startswith(r"de-Broglie's wavelength is given by $\lambda=\frac{h}{mv}$")
print('PASS: Atomic Structure II PDF p.12 Q1–12 ions, orbitals, fractions and printed keys')
