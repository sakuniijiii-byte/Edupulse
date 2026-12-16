#!/usr/bin/env python3
"""Printed Mole Concept Exercise I PDF p.3 Q17–32 and p.6 key."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_i_page3_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_I_PAGE3_PRINTED_KEYS == 'DDADACBBCCACBABB'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 65
# Seven unmodified source-reviewed rows: whole stem and ordered answer texts.
reviewed_rows = {
 18: '467cd9c384a3275a0d5f5d5eb49234d972ec51f446b47e17ef868d140705b7f0',
 19: '4c298c04f9165b82314a83447d13ae4091de1beb5406177006917acdd26d013c',
 20: '374940bc784e2dce80ffa62217d9a34b0415b288e71878fefd00c21149fef96a',
 24: '224f1fb258415c6e64072ab917b0fc42dd34d32c57e1e68a2c51d7acb1fc8ed8',
 28: 'ac18ddd2da17caac22a2b2e299be8ca48bc4d8e3101f9e9c5a183c01497bc689',
 30: '916381b7da75493181eab70a8130a78ed66f3d968f991acce2dd15b9e2755391',
 31: '793a2ba2464ad56725efd3517aa81d6aa999a236ebd9110dbbfdde41351467ca',
}
assert set(reviewed_rows) | set(printed.MOLE_I_PAGE3_REPAIRS) == set(range(17, 33))
for n in range(17, 33):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_I_PAGE3_PRINTED_KEYS[n-17], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_I_PAGE3_REPAIRS:
        assert (stem, options) == printed.MOLE_I_PAGE3_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert r'${}^{12}_{6}\mathrm C$' in source[21]['question_text']
assert source[22]['options']['A'] == r'$1.43\times10^{26}$'
assert source[28]['options']['B'] == '23600' and source[28]['options']['D'] == r'$\frac{100\times59}{0.4}$'
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 721
print('PASS Mole Concept I PDF p.3 Q17–32, all keys and restored isotopes, powers and ratios')
