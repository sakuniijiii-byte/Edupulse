#!/usr/bin/env python3
"""Kinetics Exercise II PDF p.13 Q12–19, p.15 key and full Q19 curves."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_ii_page13_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_II_PAGE13) == list(range(12, 20))
assert module.KINETICS_II_PAGE13_PRINTED_KEYS == 'CDBDAABB'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex2.json').read_text())['questions']
for n in range(12, 20):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_II_PAGE13[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 13
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_II_PAGE13_PRINTED_KEYS[n-12]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 19:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[11]['options']['C'] == r'$-\dfrac{d[\mathrm{N_2}]}{dt}=\dfrac12\dfrac{d[\mathrm{NH_3}]}{dt}$'
assert r'2.303\times10^{-3}\,\mathrm{s^{-1}}' in source[12]['question_text']
assert r'1.6\times10^6\,\mathrm{s^{-1}}' in source[13]['question_text']
assert source[15]['options']['D'] == 'threshold energy'
assert r'0.02\,\mathrm M' in source[16]['question_text']
assert r'$Z_{\mathrm{AB}}$' in source[17]['question_text']
assert source[18]['correct_answer'] == 'B'
q, live = source[18], bank[18]
names = [f'Q19_fig{i}.png' for i in range(1, 5)]
assert q['figures'] == names and q['options'] == dict.fromkeys('ABCD', '')
assert q['option_figures'] == {letter: [names[i]] for i, letter in enumerate('ABCD')}
assert not live['img'] and live['optionImages'] == [
    [f'pdf-figures/chemistry-chemical-kinetics-ex2-{name}'] for name in names]
expected = [
    ('e22bbc9f4d01f68f76fde63d55dfe0645a0ed889ba4fa526179a5b756aff19f7', (543, 510)),
    ('c83685354329fb823cdc1d40c0c2461788ceb8d604ac45761f10f76943149ca6', (559, 537)),
    ('f4935174e50c99c61550b77b712a30c04d31f999336e3ac09808042b0c5ea9bd', (559, 501)),
    ('d909446a08113e5bc4f4eb91f19a0bc888e6118861c8d0036931d12aeadde867', (559, 505)),
]
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex2-figures.zip') as archive:
    assert not any(f'Q19_fig{i}.png' in archive.namelist() for i in range(5, 8))
    for name, (digest, dimensions) in zip(names, expected):
        raw = archive.read(name)
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-kinetics-ex2-{name}').read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        assert struct.unpack('>II', raw[16:24]) == dimensions
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 716
print('PASS Kinetics II PDF p.13 Q12–19, p.15 keys and four complete Q19 energy curves')
