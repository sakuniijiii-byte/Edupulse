#!/usr/bin/env python3
"""Printed Chemical Bonding Exercise III p.19 Q29–42 and p.22 key grid."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_iii_page19_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_III_PAGE19) == list(range(29, 43))
assert module.BONDING_III_PAGE19_PRINTED_KEYS == 'ACBABDACCAADDD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())['questions']
for n in range(29, 43):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.BONDING_III_PAGE19[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 19
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.BONDING_III_PAGE19_PRINTED_KEYS[n-29]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 35:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'$sp^3d$' in source[28]['options']['A']
assert r'\mathrm{AlN}' in source[33]['options']['B']
assert source[34]['question_text'] == 'Match the column :-'
assert r'\mathrm{He_2}^{+}' in source[39]['question_text']
assert r'\mathrm{H_2}^{-}' in source[39]['question_text']
assert r'\pi 2p_x^2=\pi 2p_y^2' in source[41]['options']['B']
q, live = source[34], bank[34]
name = 'Q35_fig1.png'
assert q['has_figure'] and q['figures'] == [name] and not q['option_figures']
assert live['img'] == [f'pdf-figures/chemistry-chemical-bonding-ex3-{name}']
assert not any(live['optionImages'])
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex3-figures.zip') as archive:
    raw = archive.read(name)
    assert hashlib.sha256(raw).hexdigest() == 'cfa124c648f72cc4f5bf6395166b65247299106fc544519a74cf80654802db7b'
    assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex3-{name}').read_bytes()
    assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
    assert struct.unpack('>II', raw[16:24]) == (905, 438)
print('PASS Chemical Bonding III p.19 Q29–42 keys, orbital ions and complete Q35 matching columns')
