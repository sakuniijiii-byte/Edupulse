#!/usr/bin/env python3
"""Ionic Equilibrium I printed p.3 Q16–31, p.11 key grid and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page3_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE3) == list(range(16, 32))
assert module.IONIC_I_PAGE3_PRINTED_KEYS == 'AACDADAADBCCCCCB'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(16, 32):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE3[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE3_PRINTED_KEYS[n-16] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[24]['options']['B'] == r'$h=\sqrt{\frac{K_h}{C}}$'
assert source[29]['options']['C'] == (r'$\mathrm{pH}=\frac12\mathrm{p}K_\mathrm W+'
                                       r'\frac12\mathrm{p}K_a+\frac12\log C$')
assert source[18]['options']['D'] == r'$10^{-13.4}$'
print('PASS Ionic Equilibrium I p.3 Q16–31 fractions, charges, powers and printed keys')
