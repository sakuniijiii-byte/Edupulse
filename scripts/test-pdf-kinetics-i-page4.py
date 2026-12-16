#!/usr/bin/env python3
"""Printed Chemical Kinetics Exercise I PDF p.4 Q20–31, p.11 answer key."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page4_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE4) == list(range(20, 32))
assert module.KINETICS_I_PAGE4_PRINTED_KEYS == 'CBBDCCBBCDBB'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(20, 32):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE4[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE4_PRINTED_KEYS[n-20]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n > 20:
        assert not q['figures'] and not live['img']
assert '0.10' not in source[19]['question_text']
assert source[20]['options']['D'] == r'$\mathrm{Rate}=K[A]^2[B]^0$'
assert source[21]['options']['B'] == r'$\mathrm{Rate}=K[A]^2$'
assert r'$\frac12$' in source[25]['question_text']
assert r'[A]^1[B]^2' in source[26]['question_text']
assert source[27]['options']['D'] == 'Zero'
assert r'\mathrm{Fe_2(SO_4)_3}' in source[29]['question_text']
assert source[29]['options']['B'] == 'It is a tenth order reaction'
assert source[30]['options']['B'] == r'$r=K[A][B]$'
q, live = source[19], bank[19]
assert q['has_figure'] and q['figures'] == ['Q20_fig1.png'] and not q['option_figures']
assert live['img'] == ['pdf-figures/chemistry-chemical-kinetics-ex1-Q20_fig1.png']
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex1-figures.zip') as archive:
    raw = archive.read('Q20_fig1.png')
    assert hashlib.sha256(raw).hexdigest() == 'f1f5018b587bbe87ae37fd1bb246d2533b853627b872f354a756a02a6495dcdd'
    assert struct.unpack('>II', raw[16:24]) == (634, 288)
    assert raw == (ROOT / 'images/pdf-figures/chemistry-chemical-kinetics-ex1-Q20_fig1.png').read_bytes()
print('PASS Kinetics I PDF p.4 Q20–31, complete Q20 rate table and printed keys')
