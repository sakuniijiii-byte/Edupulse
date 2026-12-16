#!/usr/bin/env python3
"""Solutions Exercise I PDF p.2 Q1–18, including the p.9 printed answer cells."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page2_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE2_PRINTED_KEYS == 'CDDDCDDCBBCCBABBBB'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE2_REPAIRS) == {5, 12, 13, 14}
for n in range(1, 19):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE2_PRINTED_KEYS[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE2_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE2_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[11]['options']['C'].endswith('KCl Solution')  # publisher's capital S
assert source[12]['options']['A'] == r'$\frac{8}{15}$'
assert source[12]['options']['D'] == '1.0'
assert source[13]['question_text'].endswith('benzene is:-')
assert source[13]['options']['D'] == r'$\frac{1}{3}$'
assert source[4]['question_text'].count(r'\mathrm{C_3H_5(OH)_3}') == 1
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 757 and manifest['figures_assigned_to_answer_choices'] == 561
print('PASS Solutions I PDF p.2 Q1–18, corrected fractions and p.9 printed keys')
