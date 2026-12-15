#!/usr/bin/env python3
"""Chemical Equilibrium II PDF pp.9–10 Q1–13 versus printed key and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex2.json').read_text())['questions']
assert len(source) == len(bank) == 13
for page, start, stop in [(9, 1, 8), (10, 9, 13)]:
    spec = importlib.util.spec_from_file_location('source', ROOT / f'scripts/pdf_equilibrium_ii_page{page}_overrides.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    checked = getattr(module, f'EQUILIBRIUM_II_PAGE{page}')
    keys = getattr(module, f'EQUILIBRIUM_II_PAGE{page}_PRINTED_KEYS')
    assert sorted(checked) == list(range(start, stop+1))
    assert len(keys) == stop-start+1
    for n in range(start,stop+1):
        q, live = source[n-1], bank[n-1]
        assert q['question_number'] == live['no'] == n
        assert q['page'] == live['sourcePage'] == page
        assert (q['question_text'], list(q['options'].values())) == checked[n]
        assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
        assert q['correct_answer'] == keys[n-start] == 'ABCD'[live['a']-1]
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[4]['options']['A'] == r'$\frac{K_2K_3^3}{K_1}$'
assert source[8]['options']['A'] == r'$p=n_1\frac{RT}{V}+n_2\frac{RT}{V}+n_3\frac{RT}{V}$'
assert source[1]['options']['D'] == r'$K_p=\frac1{K_p^\prime}$'
print('PASS Chemical Equilibrium II Q1–13 PDF pages and printed key, equations and choices')
