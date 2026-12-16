#!/usr/bin/env python3
"""Kinetics Exercise III p.16 Q1–7 and p.20 printed answers and Q6 table."""
import hashlib
import importlib.util
import json
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from pdf_kinetics_source_overrides import KINETICS_REVIEWED
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_iii_page16_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_III_PAGE16) == [5, 6, 7]
assert module.KINETICS_III_PAGE16_PRINTED_KEYS == 'BBCCBBA'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex3.json').read_text())['questions']
for n in range(1, 8):
    q, live = source[n-1], bank[n-1]
    if n <= 4:
        stem, choices, key, page = KINETICS_REVIEWED[3, n]
        assert page == 16
    else:
        stem, choices = module.KINETICS_III_PAGE16[n]
        key = module.KINETICS_III_PAGE16_PRINTED_KEYS[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 16
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    assert q['correct_answer'] == module.KINETICS_III_PAGE16_PRINTED_KEYS[n-1] == key
    assert live['a'] == 'ABCD'.index(key)+1 and live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 6:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert '1.2' not in source[5]['question_text'] and 'Initial Conc.' not in source[5]['question_text']
assert source[5]['figures'] == ['Q6_fig1.png'] and not source[5]['option_figures']
assert bank[5]['img'] == ['pdf-figures/chemistry-chemical-kinetics-ex3-Q6_fig1.png']
assert not any(bank[5]['optionImages'])
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex3-figures.zip') as archive:
    raw = archive.read('Q6_fig1.png')
    assert raw == (ROOT / 'images/pdf-figures/chemistry-chemical-kinetics-ex3-Q6_fig1.png').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == 'a3cbecbd5a91f31d7618b02ef1f68778a436f8a796a620726280789e8ab27dd1'
    assert struct.unpack('>II', raw[16:24]) == (818, 416)
assert r'$\mathrm{rate}=k[A][B]^2$' == source[5]['options']['A']
assert r'\rightleftharpoons' in source[6]['question_text']
print('PASS Kinetics III PDF p.16 Q1–7, p.20 key and complete Q6 data-table crop')
