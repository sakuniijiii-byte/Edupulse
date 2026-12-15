#!/usr/bin/env python3
"""Bonding II PDF p.15 Q55–63, p.16 keys and matching-column stem."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page15_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_II_PAGE15) == list(range(55, 64))
assert module.BONDING_II_PAGE15_PRINTED_KEYS == 'CCBABDDBD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions']
for n in range(55, 64):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 15
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE15[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    key = module.BONDING_II_PAGE15_PRINTED_KEYS[n-55]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n != 59:
        assert not q['figures'] and not live['img']
assert source[55]['question_text'].endswith(r'$\mathrm{CO_3}^{2-}$ ion ?')
assert source[56]['options']['A'] != source[56]['options']['B']  # O2(2-) vs O2(-)
assert r'\mathrm{NH_4}^{+}' in source[57]['options']['D']
assert source[58]['question_text'] == 'Match List-I with List-II :'
assert r'\mathrm{PCl_5}' in source[59]['question_text']
assert not any('σ' in text or 'π' in text for text in source[60]['options'].values())
assert all(text.count(r'\sigma_{1s}') == 2 for text in source[60]['options'].values())
assert all(r'\pi_{2p_x}' in text and r'\pi_{2p_y}^{*}' in text and '\n' in text
           for text in source[60]['options'].values())
assert len(set(source[60]['options'].values())) == 4
assert source[61]['correct_answer'] == 'B'  # A,B,C,E
assert r'\mathrm{H_2S}' in source[62]['question_text']
name = 'Q59_fig1.png'
q, live = source[58], bank[58]
assert q['has_figure'] and q['figures'] == [name]
assert live['img'] == [f'pdf-figures/chemistry-chemical-bonding-ex2-{name}']
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex2-figures.zip') as archive:
    raw = archive.read(name)
    assert hashlib.sha256(raw).hexdigest() == 'a1db54aa0b8c2371f40eedc46cf9b9a20257405c4cd4fae2f18986b4061e2756'
    assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex2-{name}').read_bytes()
    assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
    assert struct.unpack('>II', raw[16:24]) == (909, 515)
print('PASS Chemical Bonding II p.15 Q55–63 keys, molecular orbitals and complete matching table')
