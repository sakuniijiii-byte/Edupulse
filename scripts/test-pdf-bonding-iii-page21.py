#!/usr/bin/env python3
"""Printed Chemical Bonding Exercise III p.21 Q54–65 and p.22 keys."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_iii_page21_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_III_PAGE21) == list(range(54, 66))
assert module.BONDING_III_PAGE21_PRINTED_KEYS == 'ACABDACCDBAA'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())['questions']
for n in range(54, 66):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.BONDING_III_PAGE21[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 21
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.BONDING_III_PAGE21_PRINTED_KEYS[n-54]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{NO_2}^{-}' in source[53]['question_text']
assert source[54]['options']['C'] == r'$\mathrm{N_2}^{2-}<\mathrm{N_2}^{-}<\mathrm{N_2}$'
assert r'\mathrm{H_3O}^{+}' in source[57]['question_text']
assert source[61]['options']['D'] == r'$\mathrm{SbCl_5}^{2-}$'
assert source[63]['options']['A'] == r'$\mathrm{O_2}^{+}$'
assert source[64]['options']['A'] == r'$\mathrm{NO_2}^{-}$ and $\mathrm{NO_3}^{-}$'
print('PASS Chemical Bonding III p.21 Q54–65, charged molecules and printed keys')
