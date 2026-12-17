#!/usr/bin/env python3
"""Redox Reactions II PDF p.8 Q1–10 and p.9 printed keys."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_ii_page8_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_II_PAGE8_PRINTED_KEYS == 'BCBBADDDAA'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex2.json').read_text())['questions']
assert len(source) == len(bank) == 12
assert set(printed.REDOX_II_PAGE8_REPAIRS) == set(range(1, 11))
for n in range(1, 11):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 8
    stem, options = q['question_text'], list(q['options'].values())
    assert (stem, options) == printed.REDOX_II_PAGE8_REPAIRS[n], n
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.REDOX_II_PAGE8_PRINTED_KEYS[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[3]['options']['B'] == '2, 5, 16'
assert source[4]['question_text'].count(r'\rightarrow') == 3
assert source[4]['question_text'].count(r'\xrightarrow{\Delta}') == 1
assert r'\mathrm{H^\oplus}' in source[4]['question_text']
assert source[6]['options']['D'] == r'$\frac{\mathrm{Mol.wt}}4$'
assert source[8]['options']['A'] == r'$\mathrm{Cl_2},\ \mathrm{ClO_2^-},\ \mathrm{ClO_3^-},\ \mathrm{S_8}$'
assert r'+4\mathrm{H_2O}_{(\ell)}' in source[9]['options']['C']  # printed, not chemically rebalanced
assert all(r'\n' not in source[n-1]['question_text'] for n in range(1, 11))
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 695 and manifest['figures_assigned_to_answer_choices'] == 503
print('PASS Redox II PDF p.8 Q1–10, p.9 keys and source-printed reactions/charges')
