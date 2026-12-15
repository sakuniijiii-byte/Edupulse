#!/usr/bin/env python3
"""Regressions for source-reviewed Atomic Structure I PDF pp. 2–3."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('atomic_pages', ROOT / 'scripts/pdf_atomic_source_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert len(module.ATOMIC_SOURCE_OVERRIDES) == 23
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex1.json').read_text())['questions']
for number, (stem, choices) in module.ATOMIC_SOURCE_OVERRIDES.items():
    q, live = source[number - 1], bank[number - 1]
    assert q['question_number'] == live['no'] == number
    assert q['page'] in (2, 3, 4, 5)
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o']
    if choices is not None:
        assert list(q['options'].values()) == choices
    assert live['a'] - 1 in live['acceptedCorrect']
assert r'^{14}_{6}' in source[2]['options']['A']
assert r'\mathrm{CH}_3^{+}' in source[3]['question_text']
assert r'^{27}_{13}' in source[8]['question_text']
assert source[15]['options']['D'] == 'x'
assert r'\frac34' in source[22]['options']['A']
assert all(not source[31]['options'][label] for label in 'ABCD')
assert source[31]['option_figures'] == {label: [f'Q32_fig{index}.png']
                                        for index, label in enumerate('ABCD', 1)}
assert all(not source[43]['options'][label] for label in 'ABCD')
assert r'\frac34' in source[48]['options']['A']
print('PASS: 23 PDF-checked Atomic Structure I isotope, charge, fraction and graph cases agree with published bank')
