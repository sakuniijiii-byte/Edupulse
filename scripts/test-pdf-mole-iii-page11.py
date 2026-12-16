#!/usr/bin/env python3
"""Mole Concept III PDF p.11 Q13–24, p.12 key and both bank formats."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_iii_page11_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_III_PAGE11_PRINTED_KEYS == 'BDBDCBDDAABC'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex3.json').read_text())['questions']
assert len(source) == len(bank) == 27
reviewed_rows = {
 14: '6c9ad1dd8c36516f4e66ce5aad0637dd4fac26db0c38624a8ab0f87e0e7a3bc7',
 16: 'f08e8b887a2935ac1fdd750ba441979edc4618683bd301bb2f76d64963b68f39',
 18: 'c930d5e3670a89c71cde2fd60241dcecaf12bbac5bf2dde5db09abc8f816e132',
 19: '77e367b99936ed2f446ae1d982f10449b4db4ff98ea1a188c4a2e178098e1ef1',
 20: '1124377df0e50ad80a435d288d468b95f2ebd5f1925bb0d1affbde8e3c60afcb',
 21: '64c7d7e83b4a27d9cffaf16cc265c7cb7540599ead9ddff97a7977ce4cddd1ca',
 24: 'db97b4473793b89fdf19223d24ad4f77ca32c19e6cd40267e5cbc9a574ac529c',
}
assert set(reviewed_rows) | set(printed.MOLE_III_PAGE11_REPAIRS) == set(range(13, 25))
for n in range(13, 25):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 11
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_III_PAGE11_PRINTED_KEYS[n-13], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_III_PAGE11_REPAIRS:
        assert (stem, options) == printed.MOLE_III_PAGE11_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert source[12]['options']['B'] == r'$\mathrm{CHCl_3}$'
assert r'2\mathrm{Na}+2\mathrm{H_2O}\rightarrow' in source[14]['question_text']
assert source[16]['options']['C'] == r'$2\times10^{-2}N_A$'
assert source[21]['options']['A'] == r'$3.0\times10^{-23}\,\mathrm{cm^3}$'
assert r'\mathrm{PbCl_2}+\mathrm{H_2O}' in source[22]['question_text']
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 721
print('PASS Mole Concept III p.11 Q13–24, p.12 keys and restored equations/units')
