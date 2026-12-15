#!/usr/bin/env python3
"""Source-to-published-bank regression for Atomic Structure I PDF pp. 8–11."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('quantum_pages', ROOT / 'scripts/pdf_atomic_quantum_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert len(module.ATOMIC_QUANTUM_OVERRIDES) == 18
keys = {94:'A',98:'A',101:'D',102:'A',104:'B',111:'D',118:'A',119:'D',
        120:'C',121:'B',122:'C',123:'D',124:'A',126:'B',127:'C',128:'B',129:'C',132:'A'}
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex1.json').read_text())['questions']
for number, (stem, options) in module.ATOMIC_QUANTUM_OVERRIDES.items():
    q, live = source[number - 1], bank[number - 1]
    assert q['question_number'] == live['no'] == number
    assert q['page'] == live['sourcePage'] == (8 if number < 107 else 9 if number < 118 else 10 if number < 131 else 11)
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
# The orbital-box artwork is one crop per printed choice; Q117 is a single
# stem diagram and must not be copied into an answer card.
for number in (112, 113, 131):
    q, live = source[number-1], bank[number-1]
    assert q['correct_answer'] == {112:'B', 113:'A', 131:'C'}[number]
    assert q['page'] == live['sourcePage'] == (9 if number < 120 else 11)
    assert q['option_figures'] == {letter:[f'Q{number}_fig{i}.png']
                                   for i,letter in enumerate('ABCD',1)}
    assert all(len(v) == 1 for v in live['optionImages'])
    assert not live['img']
    assert list(q['options'].values()) == (['[He]']*4 if number == 113 else ['']*4)
q, live = source[116], bank[116]
assert q['figures'] == ['Q117_fig1.png'] and q['option_figures'] is None
assert len(live['img']) == 1 and not any(live['optionImages'])
assert source[110]['options']['D'] == r'$\sum_{\ell=0}^{\ell=n-1}2(2\ell+1)$'
assert source[131]['question_text'].endswith(r'$m=0;\ s=+\frac12$ are :-')
print('PASS: 18 PDF-checked Atomic Structure quantum rows and 4 diagram rows match source and bank')
