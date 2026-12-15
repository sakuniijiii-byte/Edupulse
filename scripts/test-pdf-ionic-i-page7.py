#!/usr/bin/env python3
"""Ionic Equilibrium I printed p.7 Q76–91 and p.11 keys, source and Practice."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page7_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE7) == list(range(76, 92))
assert module.IONIC_I_PAGE7_PRINTED_KEYS == 'DBCBABCBCCADDBCA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(76, 92):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 7
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE7[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE7_PRINTED_KEYS[n-76] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[75]['options']['D'] == 'None' and source[75]['question_text'].count(r'\frac{K_w}') == 2
assert r'\begin{array}' in source[77]['question_text']
assert source[86]['options']['A'].count(r'\sqrt{K_w}') == 1
assert source[86]['options']['B'].count(r'\sqrt{K_w}') == 2
print('PASS Ionic Equilibrium I p.7 Q76–91 fractions, table, radicals and printed keys')
