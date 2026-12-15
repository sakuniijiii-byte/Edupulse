#!/usr/bin/env python3
"""Ionic Equilibrium III p.19 Q52–55 matching tables, assertions and key."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_iii_page19_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_III_PAGE19) == list(range(52, 56))
assert module.IONIC_III_PAGE19_PRINTED_KEYS == 'ABDA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex3.json').read_text())['questions']
for n in range(52, 56):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 19
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_III_PAGE19[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_III_PAGE19_PRINTED_KEYS[n-52] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'\nColumn-II' not in source[51]['question_text']
assert '\nColumn-II' in source[51]['question_text']
assert all(x in source[51]['question_text'] for x in ('(A)', '(B)', '(C)', '(D)', '(p)', '(q)', '(r)', '(s)', r'\frac{k_w}{k_b}', r'\frac{k_w}{k_a\times k_b}', r'\frac{k_w}{k_a}'))
assert all(x in source[52]['question_text'] for x in ('K_2S', 'NH_4Cl', 'AgCN', 'pH = 7', 'pH < 7', 'pH > 7'))
assert 'odd ion effect' in source[54]['question_text']  # preserve the publisher's wording
print('PASS Ionic Equilibrium III p.19 Q52–55 printed tables, keys and assertions')
