#!/usr/bin/env python3
"""Ionic Equilibrium III PDF p.17 Q28–39, p.19 keys and Practice bank."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_iii_page17_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_III_PAGE17) == list(range(28, 40))
assert module.IONIC_III_PAGE17_PRINTED_KEYS == 'ADABBABBBCBB'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex3.json').read_text())['questions']
for n in range(28, 40):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 17
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_III_PAGE17[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_III_PAGE17_PRINTED_KEYS[n-28] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert all(r'\frac{' in v for v in source[29]['options'].values())
assert r'HCOOH_2^{+}' in source[31]['question_text']
assert all(r'HCOOH_2^{+}' in v for v in source[31]['options'].values())
assert r'\frac{1}{K_{a_1}}' in source[34]['options']['C']
print('PASS Ionic Equilibrium III p.17 Q28–39 ratios, ions and printed keys')
