#!/usr/bin/env python3
"""Printed Kinetics Exercise II p.14 Q20–26 and p.15 keys: source-to-Practice guard."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_ii_page14_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_II_PAGE14) == list(range(20, 27))
assert module.KINETICS_II_PAGE14_PRINTED_KEYS == 'ABABCBA'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex2.json').read_text())['questions']
for n in range(20, 27):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_II_PAGE14[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 14
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_II_PAGE14_PRINTED_KEYS[n-20]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 21:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'$\dfrac{1}{T}$' in source[19]['question_text']
assert r'$\dfrac1T$' in source[23]['question_text']
assert source[22]['options']['D'] == '(a), (c) only'
assert source[24]['question_text'].endswith('initial concentration was :')
assert r'\mathrm{mol\,L^{-1}\,s^{-1}}' in source[25]['options']['A']
assert source[20]['figures'] == ['Q21_fig1.png'] and not source[20]['option_figures']
assert bank[20]['img'] == ['pdf-figures/chemistry-chemical-kinetics-ex2-Q21_fig1.png']
assert not any(bank[20]['optionImages'])
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex2-figures.zip') as archive:
    raw = archive.read('Q21_fig1.png')
    assert raw == (ROOT / 'images/pdf-figures/chemistry-chemical-kinetics-ex2-Q21_fig1.png').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '9c13e5264deda420d0b29d536d3c58c1c81f5b91caf4c8e610e4b5d4a5f38aa4'
    assert struct.unpack('>II', raw[16:24]) == (551, 426)
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 722
print('PASS Kinetics II PDF p.14 Q20–26, p.15 keys, full Q21 horizontal-rate graph and four options')
