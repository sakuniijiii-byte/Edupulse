#!/usr/bin/env python3
"""Ionic Equilibrium III printed p.15 Q1–13, p.19 keys and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_iii_page15_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_III_PAGE15) == list(range(1, 14))
assert module.IONIC_III_PAGE15_PRINTED_KEYS == 'CBBCDDAACBADA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex3.json').read_text())['questions']
for n in range(1, 14):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 15
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_III_PAGE15[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_III_PAGE15_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert all(r'\mathrm{mol\,L^{-1}}' in o for o in source[4]['options'].values())
assert source[7]['options']['A'] == r'$[\mathrm{Sn}^{4+}][\mathrm S^{2-}]^2$'
assert source[10]['options']['A'] == r'$[\mathrm{CH_3COO}^{-}]$ decreases'
print('PASS Ionic Equilibrium III p.15 Q1–13 charges, powers and printed keys')
