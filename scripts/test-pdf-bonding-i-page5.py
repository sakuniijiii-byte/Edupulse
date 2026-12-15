#!/usr/bin/env python3
"""Chemical Bonding I printed p.5 Q41–57 and p.9 answer grid."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())['questions']
printed_keys = 'DBABCDADB CABDBDDA'.replace(' ', '')
assert len(printed_keys) == 17
for n in range(41, 58):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    assert q['correct_answer'] == printed_keys[n-41] == 'ABCD'[live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[50]['options']['A'].split(' < ') == [
    r'$\mathrm{C}\mathrm{H}_{4}$', r'$\mathrm{N}\mathrm{F}_{3}$',
    r'$\mathrm{N}\mathrm{H}_{3}$', r'$\mathrm{H}_{2}\mathrm{O}$',
]
assert all(f'({letter})' in source[52]['question_text'] for letter in 'ABCDEF')
assert source[52]['options']['D'] == 'C & F'
assert source[56]['options']['A'] == 'Water'
print('PASS Chemical Bonding I p.5 Q41–57 dipoles, matching labels and printed keys')
