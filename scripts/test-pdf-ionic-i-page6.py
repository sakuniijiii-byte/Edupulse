#!/usr/bin/env python3
"""Ionic Equilibrium I PDF p.6 Q61–75, p.11 printed keys and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page6_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE6) == list(range(61, 76))
assert module.IONIC_I_PAGE6_PRINTED_KEYS == 'BCDCCCBCBDCADBB'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(61, 76):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE6[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE6_PRINTED_KEYS[n-61] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
for option in source[65]['options'].values():
    assert option.count(r'\frac{\mathrm M}') == 3
assert source[60]['question_text'].count(r'\mathrm{Mg(OH)_2}') == 1
assert source[64]['question_text'].count('(a)') == 1
print('PASS Ionic Equilibrium I p.6 Q61–75 molar fractions, charges and printed keys')
