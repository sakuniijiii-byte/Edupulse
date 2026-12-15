#!/usr/bin/env python3
"""Chemical Bonding I PDF p.7 Q77–90, p.9 printed key, four Q89 panels."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_i_page7_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.BONDING_I_PAGE7) == list(range(77, 91))
assert module.BONDING_I_PAGE7_PRINTED_KEYS == 'ADBAAACCBADDCB'
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())['questions']
for n in range(77, 91):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 7
    assert (q['question_text'], list(q['options'].values())) == module.BONDING_I_PAGE7[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.BONDING_I_PAGE7_PRINTED_KEYS[n-77] == 'ABCD'[live['a']-1]
    if n != 89:
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])

assert r'\pi^{*}2p_x' in source[76]['options']['A']
assert source[79]['options']['D'].endswith(r'\pi 2p_z^1$')  # printed, not a guessed correction
assert source[81]['options']['D'] == r'$\mathrm{N_2}^{2-}$'
q, live = source[88], bank[88]
assert q['correct_answer'] == 'C' and not live['img']
assert all(x == '' for x in live['o'])
names = [f'Q89_fig{n}.png' for n in range(1, 5)]
assert q['figures'] == names and q['has_figure']
assert q['option_figures'] == {label: [name] for label, name in zip('ABCD', names)}
assert live['optionImages'] == [[f'pdf-figures/chemistry-chemical-bonding-ex1-{name}']
                                for name in names]
# Pinned after manual inspection of each whole source panel (not merely image
# existence). Changes to clipping, remapping or even a missing atom need review.
expected_sha256 = [
    'a0cf57348456424bec42a2a2e2e283787cb4b0b5e82627676c1029e5e92edc43',
    '9374fe01ebef2973418845e01ce86f8c5221e5b2c153c35c5134eb1ef89b4ffa',
    '0d7108caea6f72ce546dc4544d60a9bc95e8960d404aec6f11d4ae3d33783ad1',
    'c31fad55fda9c13cf86d84a7299ca2fd8eab15889816c81b0e27af5b1e7a138f',
]
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex1-figures.zip') as archive:
    for name, digest in zip(names, expected_sha256):
        raw = archive.read(name)
        assert hashlib.sha256(raw).hexdigest() == digest, name
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-bonding-ex1-{name}').read_bytes()
        assert raw[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR'
        width, height = struct.unpack('>II', raw[16:24])
        assert width >= 260 and height >= 190, name
print('PASS Chemical Bonding I p.7 Q77–90 orbitals, charges, keys and four source-cropped Q89 choices')
