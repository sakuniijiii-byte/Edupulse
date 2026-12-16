#!/usr/bin/env python3
"""Redox Reactions II PDF p.9 Q11–12 and the complete 12-answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_ii_page9_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_II_PRINTED_KEY == 'BCBBADDDAADC'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex2.json').read_text())['questions']
assert len(source) == len(bank) == len(printed.REDOX_II_PRINTED_KEY) == 12
assert set(printed.REDOX_II_PAGE9_REPAIRS) == {11, 12}
for n, (q, live) in enumerate(zip(source, bank), 1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == printed.REDOX_II_PRINTED_KEY[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o'], n
    if n < 11:
        continue
    assert q['page'] == live['sourcePage'] == 9
    assert (q['question_text'], list(q['options'].values())) == printed.REDOX_II_PAGE9_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{Cr_2O_7^{2-}}' in source[10]['question_text']
assert r'\frac{c}{2}\mathrm{H_2O}_{(\ell)}' in source[10]['question_text']
assert source[10]['options']['D'] == '1, 3, 8'
assert r'\n' not in source[10]['question_text']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 718 and manifest['figures_assigned_to_answer_choices'] == 521
print('PASS Redox II PDF p.9 Q11–12 and complete 12-answer grid')
