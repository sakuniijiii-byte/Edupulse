#!/usr/bin/env python3
"""Chemical Equilibrium III PDF p.15 Q42–47 vs p.17 key and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_equilibrium_iii_page15_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.EQUILIBRIUM_III_PAGE15) == list(range(42,48))
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex3.json').read_text())['questions']
for n in range(42,48):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 15
    assert (q['question_text'], list(q['options'].values())) == module.EQUILIBRIUM_III_PAGE15[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.EQUILIBRIUM_III_PAGE15_PRINTED_KEYS[n-42] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[41]['options']['B'] == r'The equilibrium constant for the reaction is given by $K_p=\frac{[\mathrm{CO_2}]}{[\mathrm{CH_4}][\mathrm{O_2}]}$'
assert source[42]['options']['C'] == r'$\frac{K_2K_3^3}{K_1}$'
print('PASS Chemical Equilibrium III p.15 Q42–47 choices, ratios and printed keys')
