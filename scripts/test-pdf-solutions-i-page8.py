#!/usr/bin/env python3
"""Solutions Exercise I PDF p.8 Q88–102 and p.9 printed keys."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page8_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE8_PRINTED_KEYS == 'CCCBBBDCBAADDDD'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE8_REPAIRS) == {89,91,92,93,94,95,96,98,99,100,102}
for n in range(88, 103):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 8
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE8_PRINTED_KEYS[n-88], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE8_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE8_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[94]['options']['D'] == r'$\frac{P_1}{P_1+P_2}=\frac{P_2}{P_1+P_2}$'  # printed distractor
assert [source[98]['options'][c] for c in 'ABCD'] == [
    r'$M_{\mathrm{normal}}(1+2\alpha)^{-1}$',
    r'$M_{\mathrm{normal}}(1+3\alpha)^{-1}$',
    r'$M_{\mathrm{normal}}(1+\alpha)^{-1}$',
    r'$M_{\mathrm{normal}}(1+4\alpha)^{-1}$']
assert [source[101]['options'][c] for c in 'ABCD'] == ['0°C','Above 0°C','1°C','Below 0°C']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 685 and manifest['figures_assigned_to_answer_choices'] == 500
print('PASS Solutions I PDF p.8 Q88–102, electrolytes, Q99 factors and printed keys')
