#!/usr/bin/env python3
"""Printed Chemical Bonding Exercise III p.18 Q15–28 and p.22 keys."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_iii_page18_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.BONDING_III_PAGE18) == list(range(15, 29))
assert module.BONDING_III_PAGE18_PRINTED_KEYS == 'CBCBCBBBDCCDAD'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())['questions']
for n in range(15, 29):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.BONDING_III_PAGE18[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 18
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.BONDING_III_PAGE18_PRINTED_KEYS[n-15]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 19:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[18]['options'] == dict.fromkeys('ABCD', '')
assert r'\mathrm{CN}^{-}' in source[19]['question_text']
assert source[21]['options']['B'] == r'In $\mathrm{O_2}^{-}$, O-O bond order increases'
assert source[22]['options']['D'] == r'$\mathrm{N_2}^{+}$ becomes diamagnetic'
assert source[26]['correct_answer'] == 'A'  # preserve printed Q27 key, however surprising
assert source[27]['options']['C'] == r'$\mathrm{C_2}^{2-}$'
q, live = source[18], bank[18]
names = [f'Q19_fig{i}.png' for i in range(1, 5)]
assert q['has_figure'] and q['figures'] == names
assert q['option_figures'] == {letter: [name] for letter, name in zip('ABCD', names)}
assert live['img'] == []  # none of the answer diagrams is a stem image
assert live['optionImages'] == [
    [f'pdf-figures/chemistry-chemical-bonding-ex3-{name}'] for name in names]
digests = [
    ('3904369828154c0807acaddf5cf04e462a7dd91cfa1721df73be9f2bdd214a66', (443, 60)),
    ('ea5349dee85365b58e26902b483e803f828ff1e0039626a92cdb716b9fb81249', (376, 110)),
    ('4461b4b498e416e50da0aa5a764f524bdcbb438a56f1cc831fc635153f8bca9b', (385, 105)),
    ('d7c75ee0f9e4ea498ad9299c1ba65077ef42855fe41989398bc4e7218343e52d', (285, 130)),
]
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex3-figures.zip') as archive:
    for name, (digest, dims) in zip(names, digests):
        raw = archive.read(name)
        assert hashlib.sha256(raw).hexdigest() == digest
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex3-{name}').read_bytes()
        assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
        assert struct.unpack('>II', raw[16:24]) == dims
print('PASS Chemical Bonding III p.18 Q15–28 keys, ions and four separate Q19 molecular drawings')
