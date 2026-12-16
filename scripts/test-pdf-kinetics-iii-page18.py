#!/usr/bin/env python3
"""Kinetics III PDF p.18 Q19–27, p.20 keys and four full Q21 graph crops."""
import hashlib
import importlib.util
import json
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_iii_page18_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_III_PAGE18) == list(range(19, 28))
assert module.KINETICS_III_PAGE18_PRINTED_KEYS == 'CCCACDBCA'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex3.json').read_text())['questions']
for n in range(19, 28):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_III_PAGE18[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 18
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_III_PAGE18_PRINTED_KEYS[n-19]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 21:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert stem.count('$') % 2 == 0 and all(c.count('$') % 2 == 0 for c in choices)
assert r'$\dfrac{1}{16}$th value?' in source[26]['question_text']
assert r'[\mathrm{CH_3COCH_3}]&[\mathrm{Br_2}]&[\mathrm H^+]' in source[23]['question_text']
for row in ['0.30&0.05&0.05&6\\times10^{-5}',
            '0.30&0.10&0.05&6\\times10^{-5}',
            '0.30&0.10&0.10&1.2\\times10^{-4}',
            '0.40&0.05&0.20&3\\times10^{-4}']:
    assert row in source[23]['question_text']
assert source[23]['options']['D'] == r'$\mathrm{Rate}=k[CH_3COCH_3][H^+]$'
assert source[24]['options']['A'] == source[24]['options']['C']  # both printed alike
assert source[20]['options'] == dict.fromkeys('ABCD', '')
q, live = source[20], bank[20]
names = [f'Q21_fig{i}.png' for i in range(1, 5)]
assert q['figures'] == names and q['option_figures'] == {
    label: [names[i]] for i, label in enumerate('ABCD')}
assert not live['img'] and live['optionImages'] == [
    [f'pdf-figures/chemistry-chemical-kinetics-ex3-{name}'] for name in names]
expected = [
    ('0cf05bdd67aae960c093ce974e77a4d84587c2b6e8c7012236d8632e543cc1d6', (397, 338)),
    ('104b42c8eaee421d01ccd33032f5f153236315a42e2f00a524aa81b5ffd3792c', (401, 338)),
    ('71173cda420e24e5f4e171c1948b7edbab0ea108e2c6dd001ca7e3d3065585ed', (388, 338)),
    ('fb6c8e3c857cdc24a56e5804bc81d6504d082116bcf5fbbfa88229b19ef564c3', (401, 338)),
]
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex3-figures.zip') as archive:
    for name, (digest, size) in zip(names, expected):
        raw = archive.read(name)
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-kinetics-ex3-{name}').read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        assert struct.unpack('>II', raw[16:24]) == size
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 715
print('PASS Kinetics III PDF p.18 Q19–27, p.20 keys, complete Q21 graphs and four-row Q24 kinetics table')
