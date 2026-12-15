#!/usr/bin/env python3
"""Atomic Structure III PDF p.17 Q25–35 source-to-Practice guard."""
import importlib.util
import json
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_atomic_iii_page17_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert sorted(module.ATOMIC_III_PAGE17) == list(range(25, 36))
source = json.loads((ROOT / 'data/chemistry-atomic-structure-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex3.json').read_text())['questions']
for n in range(25, 36):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 17
    assert (q['question_text'], list(q['options'].values())) == module.ATOMIC_III_PAGE17[n]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    assert q['correct_answer'] == module.ATOMIC_III_PAGE17_PRINTED_KEYS[n-25] == 'ABCD'[live['a']-1]
    if n not in (25, 35):
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
q25, b25 = source[24], bank[24]
assert q25['figures'] == ['Q25_fig1.png'] and not q25['option_figures']
assert b25['img'] == ['pdf-figures/chemistry-atomic-structure-ex3-Q25_fig1.png']
assert not any(b25['optionImages'])
q35, b35 = source[34], bank[34]
assert q35['figures'] == [f'Q35_fig{i}.png' for i in range(1,5)]
assert q35['option_figures'] == {letter: [f'Q35_fig{i}.png'] for i,letter in enumerate('ABCD',1)}
assert b35['optionImages'] == [[f'pdf-figures/chemistry-atomic-structure-ex3-Q35_fig{i}.png'] for i in range(1,5)]
assert all(not x for x in q35['options'].values()) and not b35['img']
with ZipFile(ROOT / 'images/chemistry-atomic-structure-ex3-figures.zip') as archive:
    for name in q25['figures'] + q35['figures']:
        assert archive.read(name) == (ROOT / f'images/pdf-figures/chemistry-atomic-structure-ex3-{name}').read_bytes()
assert source[24]['options']['C'] == r'$\nu_3=\nu_2+\nu_1$'
assert source[32]['options']['B'] == r'$\ell=\frac{m-1}{2}$'
print('PASS Atomic Structure III PDF p.17 Q25–35 transition diagram, four matching choice tables and printed keys')
