#!/usr/bin/env python3
"""Redox Reactions I PDF p.2 Q1–18 and p.7 printed answer grid."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_i_page2_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_I_PAGE2_PRINTED_KEYS == 'BCBCCBACDABBAABAAD'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 89
reviewed_rows = {
 3: 'eec00ea7b460ed4bc89cfee26558f947c65486e7953c4c8ea7c4100930c52c0b',
 6: '7c3b4e758162307235a96a38ad8537fd943fc79e48c9e502c7e648a52f731cd3',
 7: 'a4f426dae11680ad2ebfdb342203ee7088b89c25da07312c24b6fbf58aef0bb0',
 9: '561e7782acd7bad810cfa2c822667f2c00ae0627c6660813c6753f961802f933',
 10: 'f59722421a8ff8a2b5823a327b52bf3937e4fd4c1c9ba0be8150314c0b97db39',
 13: 'daa7ce1b8527a5d09f738c1103fbfd929a4af5dcdfc6735331ea2178c263a49c',
}
assert set(reviewed_rows) | set(printed.REDOX_I_PAGE2_REPAIRS) == set(range(1, 19))
for n in range(1, 19):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.REDOX_I_PAGE2_PRINTED_KEYS[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.REDOX_I_PAGE2_REPAIRS:
        assert (stem, options) == printed.REDOX_I_PAGE2_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert source[7]['options']['D'].endswith(r'$-\frac12$')
assert '−4' not in source[11]['question_text']
assert source[17]['options']['C'] == r'$\mathrm{NiF_6^{2-}}$'
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 686
print('PASS Redox I PDF p.2 Q1–18, printed keys and repaired chemistry notation')
