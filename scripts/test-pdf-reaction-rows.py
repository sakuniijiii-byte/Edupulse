#!/usr/bin/env python3
"""Guard PDF-reviewed whole reaction/answer rows and their Practice positions.

The bounding boxes were separately inspected on the source PDF; this test
checks publication and assignment, not every question's PDF fidelity.
"""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
CASES = [
    ('chemistry-haloalkanes-and-haloarenes', 1, 20, 4),
    ('chemistry-amines', 2, 23, 5),
    ('chemistry-amines', 3, 30, 5),
    ('chemistry-alcohols-phenols-and-ethers', 2, 15, 5),
    ('chemistry-haloalkanes-and-haloarenes', 3, 12, 4),
    ('chemistry-reaction-mechanism', 1, 21, 4),
    ('chemistry-alcohols-phenols-and-ethers', 1, 32, 4),
    ('chemistry-amines', 3, 26, 5),
    ('chemistry-amines', 3, 12, 4),
    ('chemistry-reaction-mechanism', 1, 29, 4),
    ('chemistry-reaction-mechanism', 1, 54, 4),
    ('chemistry-amines', 3, 14, 4),
]
for slug, exercise, number, images in CASES:
    source = json.loads((DATA / f'{slug}-ex{exercise}.json').read_text())
    question = source['questions'][number - 1]
    assert question['question_number'] == number
    assert len(question['figures']) == images
    assert question['option_figures'] == {
        label: [f'Q{number}_fig{index + images - 3}.png']
        for index, label in enumerate('ABCD')
    }
    assert all(question['options'][letter] == '' for letter in 'ABCD')
    with zipfile.ZipFile(ROOT / 'images' / source['document_metadata']['figure_archive']) as archive:
        assert all(name in archive.namelist() for name in question['figures'])
    name = f'{slug}-ex{exercise}-q{number}'
    banks = list(DATA.glob(f'*-allen-pdf-{slug.removeprefix("chemistry-")}-ex{exercise}.json'))
    assert len(banks) == 1, (slug, banks)
    live = next(q for q in json.loads(banks[0].read_text())['questions'] if q['id'] == name)
    assert live['q'] == question['question_text']
    assert len(live['img']) == images - 4
    assert [len(group) for group in live['optionImages']] == [1, 1, 1, 1]
    assert all((ROOT / 'images' / ref).is_file() for group in [live['img'], *live['optionImages']] for ref in group)
    assert live['a'] - 1 in live['acceptedCorrect']
charge = json.loads((DATA / 'chemistry-reaction-mechanism-ex2.json').read_text())['questions'][17]
assert charge['question_number'] == 18 and '⊕' not in charge['question_text']
assert all(r'\overset{+}' in charge['options'][letter] for letter in 'ABCD')
assert not charge['figures']
visual = json.loads((DATA / 'chemistry-reaction-mechanism-ex2.json').read_text())['questions'][26]
assert visual['question_number'] == 27
assert all(visual['options'][letter] == '' and visual['option_figures'][letter] for letter in 'ABCD')
assert '⊕' not in visual['question_text']
print('PASS: fourteen PDF-checked reaction/charge corrections have complete, correctly assigned live-bank content')
