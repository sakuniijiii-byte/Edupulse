#!/usr/bin/env python3
"""Solutions Exercise III PDF pp.13–14 Q1–22 and full printed p.19 key grid."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(page):
    name = f'pdf_solutions_iii_page{page}_overrides'
    spec = importlib.util.spec_from_file_location(name, ROOT / f'scripts/{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
p13,p14 = load(13),load(14)
key = ''.join(p13.SOLUTIONS_III_PRINTED_KEY_ROWS)
assert p13.SOLUTIONS_III_PRINTED_KEY_ROWS == (
    'BABBCABDACCBCBB','ACDCACCBDADDDAB','DCDBCDACCCBCCAB',
    'CBBABDCACCAACBB','CABCA')
assert len(key) == 65
source = json.loads((ROOT / 'data/chemistry-solutions-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex3.json').read_text())['questions']
assert len(source) == len(bank) == 65
assert set(p13.SOLUTIONS_III_PAGE13_REPAIRS) == {1,2,3,4,6,7,9}
assert set(p14.SOLUTIONS_III_PAGE14_REPAIRS) == {11,14,15,16,18,20,21}
repairs = p13.SOLUTIONS_III_PAGE13_REPAIRS | p14.SOLUTIONS_III_PAGE14_REPAIRS
for n,(q,live) in enumerate(zip(source,bank),1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == key[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    if n > 22: continue
    assert q['page'] == live['sourcePage'] == (13 if n <= 10 else 14)
    stem,opts = q['question_text'],list(q['options'].values())
    assert stem == live['q'] and opts == live['o'], n
    if n in repairs: assert (stem,opts) == repairs[n], n
    assert len(opts) == 4 and not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[6]['options']['B'] == r'$p_B+x_A(p_A-p_B)$'
assert source[17]['options']['D'] == r'Plot of $p_{\mathrm{total}}$ versus $X_A$ is non linear'
assert r'$P=X_A(P_A^0-P_B^0)+P_B^0$' in source[19]['question_text']
assert 'in/mixture' not in source[20]['question_text']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 715 and manifest['figures_assigned_to_answer_choices'] == 524
print('PASS Solutions III PDF pp.13–14 Q1–22 and all 65 printed keys')
