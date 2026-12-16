#!/usr/bin/env python3
"""Chemical Kinetics Exercise III p.17 Q8–18 and p.20 answer key."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_iii_page17_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_III_PAGE17) == list(range(8, 19))
assert module.KINETICS_III_PAGE17_PRINTED_KEYS == 'ADBCCDADBCA'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex3.json').read_text())['questions']
for n in range(8, 19):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_III_PAGE17[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 17
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_III_PAGE17_PRINTED_KEYS[n-8]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert stem.count('$') % 2 == 0 and all(c.count('$') % 2 == 0 for c in choices)
assert r'\xrightarrow{250-290^\circ\mathrm C}' in source[7]['question_text']
assert source[7]['options']['A'] == r'$k=\dfrac{2.303}{t}\log\dfrac{P_o}{2P_o-P_t}$'
assert source[9]['options']['B'] == r'$C_te^{k_1t}=C_0$'
assert r'2.0\times10^{-5}\,\mathrm{mol\,L^{-1}\,s^{-1}}' in source[14]['question_text']
assert r'$t_{1/2}$' in source[16]['question_text']
print('PASS Kinetics III PDF p.17 Q8–18, p.20 keys, pressure and first-order equation choices')
