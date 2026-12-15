#!/usr/bin/env python3
"""Bonding II PDF p.14 Q45–54, p.16 key, graph and matching stem panels."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page14_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_II_PAGE14) == list(range(45, 55))
assert module.BONDING_II_PAGE14_PRINTED_KEYS == 'ACACDBACAC'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions']
for n in range(45, 55):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 14
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE14[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    key = module.BONDING_II_PAGE14_PRINTED_KEYS[n-45]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n not in module.BONDING_II_PAGE14_PANELS:
        assert not q['figures'] and not live['img']
assert source[44]['options']['B'] == r'$\frac{c-a}{2}$'
assert source[44]['options']['C'] == r'$\frac{b-a}{2}$'
assert 'bond energy' not in source[44]['question_text']  # prompt is below graph in crop
assert source[46]['question_text'] == 'Match List - I with List - II.'
assert source[48]['options']['A'] == r'$\mathrm{O}^{2-}$, $\mathrm{F}^{-}$'
assert source[49]['question_text'] == 'Match the columns.'
assert source[52]['options']['A'] == r'$\mathrm{SiF_6}^{2-}$ because of small size of F'
assert source[53]['options']['B'] == r'$\mathrm{H_2}^{+}$ ion has one electron'
assert source[53]['options']['D'].count(r'\mathrm{O_2}') == 4
expected = {45: ('a8d17d7ebb5bda2c919cf5c311d76cbcb997271c5a66de7983006e907cea24ec', (772, 449)),
            47: ('98b2dbc70419fde188356534ab37f83a373d45864acbba7b1d91fc7aa6423857', (921, 452)),
            50: ('c1b4aa0831849fe70e26c69919c9414527c3e71040a8cc0ee678e4932cc0d732', (821, 409))}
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
print('PASS Chemical Bonding II p.14 Q45–54 keys, graph, charged ions and matching panels')
