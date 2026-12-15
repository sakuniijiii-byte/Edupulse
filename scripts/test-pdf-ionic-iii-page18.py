#!/usr/bin/env python3
"""Ionic Equilibrium III printed p.18 Q40–51, p.19 keys and Practice."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_iii_page18_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_III_PAGE18) == list(range(40, 52))
assert module.IONIC_III_PAGE18_PRINTED_KEYS == 'ABBBAABDD BCC'.replace(' ', '')
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex3.json').read_text())['questions']
for n in range(40, 52):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 18
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_III_PAGE18[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_III_PAGE18_PRINTED_KEYS[n-40] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert r'25^\circ\mathrm C' in source[41]['question_text']
assert source[48]['options']['C'] == r'$\mathrm{N}^{-3}$, $\mathrm{NH_2}^{-2}$ and $\mathrm{HCOOH}$'
assert r'[\mathrm{Ag(NH_2)_2}]^{+}' in source[50]['question_text']
print('PASS Ionic Equilibrium III p.18 Q40–51 scientific notation, ions and printed keys')
