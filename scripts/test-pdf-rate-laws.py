#!/usr/bin/env python3
"""Regression tests for PDF-checked Chemical Kinetics I page-2 equations."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for number in (1, 2, 4, 5, 8, 9):
    original, live = source[number - 1], bank[number - 1]
    assert original['page'] == 2
    assert original['question_number'] == live['no'] == number
    assert original['question_text'] == live['q']
    assert list(original['options'].values()) == live['o']
    assert not original['figures']
    assert live['a'] - 1 in live['acceptedCorrect']

q1, q2, q4, q5, q8, q9 = (source[i - 1] for i in (1, 2, 4, 5, 8, 9))
assert all(q1['options'][letter].count(r'\frac') >= 3 for letter in 'ABCD')
assert r'-\frac13\frac{d[\mathrm{H}_2]}{dt}' in q1['options']['A']
assert r'\frac12\frac{d[\mathrm{NH}_3]}{dt}' in q1['options']['A']
assert r'-\frac{d[\mathrm{O}_2]}{dt}=2.5\times10^{-4}' in q2['question_text']
assert r'$\frac12$' in q4['options']['B']
assert r'-\frac{d[\mathrm{N_2O_5}]}{dt}=K_1' in q5['question_text']
assert '1 d C d B' not in q8['question_text']
assert r'-\frac{d[\mathrm{H_2}]}{dt}' in q9['question_text']
assert all(r'\frac' in q9['options'][letter] for letter in 'ABCD')
print('PASS: six PDF-checked rate-law rows have correct fractions, signs and published content')
