#!/usr/bin/env python3
"""Solutions Exercise I PDF p.9 Q103–109 and full 109-cell printed key."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(page):
    name = f'pdf_solutions_i_page{page}_overrides'
    spec = importlib.util.spec_from_file_location(name, ROOT / f'scripts/{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
printed = load(9)
rows = [getattr(load(p), f'SOLUTIONS_I_PAGE{p}_PRINTED_KEYS') for p in range(2, 10)]
key = ''.join(rows)
assert rows[-1] == 'CBABBAB'
assert len(key) == 109
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == len(key) == 109
assert set(printed.SOLUTIONS_I_PAGE9_REPAIRS) == {103,104,105,108,109}
for n, (q, live) in enumerate(zip(source, bank), 1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == key[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o'], n
    if n < 103:
        continue
    assert q['page'] == live['sourcePage'] == 9
    if n in printed.SOLUTIONS_I_PAGE9_REPAIRS:
        assert (q['question_text'], list(q['options'].values())) == printed.SOLUTIONS_I_PAGE9_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[102]['options']['C'].startswith('0.1M $\\mathrm{Na_2SO_4}$')
assert source[108]['options']['D'] == r'$\mathrm{Al_2(SO_4)_3}$'
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 711 and manifest['figures_assigned_to_answer_choices'] == 511
print('PASS Solutions I PDF p.9 Q103–109 and complete 109-answer grid')
