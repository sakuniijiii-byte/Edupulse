#!/usr/bin/env python3
"""PDF Chemical Kinetics Exercise I p.3 Q10–19 and p.11 answer grid."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page3_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE3) == list(range(10, 20))
assert module.KINETICS_I_PAGE3_PRINTED_KEYS == 'DBDCABCBBA'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(10, 20):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE3[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE3_PRINTED_KEYS[n-10]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n < 16:
        assert not q['figures'] and not live['img']
    else:
        assert q['figures'] == [f'Q{n}_fig1.png']
        assert live['img'] == [f'pdf-figures/chemistry-chemical-kinetics-ex1-Q{n}_fig1.png']
        assert 'Exp.' not in stem and '0.0' not in stem
assert source[9]['options']['D'] == '16'
assert source[10]['options']['D'] == r'$\frac1{27}$ times'
assert r'[A]^{1/2}[B]^{1/3}[C]^{1/4}' in source[11]['question_text']
assert source[11]['options']['D'] == r'$\frac{13}{12}$'
assert source[12]['options']['C'] == r'$\mathrm{Rate}=K(C_x)^{1.5}(C_y)^{-1}(C_z)^0$'
assert source[14]['options']['B'] == r'$1\frac12$'
assert source[15]['options']['C'] == r'$\mathrm{Rate}=K[A][B]^3$'
assert source[17]['options']['B'] == r'$r=K[A][B]^2$'
expected = {
    16: ('122f131fd797f9ccb0039418947fe2ea43984086ba2e7599e7aed0fc7ce53727', (658, 285)),
    17: ('3d7fa963ba27d10f780b098a60474ea27c6daef5fd857f582a58830ff1801467', (743, 344)),
    18: ('a1d2291bee05d0352fc74adcf8c9745b9af70d6ea06a79f094be953a39a6ee92', (764, 275)),
    19: ('a9f696e74ee2f2c0cd6af1c0fb26889da025a947c8fa059ca0d00485347a53ae', (717, 276)),
}
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex1-figures.zip') as archive:
    for n, (digest, dimensions) in expected.items():
        raw = archive.read(f'Q{n}_fig1.png')
        assert hashlib.sha256(raw).hexdigest() == digest
        assert raw == (ROOT / 'images/pdf-figures' / f'chemistry-chemical-kinetics-ex1-Q{n}_fig1.png').read_bytes()
        assert struct.unpack('>II', raw[16:24]) == dimensions
print('PASS Kinetics I PDF p.3 Q10–19, p.11 keys and four complete data tables')
