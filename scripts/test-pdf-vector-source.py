#!/usr/bin/env python3
"""Regressions for the printed Physics vector pages and two symbol-font cases.

This is a targeted PDF-page review, not a claim that every exercise page is
mathematically or visually proofread.
"""
import importlib.util
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('vector_pages', ROOT / 'scripts/pdf_vector_source_overrides.py')
vector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vector)
assert len(vector.VECTOR_SOURCE_OVERRIDES) == 58
for exercise in (1, 2, 3):
    source = json.loads((ROOT / 'data' / f'physics-basic-mathematics-and-vectors-ex{exercise}.json').read_text())
    bank = json.loads((ROOT / 'data' / f'physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex{exercise}.json').read_text())
    for original, live in zip(source['questions'], bank['questions']):
        assert original['question_number'] == live['no']
        assert original['question_text'] == live['q']
        assert list(original['options'].values()) == live['o']
        assert live['a'] - 1 in live['acceptedCorrect']
        if (exercise, original['question_number']) in vector.VECTOR_SOURCE_OVERRIDES:
            text = original['question_text'] + '\n' + '\n'.join(original['options'].values())
            assert not re.search(r'[⃗ˆ]|\uf072|\uf088', text), (exercise, original['question_number'])
            assert all(option.strip() for option in original['options'].values())
    if exercise == 2:
        q = source['questions'][2]
        assert q['figures'] == ['Q3_fig1.png'] and not q['option_figures']
        with zipfile.ZipFile(ROOT / 'images' / source['document_metadata']['figure_archive']) as archive:
            assert archive.getinfo('Q3_fig1.png').file_size > 1000
        assert bank['questions'][2]['img'] == ['pdf-figures/physics-basic-mathematics-and-vectors-ex2-Q3_fig1.png']

for fn, exercise, number in [('chemistry-amines', 1, 36), ('chemistry-atomic-structure', 3, 43)]:
    q = json.loads((ROOT / 'data' / f'{fn}-ex{exercise}.json').read_text())['questions'][number - 1]
    assert not re.search(r'[⃗ˆ]', q['question_text'] + ' '.join(q['options'].values()))
assert 'N{\\equiv}C' in json.loads((ROOT / 'data/chemistry-amines-ex1.json').read_text())['questions'][35]['options']['A']
assert 'Hamiltonian operation' in json.loads((ROOT / 'data/chemistry-atomic-structure-ex3.json').read_text())['questions'][42]['question_text']
count = 0
for path in (ROOT / 'data').glob('*-ex[123].json'):
    document = json.loads(path.read_text())
    if 'document_metadata' not in document:
        continue
    for q in document['questions']:
        text = q['question_text'] + ' '.join(q['options'].values())
        assert not re.search(r'[⃗ˆ]', text), (path.name, q['question_number'])
        count += 1
assert count == 2642
print('PASS: 58 PDF-compared Physics vector rows, missing PQR triangle, two chemistry glyphs and zero orphaned vector marks in 2642 questions')
