#!/usr/bin/env python3
"""Printed Chemical Bonding Exercise III p.20 Q43–53 and p.22 key grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_iii_page20_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_III_PAGE20) == list(range(43, 54))
assert module.BONDING_III_PAGE20_PRINTED_KEYS == 'BDBCBCCBBBD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())['questions']
for n in range(43, 54):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.BONDING_III_PAGE20[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 20
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.BONDING_III_PAGE20_PRINTED_KEYS[n-43]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[43]['options']['D'] == r'$\mathrm{NO_2}^{+}$'
assert source[44]['options']['C'] == r'$\mathrm{SO_4}^{2-}$'
assert source[44]['options']['D'] == r'$\mathrm{PO_4}^{3-}$'
assert source[47]['options']['C'] == r'$\mathrm{BrO_3}^{-}$ and $\mathrm{XeO_3}$'
assert r'\mathrm{CO_3}^{2-}' in source[48]['question_text']
assert len(set(source[50]['options'].values())) == 4
assert source[50]['options']['B'] == r'$\mathrm{He_2}^{+}<\mathrm{O_2}^{-}<\mathrm{NO}<\mathrm{C_2}^{2-}$'
assert len(set(source[52]['options'].values())) == 4
assert source[52]['options']['D'] == r'$\mathrm{NO_2}^{-}<\mathrm{NO_2}<\mathrm{NO_2}^{+}$'
print('PASS Chemical Bonding III p.20 Q43–53, ionic orders and printed keys')
