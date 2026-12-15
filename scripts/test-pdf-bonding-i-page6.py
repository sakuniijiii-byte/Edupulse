#!/usr/bin/env python3
"""Chemical Bonding I PDF p.6 Q58–76 and p.9 printed key."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_i_page6_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_I_PAGE6) == [n for n in range(58, 77) if n not in (67, 69)]
assert module.BONDING_I_PAGE6_PRINTED_KEYS == 'AACCBDACDDDDD CBAACB'.replace(' ', '')
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())['questions']
for n in range(58, 77):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    if n in module.BONDING_I_PAGE6:
        assert (q['question_text'], list(q['options'].values())) == module.BONDING_I_PAGE6[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.BONDING_I_PAGE6_PRINTED_KEYS[n-58] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert all(r'\pi2p_' in o for o in source[73]['options'].values())
assert source[75]['options']['C'] == r'$-\frac{1}{2}$'
assert 'nuclie' in source[66]['options']['B']  # publisher wording
print('PASS Chemical Bonding I p.6 Q58–76 charged species, orbitals, fractions and keys')
