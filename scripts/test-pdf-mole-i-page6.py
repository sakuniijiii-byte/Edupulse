#!/usr/bin/env python3
"""Mole Concept I PDF p.6 Q60–65 and complete 65-question printed key."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_i_page6_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_I_PAGE6_PRINTED_KEYS == 'CABBDC'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 65
reviewed_rows = {
 60: '0ef313cb324a8112bfd676d9ef530435f597259382f1ef353d5f2a4d5f52ea41',
 64: 'e76fc258768b0ef34b7d6b8d27bf452c7bc7f725c813dc26dec52f8ec16ffe71',
 65: '5c8af7416d447aea2131be7fa3b13e4f5e43b447e8d4131e1949e8a3468c7886',
}
assert set(reviewed_rows) | set(printed.MOLE_I_PAGE6_REPAIRS) == set(range(60, 66))
for n in range(60, 66):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_I_PAGE6_PRINTED_KEYS[n-60], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_I_PAGE6_REPAIRS:
        assert (stem, options) == printed.MOLE_I_PAGE6_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
# Every cell of the five printed key-grid rows on this page, not just Q60–65.
printed_key_rows = [
    'CDDABBCCADAABBC', 'ADDADACBBCCACBA', 'BBCBDDBDDCBCCAC',
    'ACDCBBDBBDDBBCC', 'ABBDC',
]
for start, expected in zip((0, 15, 30, 45, 60), printed_key_rows):
    assert ''.join(q['correct_answer'] for q in source[start:start+len(expected)]) == expected
    assert ''.join('ABCD'[q['a']-1] for q in bank[start:start+len(expected)]) == expected
assert r'$\mathrm{X_2}$' in source[60]['question_text']
assert 'same temperature' in source[60]['question_text']
assert r'\mathrm{CH_2=CH_2}\rightarrow' in source[61]['question_text']
assert r'\mathrm{BaCl_2}' in source[62]['question_text']
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 751
print('PASS Mole Concept I p.6 Q60–65, restored formulae and complete 65-key printed grid')
