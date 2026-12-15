#!/usr/bin/env python3
"""Chemical Bonding II printed p.10 Q1–12; p.16 answer grid and Practice bank."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page10_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_II_PAGE10) == list(range(1, 13))
assert module.BONDING_II_PAGE10_PRINTED_KEYS == 'CBCCADBCBDBB'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions']
for n in range(1, 13):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 10
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE10[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.BONDING_II_PAGE10_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[1]['options']['B'] == r'$\mathrm{NO_3}^{-}$'
assert source[2]['options']['C'].count(r'\mathrm{O_2}') == 3
assert source[3]['options']['C'] == r'$\mathrm{ClO_3}^{-}$, $\mathrm{SO_3}^{2-}$'
assert source[7]['options']['C'].endswith(r'\mathrm{O_2}^{2-}$')
assert 'bond/ angle' not in source[10]['options']['A']
print('PASS Chemical Bonding II p.10 Q1–12 charged species, bond orders and printed keys')
