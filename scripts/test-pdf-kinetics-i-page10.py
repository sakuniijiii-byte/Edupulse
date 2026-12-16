#!/usr/bin/env python3
"""Kinetics Exercise I PDF p.10 Q94–101, printed key and Q97 plot choices."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page10_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE10) == list(range(94, 102))
assert module.KINETICS_I_PAGE10_PRINTED_KEYS == 'ADCCCDDC'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(94, 102):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE10[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 10
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE10_PRINTED_KEYS[n-94]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 97:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[93]['options']['A'] == r'$\Delta H=0$'
assert r'30\,\mathrm{kJ\,mol^{-1}}' in source[95]['question_text']
assert source[97]['options']['C'] == r'Fraction of molecules possessing energy $\geq E_{\mathrm{Th}}$ (Threshold energy) increases'
assert source[98]['options'] == dict(zip('ABCD', [
    r'$\dfrac{10}{2.303R\times298\times308}$',
    r'$\dfrac{2.303\times10}{298\times308R}$',
    r'$\dfrac{0.693R\times10}{290\times308}$',
    r'$\dfrac{0.693R\times298\times308}{10}$']))
assert source[99]['options']['A'] == 'A certain minimum amount of energy'
assert source[100]['correct_answer'] == 'C'
q, live = source[96], bank[96]
names = [f'Q97_fig{i}.png' for i in range(1, 5)]
assert q['figures'] == names and q['options'] == dict.fromkeys('ABCD', '')
assert q['option_figures'] == {letter: [names[i]] for i, letter in enumerate('ABCD')}
assert not live['img'] and live['optionImages'] == [
    [f'pdf-figures/chemistry-chemical-kinetics-ex1-{name}'] for name in names]
expected = [
    ('658370c3077c16714d31b7cfdea4194755676deca972c8fbfb7919543b7beb0d', (849, 240)),
    ('0163c568ddfdb0fe36834d0644e4bef47c92c17c8cbdcf730f839ad4ea2e78a1', (849, 289)),
    ('c620ce6bb42164465a961b5f9bbd44fc42c4d58ceff5ea39cda42560077b0e24', (849, 289)),
    ('9b8309d71f4f8505cf7baa96ac7ff1ddf079394c7bdd7e060bd2984f4ec9db78', (849, 291)),
]
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex1-figures.zip') as archive:
    for name, (digest, dimensions) in zip(names, expected):
        raw = archive.read(name)
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-kinetics-ex1-{name}').read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        assert struct.unpack('>II', raw[16:24]) == dimensions
print('PASS Kinetics I PDF p.10 Q94–101, Q97 printed plots, Q99 fractions and printed keys')
