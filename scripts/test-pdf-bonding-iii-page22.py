#!/usr/bin/env python3
"""Printed Chemical Bonding Exercise III p.22 Q66–77, answer grid and Q66 drawings."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_iii_source_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_III_PAGE_22) == list(range(66, 78))
assert module.BONDING_III_PRINTED_KEYS == 'ABBCDCBCCDCC'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())['questions']
for n in range(66, 78):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.BONDING_III_PAGE_22[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 22
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.BONDING_III_PRINTED_KEYS[n-66]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 66:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[66]['options']['B'] == r'$[\mathrm{BF_4^-}\text{ and }\mathrm{NH_4^+}]$'
assert source[68]['options']['C'] == r'$\mathrm{O_2}^{2-}$, $\mathrm{B_2}$'
assert source[71]['options']['B'] == r'$\mathrm{He_2}^{+}<\mathrm{O_2}^{-}<\mathrm{NO}<\mathrm{C_2}^{2-}$'
assert source[73]['options']['C'] == r'$\mathrm{ICl_2}^{-}$'
assert source[76]['options']['C'] == r'$\mathrm{O_2}^{-}$'
q, live = source[65], bank[65]
names = [f'Q66_fig{i}.png' for i in range(1, 5)]
assert q['has_figure'] and q['figures'] == names
assert q['option_figures'] == {letter: [names[i]] for i, letter in enumerate('ABCD')}
assert not live['img'] and live['optionImages'] == [
    [f'pdf-figures/chemistry-chemical-bonding-ex3-{name}'] for name in names]
expected = [
    ('a53b77472ea605b782c649f98b1c8689d44d3a4a22042a121df8f7d6872f0026', (418, 195)),
    ('c9d1aa21d68f08fd7b537158cf0aace0c5c4551039c62428d778d93c0cf68894', (376, 195)),
    ('6d63e1220ececb0e58a7fb4293a03e5e9313b0e2e8166c8e96d66fe58b7832ed', (418, 232)),
    ('1439ae766c05c85a60f177110a7171fe6524adaf9d9b16057f9f54b1bd04a4c1', (376, 232)),
]
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex3-figures.zip') as archive:
    for name, (digest, dimensions) in zip(names, expected):
        raw = archive.read(name)
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex3-{name}').read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
        assert struct.unpack('>II', raw[16:24]) == dimensions
print('PASS Chemical Bonding III p.22 Q66–77, printed keys and four separate Q66 Lewis structures')
