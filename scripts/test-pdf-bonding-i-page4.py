#!/usr/bin/env python3
"""Chemical Bonding I p.4 Q29–40, p.9 keys and Practice bank."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_i_page4_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_I_PAGE4) == list(range(29, 41))
assert module.BONDING_I_PAGE4_PRINTED_KEYS == 'BCBBDAACDBDD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())['questions']
for n in range(29, 41):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_I_PAGE4[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.BONDING_I_PAGE4_PRINTED_KEYS[n-29] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[29]['options']['C'] == r'$s,p_x,p_y,p_z,d_{z^2}$'
assert r'\mathrm{ICl_4}^{-}' in source[31]['question_text']
assert '\nList II:' in source[34]['question_text'] and r'\nList II:' not in source[34]['question_text']
assert source[37]['options']['D'] == r'$\mathrm{ICl_4}^{\ominus}$'
print('PASS Chemical Bonding I p.4 Q29–40 orbital axes, matching table and printed keys')
