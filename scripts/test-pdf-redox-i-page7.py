#!/usr/bin/env python3
"""Redox Reactions I PDF p.7 Q80–89 and complete printed 89-answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_i_page7_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_I_PRINTED_KEY_ROWS == (
 'BCBCCBACDABBAAB', 'AADCCDAAADCDAAA', 'DCDDDABAABBBBAB',
 'ACADACCCAACBBBB', 'DACCAABDCACCDCD', 'AABABACAACDDCB',
)
keys = ''.join(printed.REDOX_I_PRINTED_KEY_ROWS)
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex1.json').read_text())['questions']
assert len(keys) == len(source) == len(bank) == 89
assert set(printed.REDOX_I_PAGE7_REPAIRS) == set(range(80, 90))
for n, (q, live) in enumerate(zip(source, bank), 1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == keys[n-1], n
    assert live['a'] == 'ABCD'.index(keys[n-1])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o'], n
    if n < 80:
        continue
    assert q['page'] == live['sourcePage'] == 7
    assert (q['question_text'], list(q['options'].values())) == printed.REDOX_I_PAGE7_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert 'x, y, z, a, b' in source[79]['question_text']
assert source[79]['options']['B'] == '1, 14, 6, 2, 7'
assert r'\mathrm{MnO_4^-}+8\mathrm{H^+}+n\,\mathrm{e^-}' in source[83]['question_text']
assert r'\mathrm{C_2O_4^{2-}}' in source[86]['question_text']
assert source[87]['options']['C'] == r'$2\mathrm{e^-}$'
assert all(r'\n' not in source[n-1]['question_text'] for n in range(80, 90))
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 751 and manifest['figures_assigned_to_answer_choices'] == 557
print('PASS Redox I PDF p.7 Q80–89, complete printed 89-answer grid and charged half-reactions')
