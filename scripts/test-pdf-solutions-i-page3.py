#!/usr/bin/env python3
"""Solutions Exercise I PDF p.3 Q19–31 and p.9 printed answer cells."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page3_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE3_PRINTED_KEYS == 'DAADADBBACDBD'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE3_REPAIRS) == {22, 24, 30, 31}
for n in range(19, 32):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE3_PRINTED_KEYS[n-19], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE3_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE3_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert 'dissolved is 1000 gm of solution' in source[21]['question_text']  # source typo retained
assert source[23]['options']['D'] == '5%'
assert source[25]['options']['B'] == r'$3.8 \times 10^{-3}$'
assert source[29]['question_text'].startswith('If $P_A^0$ and $P_B^0$')
assert source[30]['options']['D'] == r'$\frac{P_A^0X_A}{P_S}$'
assert all(source[30]['options'][l].count(r'\frac') == 1 for l in 'BCD')
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 716 and manifest['figures_assigned_to_answer_choices'] == 516
print('PASS Solutions I PDF p.3 Q19–31, Q31 formula choices and p.9 printed keys')
