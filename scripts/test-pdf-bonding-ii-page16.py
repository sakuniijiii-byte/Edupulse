#!/usr/bin/env python3
"""PDF p.16: final Chemical Bonding Exercise II question and printed key."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page16_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_II_PAGE16) == [64]
assert module.BONDING_II_PAGE16_PRINTED_KEYS == 'C'  # p.16 answer grid: Q64 -> 3
q = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions'][-1]
live = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions'][-1]
assert q['question_number'] == live['no'] == 64
assert q['page'] == live['sourcePage'] == 16
assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE16[64]
assert (live['q'], live['o']) == module.BONDING_II_PAGE16[64]
assert q['correct_answer'] == 'C' and live['a'] == 3 and live['acceptedCorrect'] == [2]
assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'$\pi^{*}$' in q['options']['A']
assert r'$2p_x$' in q['options']['C'] and r'$2p_y$' in q['options']['C']
assert r'$\pi$-bonding' in q['options']['D']
print('PASS Chemical Bonding II p.16 Q64, 2p orbital labels and printed key')
