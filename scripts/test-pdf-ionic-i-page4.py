#!/usr/bin/env python3
"""Ionic Equilibrium I printed p.4 Q32–45, p.11 key grid and Practice bank."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_ionic_i_page4_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.IONIC_I_PAGE4) == list(range(32, 46))
assert module.IONIC_I_PAGE4_PRINTED_KEYS == 'CCDDDDCBDCCCDC'
source = json.loads((ROOT / 'data/chemistry-ionic-equilibrium-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-ionic-equilibrium-ex1.json').read_text())['questions']
for n in range(32, 46):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    assert (q['question_text'], list(q['options'].values())) == module.IONIC_I_PAGE4[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.IONIC_I_PAGE4_PRINTED_KEYS[n-32] == 'ABCD'[live['a']-1]
    assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source[31]['options']['C'] == r'$[\mathrm{OH}^{-}]=\left(\frac{CK_w}{K_a}\right)^{1/2}$'
assert source[37]['options']['C'] == r'$[\mathrm{Hg}_2^{2+}]\times[\mathrm I^{-}]^2$'
assert source[42]['options']['A'] == r'$1\times10^{-5}$'
assert source[43]['options']['D'] == r'$K_{sp}=[\mathrm{As}^{3+}]^2[\mathrm S^{2-}]^3$'
print('PASS Ionic Equilibrium I p.4 Q32–45 fractions, ionic powers and printed keys')
