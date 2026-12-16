#!/usr/bin/env python3
"""Solutions Exercise II printed pp.10–12 Q1–25 and entire answer grid."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(page):
    name = f'pdf_solutions_ii_page{page}_overrides'
    spec = importlib.util.spec_from_file_location(name, ROOT / f'scripts/{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
p10,p11,p12 = [load(i) for i in (10,11,12)]
key = ''.join(p10.SOLUTIONS_II_PRINTED_KEY_ROWS)
assert p10.SOLUTIONS_II_PRINTED_KEY_ROWS == ('CDACBAADBBCACAC','DBACACADAD')
assert len(key) == 25
source = json.loads((ROOT / 'data/chemistry-solutions-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex2.json').read_text())['questions']
assert len(source) == len(bank) == 25
assert set(p10.SOLUTIONS_II_PAGE10_REPAIRS) == {1,2,3,4,7,10}
assert set(p11.SOLUTIONS_II_PAGE11_REPAIRS) == {11,13,14,15,16,20,21}
assert set(p12.SOLUTIONS_II_PAGE12_REPAIRS) == {24,25}
repairs = p10.SOLUTIONS_II_PAGE10_REPAIRS | p11.SOLUTIONS_II_PAGE11_REPAIRS | p12.SOLUTIONS_II_PAGE12_REPAIRS
for n,(q,live) in enumerate(zip(source,bank),1):
    assert q['question_number'] == live['no'] == n
    expected_page = 10 if n <= 10 else 11 if n <= 22 else 12
    assert q['page'] == live['sourcePage'] == expected_page
    assert q['correct_answer'] == key[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem,options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in repairs: assert (stem,options) == repairs[n], n
    assert len(options) == 4 and not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[7]['options']['D'] == r'$\frac{d\ln P}{dT}=\frac{\Delta H_v}{RT^2}$'
assert source[5]['options']['C'].endswith('benezene and toluene')  # source spelling retained
assert source[23]['question_text'].count(' | ') == 5
assert 'HCHO | $1.83\\times10^{-5}$' in source[23]['question_text']
assert source[23]['options']['A'] == r'Ar < $\mathrm{CO_2}$ < $\mathrm{CH_4}$ < HCHO'
assert source[24]['options']['D'] == '0.858 m'
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 715 and manifest['figures_assigned_to_answer_choices'] == 520
print('PASS Solutions II PDF pp.10–12 Q1–25, gas table, fractions and printed answer grid')
