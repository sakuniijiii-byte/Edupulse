#!/usr/bin/env python3
"""Compare printed Ionic I p.9 Q106–117 and p.11 keys to source/Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page9_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE9) == list(range(106, 118))
assert module.IONIC_I_PAGE9_PRINTED_KEYS == 'ABBACCAADBAD'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(106, 118):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 9
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE9[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE9_PRINTED_KEYS[n-106] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[112]['question_text'].count(r'\frac{\mathrm N}{10}') == 2
assert source[111]['options']['D'].endswith(r'$\mathrm{NH_4Cl}$')
assert source[113]['options']['A'] == r'$\mathrm{O_2}^{+}$'
assert r'\mathrm{p}K_{b_1}<\mathrm{p}K_{b_2}' in source[114]['question_text']
assert r'\mathrm N^{-3}' in source[115]['question_text']
assert source[116]['options']['D'] == r'$\mathrm{ClO_3}^{-}$'
print('PASS Ionic Equilibrium I p.9 Q106–117 buffer equations, fractions, ions and printed keys')
