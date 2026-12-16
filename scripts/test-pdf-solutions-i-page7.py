#!/usr/bin/env python3
"""Solutions Exercise I PDF p.7 Q73–87 and corresponding printed p.9 keys."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page7_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE7_PRINTED_KEYS == 'ABDBBBBDCBBBBCC'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE7_REPAIRS) == {76,80,82,83,85,87}
for n in range(73, 88):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 7
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE7_PRINTED_KEYS[n-73], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE7_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE7_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[79]['options']['D'] == r'$\frac{1}{3}$'
assert r'\rightleftharpoons\frac{1}{2}' in source[84]['question_text']
assert ':-/' not in source[84]['question_text']
assert r'\mathrm{Na_2SO_4}' in source[86]['question_text']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 717 and manifest['figures_assigned_to_answer_choices'] == 533
print('PASS Solutions I PDF p.7 Q73–87, phenol association and printed keys')
