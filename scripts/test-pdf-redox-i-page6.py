#!/usr/bin/env python3
"""Redox Reactions I printed PDF p.6 Q67–79, p.7 key grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_i_page6_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_I_PAGE6_PRINTED_KEYS == 'BDCACCDCDAABA'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 89
assert set(printed.REDOX_I_PAGE6_REPAIRS) == set(range(67, 80))
for n in range(67, 80):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    stem, options = q['question_text'], list(q['options'].values())
    assert (stem, options) == printed.REDOX_I_PAGE6_REPAIRS[n], n
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.REDOX_I_PAGE6_PRINTED_KEYS[n-67], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'\xrightarrow[\mathrm{Water}]{\mathrm{dilution\,with}}' in source[67]['options']['C']
assert r'\frac12\mathrm{H_2}' in source[69]['options']['C']
assert r'\frac12\mathrm{Cl_2}' in source[69]['options']['D']
assert source[71]['options']['C'] == 'Both the above'  # as printed despite conceptual ambiguity
assert r'\mathrm{CrO_4^{2-}}\rightarrow\mathrm{Cr_2O_7^{2-}}' in source[76]['options']['A']
assert source[78]['options']['A'].count(r'\mathrm{CrO_2^-}') == 1
assert r'\mathrm{CrO_2^{-1}}' in source[78]['options']['D']
assert all(r'\n' not in source[n-1]['question_text'] for n in range(67, 80))
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 769 and manifest['figures_assigned_to_answer_choices'] == 568
print('PASS Redox I PDF p.6 Q67–79, p.7 keys, charged redox equations and printed fractions')
