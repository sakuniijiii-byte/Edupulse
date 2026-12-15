#!/usr/bin/env python3
"""Atomic Structure III PDF p.18 Q36–44 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_iii_page18_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.ATOMIC_III_PAGE18) == list(range(36, 45))
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex3.json').read_text())['questions']
for n in range(36, 45):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 18
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_III_PAGE18[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_III_PAGE18_PRINTED_KEYS[n-36] == 'ABCD'[live['a']-1]
    if n != 36:
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
q, live = source[35], bank[35]
assert q['figures'] == ['Q36_fig1.png'] and not q['option_figures']
assert live['img'] == ['pdf-figures/chemistry-atomic-structure-ex3-Q36_fig1.png']
assert not any(live['optionImages'])
assert r'9\times10^{-28}' in source[37]['question_text']
assert source[39]['options']['B'] == r'${}_{35}X^{81}$'
assert source[42]['correct_answer'] == 'A'  # Keep the source key despite conceptual ambiguity.
print('PASS Atomic Structure III PDF p.18 Q36–44 graph, mass exponent, isotope stacks and keys')
