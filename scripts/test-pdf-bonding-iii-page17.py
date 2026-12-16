#!/usr/bin/env python3
"""Printed Chemical Bonding Exercise III p.17 Q1–14 and p.22 answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_iii_page17_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_III_PAGE17) == list(range(1, 15))
assert module.BONDING_III_PAGE17_PRINTED_KEYS == 'ABACAAADBBAAAD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())['questions']
for n in range(1, 15):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.BONDING_III_PAGE17[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 17
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.BONDING_III_PAGE17_PRINTED_KEYS[n-1]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{CO_3}^{2-}' in source[0]['question_text']
assert r'\mathrm{SO_4}^{2-}' in source[2]['question_text']
assert all(r')^1$' in text for text in source[3]['options'].values())
assert all(r'\rightarrow' in text and r'\mathrm{' in text for text in source[5]['options'].values())
assert source[7]['options']['D'] == r'$\mathrm{O_2}^{2-}$'
assert source[9]['options']['B'] == r'$\mathrm{NO}^{+}$, $\mathrm{C_2}^{2-}$, $\mathrm{CN}^{-}$, $\mathrm{N_2}$'
assert source[10]['options']['C'].startswith(r'$\mathrm{O_2}^{-}$')
assert source[12]['options']['B'] == r'$\mathrm{N_2}^{-}$'
print('PASS Chemical Bonding III p.17 Q1–14, charged ions, orbitals and printed keys')
