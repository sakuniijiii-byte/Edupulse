#!/usr/bin/env python3
"""Ionic Equilibrium I p.8 Q92–105, p.11 printed keys and published Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page8_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE8) == list(range(92, 106))
assert module.IONIC_I_PAGE8_PRINTED_KEYS == 'DCCCACAABBCAAA'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(92, 106):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 8
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE8[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE8_PRINTED_KEYS[n-92] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'10^{-10}' in source[94]['question_text'] and r'25^\circ' in source[94]['question_text']
assert r'\mathrm{pOH}-\mathrm{p}K_b=1' in source[96]['question_text']
assert r'\mathrm X^{-}' in source[98]['question_text']
assert r'1.5\times10^{-5}' in source[103]['question_text']
assert r'2\times10^{-4}' in source[104]['question_text']
print('PASS Ionic Equilibrium I p.8 Q92–105 buffer formulas, choices and printed keys')
