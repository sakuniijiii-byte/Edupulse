#!/usr/bin/env python3
"""Bonding Exercise I printed pp.8–9 Q91–115 and p.9 answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def load(page):
    spec = importlib.util.spec_from_file_location(f'page{page}', ROOT / f'scripts/pdf_bonding_i_page{page}_overrides.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
p8, p9 = load(8), load(9)
assert sorted(p8.BONDING_I_PAGE8) == list(range(91, 107))
assert sorted(p9.BONDING_I_PAGE9) == list(range(107, 116))
assert p8.BONDING_I_PAGE8_PRINTED_KEYS == 'BDBACCDBCACBADCA'
assert p9.BONDING_I_PAGE9_PRINTED_KEYS == 'BADDDCADD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())['questions']
for n in range(91, 116):
    rows, keys, first, page = (p8.BONDING_I_PAGE8, p8.BONDING_I_PAGE8_PRINTED_KEYS, 91, 8) if n <= 106 else (p9.BONDING_I_PAGE9, p9.BONDING_I_PAGE9_PRINTED_KEYS, 107, 9)
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == page
    assert (q['question_text'], list(q['options'].values())) == rows[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == keys[n-first] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[98]['options']['C'] == r'$\mathrm{K}^{+}$ and $[\mathrm{HF_2}]^{-}$'
assert all(r'\mathrm{SO_4}^{2-}' in source[99]['options'][label] for label in 'CD')
assert all(r'\mathrm{' in choice and r'^{-}' in choice for choice in source[113]['options'].values())
assert all(choice.count(r'^{+}') == 5 for choice in source[114]['options'].values())
print('PASS Chemical Bonding I pp.8–9 Q91–115 ions, charges, volatility and printed answer grid')
