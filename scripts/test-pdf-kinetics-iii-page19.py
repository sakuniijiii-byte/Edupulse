#!/usr/bin/env python3
"""Chemical Kinetics III PDF p.19 Q28–33 and printed p.20 answer grid."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_iii_page19_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_III_PAGE19) == list(range(28, 34))
assert module.KINETICS_III_PAGE19_PRINTED_KEYS == 'DDABAB'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex3.json').read_text())['questions']
for n in range(28, 34):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_III_PAGE19[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 19
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_III_PAGE19_PRINTED_KEYS[n-28]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    if n != 31:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert 'feasability' in source[27]['options']['A']  # the publisher's spelling
assert r'$t_{1/2}$' in source[28]['question_text']
assert source[30]['options']['B'] == '(A)-(III), (B)-(I), (C)-(IV), (D)-(II)'
assert r'$\mathrm{KMnO_4}$' in source[32]['question_text']
assert source[30]['figures'] == ['Q31_fig1.png'] and not source[30]['option_figures']
assert bank[30]['img'] == ['pdf-figures/chemistry-chemical-kinetics-ex3-Q31_fig1.png']
assert not any(bank[30]['optionImages'])
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-kinetics-ex3-figures.zip') as archive:
    raw = archive.read('Q31_fig1.png')
    assert raw == (ROOT / 'images/pdf-figures/chemistry-chemical-kinetics-ex3-Q31_fig1.png').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '80f2cf3d25a986503fd35e4273d07daac2430d48fd74b42542b8a694c4cff464'
    assert struct.unpack('>II', raw[16:24]) == (917, 750)
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 712 and manifest['figures_assigned_to_answer_choices'] == 509
print('PASS Kinetics III p.19 Q28–33, p.20 keys and source-cropped two-column Q31 matching table')
