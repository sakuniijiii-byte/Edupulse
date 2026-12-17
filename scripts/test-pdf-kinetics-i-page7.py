#!/usr/bin/env python3
"""Kinetics Exercise I PDF p.7 Q58–68, all three Q65 graphs and p.11 key."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page7_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE7) == list(range(58, 69))
assert module.KINETICS_I_PAGE7_PRINTED_KEYS == 'CBCBCCBDCAB'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(58, 69):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE7[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 7
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE7_PRINTED_KEYS[n-58]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n not in (61, 65):
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'$\mathrm{AB}_3$' in source[57]['question_text']
assert r'\mathrm{mol\,L^{-1}\,s^{-1}}' in source[58]['question_text']
assert r'$t_{1/2}$' in source[60]['question_text'] and r'\mathrm{mol\,L^{-1}}' in source[60]['question_text']
assert r'$[t_{1/2}\times a]$' in source[62]['question_text']
assert r'$r=k$' in source[63]['question_text']
assert r't_{1/2}' in source[63]['options']['B']
assert source[64]['options'] == dict(zip('ABCD', ['', '', '', '1 & 3 both']))
assert r'\begin{array}{c|ccc}' in source[65]['question_text']
assert r't_{1/2}&3.64&1.82&0.91' in source[65]['question_text']
assert r'\mathrm{s^{-1}}' in source[66]['question_text']
assert r'\mathrm{mol^{-1}\,L\,s^{-1}}' in source[67]['options']['C']

expected = {
    'Q61_fig1.png': ('d55494adfb8792b1f34209cbeaa0f5468e18eb07be3e1adaf5b4ad369b48fe9a', (399, 367)),
    'Q65_fig1.png': ('761fddeb33c306ca36c7bf8845b37152f8bdea056ac807819d0173fd6d373511', (303, 226)),
    'Q65_fig2.png': ('a28ab30b9af3b5c7f8a179e376159dd4136984bcca6666c2a3ac47e330bed89d', (301, 230)),
    'Q65_fig3.png': ('ac7076647d8fa928576d22f74dc6aa8b08dfe743098cdefc6f5aaf606174be67', (234, 209)),
}
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex1-figures.zip') as archive:
    for name, (digest, size) in expected.items():
        raw = archive.read(name)
        assert hashlib.sha256(raw).hexdigest() == digest
        assert struct.unpack('>II', raw[16:24]) == size
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-kinetics-ex1-{name}').read_bytes()
q61, q65 = source[60], source[64]
assert q61['figures'] == ['Q61_fig1.png'] and not q61['option_figures']
assert bank[60]['img'] == ['pdf-figures/chemistry-chemical-kinetics-ex1-Q61_fig1.png']
assert not any(bank[60]['optionImages'])
assert q65['figures'] == ['Q65_fig1.png', 'Q65_fig2.png', 'Q65_fig3.png']
assert q65['option_figures'] == {label: [f'Q65_fig{index}.png'] for index, label in enumerate('ABC', 1)}
assert not bank[64]['img']
assert bank[64]['optionImages'] == [[f'pdf-figures/chemistry-chemical-kinetics-ex1-Q65_fig{index}.png']
                                    for index in (1, 2, 3)] + [[]]
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 686
print('PASS Kinetics I PDF p.7 Q58–68, p.11 keys, Q61 stem graph and printed Q65 option graphs')
