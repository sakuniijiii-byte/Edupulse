#!/usr/bin/env python3
"""Bonding II PDF p.13 Q36–44, p.16 key, two complete matching stem tables."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page13_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_II_PAGE13) == list(range(36, 45))
assert module.BONDING_II_PAGE13_PRINTED_KEYS == 'DBBBADDBA'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions']
for n in range(36, 45):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 13
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE13[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    key = module.BONDING_II_PAGE13_PRINTED_KEYS[n-36]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n not in (42, 43):
        assert not q['figures'] and not live['img']
assert source[35]['options']['C'] == r'$\mathrm{Li_2}$'
assert source[38]['options']['B'] == r'$\mathrm{He_2}$'
assert r'\mathrm{CuSO_4}\cdot5\mathrm{H_2O}' in source[37]['question_text']
assert source[40]['options']['B'] == r'$\mathrm{HOCl}$'
assert source[43]['options']['A'] == r'$\mathrm{PCl_5}$ — Trigonal planar'
expected = {42: ('68424d19606172dfd8897e4b45608d602a2197794f11ac19ac6e9246f0779c98', (875, 409)),
            43: ('de83abfeb484114b72fab5af8ec2e81a9cdd32b7a37fb25c94dabeb1ce2995d9', (875, 705))}
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex2-figures.zip') as archive:
    for n, (digest, dimensions) in expected.items():
        name = f'Q{n}_fig1.png'
        q, live = source[n-1], bank[n-1]
        assert q['has_figure'] and q['figures'] == [name]
        assert live['img'] == [f'pdf-figures/chemistry-chemical-bonding-ex2-{name}']
        raw = archive.read(name)
        assert hashlib.sha256(raw).hexdigest() == digest
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex2-{name}').read_bytes()
        assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
        assert struct.unpack('>II', raw[16:24]) == dimensions
print('PASS Chemical Bonding II p.13 Q36–44 keys, repaired species and two complete stem tables')
