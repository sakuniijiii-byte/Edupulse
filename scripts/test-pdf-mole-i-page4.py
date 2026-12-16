#!/usr/bin/env python3
"""Mole Concept I printed PDF p.4 Q33–44; source/Practice and p.6 key."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_i_page4_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_I_PAGE4_PRINTED_KEYS == 'CBDDBDDCBCCA'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 65
# Complete visually reviewed, already-correct stem/choice rows are pinned too.
reviewed_rows = {
 33: '9919ece76ae9961eda0af65ff1b87484ec9b51901b46ccab2b4ee4def42fb5b6',
 38: '4ab8231d4ed2ce957ab712c3276db58459a5b16f30e1a5b43980c620ed28f465',
 40: '4416c491f8715a310c4c1c1ce3dda2456a896caab45980cc018bf1af69256e9d',
 41: '6c549a47de02924f4f5507a0d394c11d6d5dcbddd057d2076a6d5b370c90cc93',
 44: '4e32d9fcb7b6dc3c00dcc6385aa9187b5c91a73897653d20f394b94684a4cda9',
}
assert set(reviewed_rows) | set(printed.MOLE_I_PAGE4_REPAIRS) == set(range(33, 45))
for n in range(33, 45):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_I_PAGE4_PRINTED_KEYS[n-33], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_I_PAGE4_REPAIRS:
        assert (stem, options) == printed.MOLE_I_PAGE4_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert r'\frac32' in source[33]['question_text']
assert source[34]['options']['A'].count(r'\frac') == 2
assert source[34]['options']['D'].count(r'\frac') == 1
assert r'\mathrm{Ba_3(PO_4)_2}' in source[38]['question_text']
assert source[41]['options']['C'] == r"'$\mathrm{SO_2}$' will remain in excess"
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 711
print('PASS Mole Concept I PDF p.4 Q33–44, p.6 key and reconstructed reactions/fractions')
