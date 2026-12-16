#!/usr/bin/env python3
"""Printed Kinetics Exercise I PDF p.11 Q102–103 and its same-page answer grid."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
printed = {
    102: ('The activation energy for a chemical reaction\ndepends upon :-',
          ['Temperature', 'Catalyst', 'Concentration of the reacting species',
           'Collision frequency'], 'B'),
    103: ('During decomposition of an activated complex',
          ['Some energy is abosrbed', 'Some energy is released',
           'No energy change', 'Both (1) & (2)'], 'B'),
}
assert len(source) == 103
for n, (stem, choices, key) in printed.items():
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 11
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o'] == choices
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
# Q103 deliberately preserves the publisher's printed transposition, not an OCR correction.
assert source[102]['options']['A'] == 'Some energy is abosrbed'
print('PASS Kinetics I PDF p.11 Q102–103, printed wording, typo and same-page answer grid')
