#!/usr/bin/env python3
"""Chemical Bonding I printed p.3 Q15–28, p.9 keys and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_i_page3_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_I_PAGE3) == list(range(15, 29))
assert module.BONDING_I_PAGE3_PRINTED_KEYS == 'BACDADBBACBCAA'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())['questions']
for n in range(15, 29):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_I_PAGE3[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.BONDING_I_PAGE3_PRINTED_KEYS[n-15] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert '(c) $\\mathrm{CH_3}^{+}$' in source[15]['question_text']
assert source[19]['question_text'] == r'The shape of $\mathrm{IF_4}^{+}$ will be :-'
assert r'\mathrm{CO_3}^{2-}' in source[22]['options']['D']
assert all(r'\mathrm{ClO_'+str(i)+r'}^{-}' in source[23]['question_text'] for i in (2, 3, 4))
print('PASS Chemical Bonding I p.3 Q15–28 charged ions, shapes and printed keys')
