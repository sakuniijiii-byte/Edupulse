#!/usr/bin/env python3
"""Mole Concept III PDF p.12 Q25–27 and its complete 27-answer grid."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_iii_page12_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_III_PRINTED_KEY_ROWS == ('DCBACADDABACBDB', 'DCBDDAABCDCD')
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex3.json').read_text())['questions']
keys = ''.join(printed.MOLE_III_PRINTED_KEY_ROWS)
assert len(source) == len(bank) == len(keys) == 27
reviewed_rows = {
 25: '3ccf38c6022e1ce3692dfaf5a094c20614737fccc2d2ee271fc386b909f802f5',
 27: 'b4cddd0ba072d7a5c4bcb69fbe35de20cd757c386146264eecbb75116eb8dec9',
}
assert set(reviewed_rows) | set(printed.MOLE_III_PAGE12_REPAIRS) == {25, 26, 27}
for n, (q, live) in enumerate(zip(source, bank), 1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == keys[n-1], n
    assert live['a'] == 'ABCD'.index(keys[n-1])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o'], n
    if n < 25:
        continue
    assert q['page'] == live['sourcePage'] == 12
    stem, options = q['question_text'], list(q['options'].values())
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_III_PAGE12_REPAIRS:
        assert (stem, options) == printed.MOLE_III_PAGE12_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert r'\mathrm{mol^{-1}}' in source[25]['question_text']
assert source[26]['options']['D'] == '8 g $\\mathrm{H}_{2}$'
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 707
print('PASS Mole Concept III PDF p.12 Q25–27 and all 27 printed keys')
