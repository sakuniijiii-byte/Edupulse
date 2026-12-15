#!/usr/bin/env python3
"""Regression guard for publisher headers, index stamps, and exam-year footers.

Run with .venv/bin/python after extraction/publication. A clean automated check
is not a substitute for proofreading each printed PDF question and diagram.
"""
import json
import re
from pathlib import Path

import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('exercise_extractor', ROOT / 'scripts/extract-exercise-pdfs.py')
extractor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(extractor)

assert extractor.CODE.sub('', 'PO113 EM0028 NMC0210') == '  '
assert extractor.CODE.sub('', 'H2O NO2 SO4') == 'H2O NO2 SO4'
assert extractor.CHOICE_FOOTER.sub('', 'Choice\n\nRE-AIPMT-2015') == 'Choice'
assert extractor.SUBSECTION_FOOTER.sub('', 'Choice\n\nHYBRIDISATION') == 'Choice'
assert extractor.SUBSECTION_FOOTER.sub('', 'Choice\n\nN NO') == 'Choice\n\nN NO'

count = 0
for path in sorted((ROOT / 'data').glob('*-ex[123].json')):
    doc = json.loads(path.read_text())
    if 'document_metadata' not in doc:
        continue
    for question in doc['questions']:
        for text in question['options'].values():
            assert not extractor.CODE.search(text), (path.name, question['question_number'], text)
            assert not extractor.CHOICE_FOOTER.search(text), (path.name, question['question_number'], text)
            assert not extractor.SUBSECTION_FOOTER.search(text), (path.name, question['question_number'], text)
            assert not re.search(r'\n\s*HYPERCONJUGATION\s*$', text), (path.name, question['question_number'], text)
        count += 1

# Checked against the printed Chemical Bonding subsection boundary and the
# publisher's index marks in Purification and Analysis.
bonding = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())['questions']
assert bonding[1]['options']['D'] == 'All of these'
assert 'COVALENT BOND :' in bonding[1]['source_transcription']
purification = json.loads((ROOT / 'data/chemistry-purification-and-analysis-ex1.json').read_text())['questions']
assert purification[1]['options']['D'] == 'Organic compounds used in medicine'
assert not re.search(r'\bPO\d{3}\b', purification[1]['source_transcription'])
# Real PDF page boundaries: these are publisher subsection titles / index
# stamps, not fourth-answer content. Guard single-newline headings too.
for slug, ex, number, leaked in [
    ('chemistry-atomic-structure', 1, 86, 'QUANTUM NUMBERS'),
    ('chemistry-atomic-structure', 1, 111, 'RULES FOR FILLING OF ORBITALS'),
    ('chemistry-chemical-bonding', 1, 40, 'DIPOLE MOMENT'),
    ('chemistry-chemical-bonding', 1, 57, 'MOLECULAR ORBITAL THEORY'),
    ('chemistry-chemical-kinetics', 1, 9, 'RATE LAW / ORDER / MOLECULARITY'),
    ('chemistry-coordination-compounds', 1, 80, 'ORGANOMETALLIC COMPOUNDS'),
    ('chemistry-mole-concept', 1, 32, 'QUESTIONS BASED ON STOICHIOMETRY'),
    ('chemistry-periodic-table', 1, 92, 'ELECTRONEGATIVITY'),
    ('chemistry-reaction-mechanism', 3, 19, 'GC0062'),
    ('chemistry-redox-reactions', 1, 36, 'APPLICATIONS OF REDOX REACTIONS'),
    ('chemistry-solutions', 1, 25, "SOLUBILITY (HENRY'S LAW)"),
    ('chemistry-solutions', 1, 31, 'IDEAL AND NON-IDEAL SOLUTIONS'),
    ('chemistry-solutions', 2, 15, '/ NEET (UG) 2020'),
]:
    q = json.loads((ROOT / 'data' / f'{slug}-ex{ex}.json').read_text())['questions'][number - 1]
    assert leaked not in ' '.join(q['options'].values()), (slug, ex, number, leaked)
assert count == 2642
print(f'OK: {count} exercise choices free of known publisher footer leaks')
