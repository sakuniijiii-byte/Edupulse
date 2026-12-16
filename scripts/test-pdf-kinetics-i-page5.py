#!/usr/bin/env python3
"""Chemical Kinetics Exercise I PDF p.5 Q32–43 and printed p.11 keys."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page5_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE5) == list(range(32, 44))
assert module.KINETICS_I_PAGE5_PRINTED_KEYS == 'BCBABABACDCA'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(32, 44):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE5[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE5_PRINTED_KEYS[n-32]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['option_figures'] and not any(live['optionImages'])
    if n < 43:
        assert not q['figures'] and not live['img']
assert source[31]['options']['B'] == r'$r=K[\mathrm{O_3}]^2[\mathrm{O_2}]^{-1}$'
assert source[32]['options']['C'] == r'$1\frac12$'
assert source[35]['options']['B'] == '1'  # retained source-checked Q36
assert source[38]['options']['D'] == r'$\mathrm{Rate}=K[\mathrm{NOCl}]^2$'
assert 'ZERO / FIRST' not in source[38]['options']['D']
assert r'\mathrm{mol\,L^{-1}\,s^{-1}}' in source[40]['question_text']
assert source[41]['options']['C'] == r'$t_{1/2}\propto a^0$'
assert source[42]['options']['A'] == r'$t_{1/2}$'
q, live = source[42], bank[42]
assert q['has_figure'] and q['figures'] == ['Q43_fig1.png'] and not q['option_figures']
assert live['img'] == ['pdf-figures/chemistry-chemical-kinetics-ex1-Q43_fig1.png']
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex1-figures.zip') as archive:
    raw = archive.read('Q43_fig1.png')
    assert hashlib.sha256(raw).hexdigest() == 'c021b33223a17fdeb3ddb7ad7787fab26f5aac9732ccbb7fcbb42350a68ff6a6'
    assert struct.unpack('>II', raw[16:24]) == (530, 357)
    assert raw == (ROOT / 'images/pdf-figures/chemistry-chemical-kinetics-ex1-Q43_fig1.png').read_bytes()
print('PASS Kinetics I PDF p.5 Q32–43, printed mechanisms, p.11 keys and Q43 graph')
