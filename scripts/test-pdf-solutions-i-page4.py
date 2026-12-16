#!/usr/bin/env python3
"""Solutions Exercise I PDF p.4 Q32–44 and corresponding printed p.9 keys."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page4_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE4_PRINTED_KEYS == 'CBADAAABADCBB'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE4_REPAIRS) == {32,33,38,39,40,41,44}
for n in range(32, 45):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE4_PRINTED_KEYS[n-32], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE4_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE4_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[38]['options']['A'] == r'$P_S=\frac{P_0}{N_2}$'
assert source[38]['options']['D'] == r'$\frac{P_0-P_S}{P_S}=\frac{N_1}{N_1+N_2}$'
assert [source[39]['options'][c] for c in 'ABCD'] == [r'$\frac{2}{3}$',r'$\frac{1}{3}$',r'$\frac{1}{2}$',r'$\frac{3}{2}$']
assert '212°C' in source[43]['question_text'] and '2120C' not in source[43]['question_text']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 769 and manifest['figures_assigned_to_answer_choices'] == 568
print('PASS Solutions I PDF p.4 Q32–44, vapour-pressure expressions and printed keys')
