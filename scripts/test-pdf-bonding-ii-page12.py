#!/usr/bin/env python3
"""Bonding II PDF p.12 Q23–35, p.16 key, complete Xenon matching stem table."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_ii_page12_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_II_PAGE12) == list(range(23, 36))
assert module.BONDING_II_PAGE12_PRINTED_KEYS == 'CBADBCBACDDBC'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex2.json').read_text())['questions']
for n in range(23, 36):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 12
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_II_PAGE12[n], n
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    key = module.BONDING_II_PAGE12_PRINTED_KEYS[n-23]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n != 34:
        assert not q['figures'] and not live['img']
assert source[22]['options']['A'] == r'$\mathrm{ClF_3}$'  # not capital I
assert source[23]['options']['C'] == r'$\mathrm{N_2}$, $\mathrm{O_2}^{-}$'
assert source[24]['question_text'].startswith('Among $\\mathrm{CaH_2}$')
assert r'1s^2\ 2s^2\ 2p^3' in source[25]['question_text']
assert source[27]['options']['B'] == 'Al'  # not AI
assert source[29]['question_text'].startswith('The number of sigma')
assert r'[\mathrm{SiCl_6}]^{2-}' in source[31]['options']['D']
assert source[33]['question_text'].endswith('and assign the correct code:-')
assert source[33]['options']['B'] == '(ii) (iii) (iv) (i)'
name = 'Q34_fig1.png'
q, live = source[33], bank[33]
assert q['has_figure'] and q['figures'] == [name]
assert live['img'] == [f'pdf-figures/chemistry-chemical-bonding-ex2-{name}']
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex2-figures.zip') as archive:
    raw = archive.read(name)
    assert hashlib.sha256(raw).hexdigest() == 'ab4ecc0a1b7ef8af2b66d16a457d6e880ebfdb3c37543bc6d135d6653474ccc4'
    assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex2-{name}').read_bytes()
    assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
    assert struct.unpack('>II', raw[16:24]) == (876, 501)
print('PASS Chemical Bonding II p.12 Q23–35 keys, formulas and complete stem-only Q34 table')
