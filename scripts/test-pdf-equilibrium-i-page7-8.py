#!/usr/bin/env python3
"""Chemical Equilibrium I PDF pp.7–8 Q53–65 vs printed keys and Practice."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex1.json').read_text())['questions']
for page, start, stop in [(7, 53, 62), (8, 63, 65)]:
    spec = importlib.util.spec_from_file_location('source', ROOT / f'scripts/pdf_equilibrium_i_page{page}_overrides.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    checked = getattr(module, f'EQUILIBRIUM_I_PAGE{page}')
    keys = getattr(module, f'EQUILIBRIUM_I_PAGE{page}_PRINTED_KEYS')
    assert sorted(checked) == list(range(start,stop+1))
    for n in range(start,stop+1):
        q, live = source[n-1], bank[n-1]
        assert q['question_number'] == live['no'] == n
        assert q['page'] == live['sourcePage'] == page
        assert (q['question_text'], list(q['options'].values())) == checked[n]
        assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
        assert q['correct_answer'] == keys[n-start] == 'ABCD'[live['a']-1]
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{H_2O}(\ell)' in source[63]['question_text']
assert r'\mathrm{N_2O_4}(g)' in source[60]['question_text']
print('PASS Chemical Equilibrium I pp.7–8 Q53–65 printed keys and reaction notation')
