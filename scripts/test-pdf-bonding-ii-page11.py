#!/usr/bin/env python3
"""Bonding II PDF p.11 Q13–22, p.16 key, complete matching stem tables."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page11_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_II_PAGE11) == list(range(13, 23))
assert module.BONDING_II_PAGE11_PRINTED_KEYS == dict(zip(range(13, 23),
    ('A', 'A', 'B', 'A', 'A', 'D', 'B,C', 'C', 'A', 'B')))
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions']
for n in range(13, 23):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 11
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE11[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    key = module.BONDING_II_PAGE11_PRINTED_KEYS[n]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key[0])+1
    assert live['acceptedCorrect'] == ['ABCD'.index(x) for x in key.split(',')]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n not in (14, 21):
        assert not q['figures'] and not live['img']
assert source[18]['options']['B'] == r'$\mathrm{ClO_3}^{-}$, $\mathrm{SO_3}^{2-}$'
assert source[18]['options']['C'] == r'$\mathrm{CO_3}^{2-}$, $\mathrm{NO_3}^{-}$'
assert r'\mathrm{IBr_2}^{-}' in source[21]['options']['B']
assert source[19]['options'] == dict(zip('ABCD', ['K', 'Rb', 'Li', 'Na']))  # printed without charge
expected = {14: 'd103171547e0bfd69b3bcd6a95a99020eb0c669d8630e221de5105ca9bf51f08',
            21: 'c6017b09c2c67cd7cf0b84ec800bc55c92e4cbd87d4dccc367536d7876db29c7'}
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex2-figures.zip') as archive:
    for n, digest in expected.items():
        name = f'Q{n}_fig1.png'
        q, live = source[n-1], bank[n-1]
        assert q['figures'] == [name] and q['has_figure']
        assert live['img'] == [f'pdf-figures/chemistry-chemical-bonding-ex2-{name}']
        raw = archive.read(name)
        assert hashlib.sha256(raw).hexdigest() == digest
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex2-{name}').read_bytes()
        assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
        width, height = struct.unpack('>II', raw[16:24])
        assert width > 700 and height > 300
print('PASS Chemical Bonding II p.11 Q13–22 keys, multi-key Q19 and two complete stem tables')
