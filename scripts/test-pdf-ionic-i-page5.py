#!/usr/bin/env python3
"""Ionic Equilibrium I printed p.5 Q46–60, p.11 key grid and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page5_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE5) == list(range(46, 61))
assert module.IONIC_I_PAGE5_PRINTED_KEYS == 'DABBC DDBBB DCCAB'.replace(' ', '')
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(46, 61):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE5[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE5_PRINTED_KEYS[n-46] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[45]['options']['D'] == r'$2916S^8$'
assert source[48]['options']['D'] == r'$[\mathrm{Ag}^{+}][\mathrm{SCN}^{-}]^2<K_{sp}$'
assert source[55]['question_text'].count('Solubility product') == 1
assert source[55]['question_text'].count('solubility product') == 1
assert source[57]['options']['C'] == r'$s_{\mathrm{AgBrO_3}}<s_{\mathrm{Ag_2SO_4}}$'
print('PASS Ionic Equilibrium I p.5 Q46–60 powers, solution comparisons and printed keys')
