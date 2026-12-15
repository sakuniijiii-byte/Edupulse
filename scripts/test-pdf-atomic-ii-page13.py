#!/usr/bin/env python3
"""Atomic Structure II PDF p.13 Q13–23 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_ii_page13_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.ATOMIC_II_PAGE13) == list(range(13, 24))
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex2.json').read_text())['questions']
for n in range(13, 24):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 13
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_II_PAGE13[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_II_PAGE13_PRINTED_KEYS[n-13] == 'ABCD'[live['a']-1]
    if n != 13:
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
q, live = source[12], bank[12]
assert q['figures'] == ['Q13_fig1.png'] and q['option_figures'] == {'C': ['Q13_fig1.png']}
assert live['optionImages'] == [[], [], ['pdf-figures/chemistry-atomic-structure-ex2-Q13_fig1.png'], []]
with ZipFile(ROOT / 'images/chemistry-atomic-structure-ex2-figures.zip') as archive:
    img = archive.read('Q13_fig1.png')
assert img == (ROOT / 'images/pdf-figures/chemistry-atomic-structure-ex2-Q13_fig1.png').read_bytes()
assert '175' in source[16]['question_text'] and 'd_{z^2}' in source[12]['options']['D']
print('PASS: Atomic Structure II PDF p.13 Q13–23 printed keys, orbital panel and live banks')
