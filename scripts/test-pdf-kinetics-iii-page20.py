#!/usr/bin/env python3
"""Printed Kinetics III PDF p.20 Q34–35 and complete 35-question answer grid."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex3.json').read_text())['questions']
assert len(source) == len(bank) == 35
expected = {
    34: ('Given below are two statements:\n'
         'Statement I : Order of reaction can be zero or\nfractional.\n'
         'Statement II : We can not determine order\nfrom balanced chemical equation except\nelementary reactions.\n'
         'In the light of the above statements, choose the\ncorrect answer from the options given below:',
         ['Both Statement I and Statement II are\ncorrect.',
          'Statement I is correct and Statement II is\nincorrect.',
          'Statement I is incorrect and Statement II is\ncorrect.',
          'Both Statement I and Statement II are\nincorrect.']),
    35: ('Given below are two statements:\n'
         'Statement I : Only those collisions in which\nmolecules have correct orientation and sufficient\nenergy lead to compound formation.\n'
         'Statement II : Threshold energy = Activation\nenergy + energy possessed by reacting species.\n'
         'In the light of the above statements, choose the\ncorrect answer from the options given below:',
         ['Both Statement I and Statement II are\ncorrect.',
          'Statement I is correct and Statement II is\nincorrect.',
          'Statement I is incorrect and Statement II is\ncorrect.',
          'Both Statement I and Statement II are\nincorrect.']),
}
for n, (stem, choices) in expected.items():
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 20
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o'] == choices
    assert q['correct_answer'] == 'A' and live['a'] == 1 and live['acceptedCorrect'] == [0]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert ''.join(q['correct_answer'] for q in source[:15]) == 'BBCCBBAADBCCDAD'
assert ''.join(q['correct_answer'] for q in source[15:30]) == 'BCACCCACDBCADDA'
assert ''.join(q['correct_answer'] for q in source[30:]) == 'BABAA'
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 695
print('PASS Kinetics III p.20 Q34–35 and complete 35-key printed grid')
