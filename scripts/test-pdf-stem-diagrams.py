#!/usr/bin/env python3
"""Regression checks for PDF-reviewed letter-labelled stem diagrams.

This guards the mapping/labels and figure count, not visual fidelity of other
questions. Source pages and resulting panel PNGs were reviewed independently.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
EXPECTED = {
    ('chemistry-classification-and-nomenclature', 1, 17): 1,
    ('chemistry-classification-and-nomenclature', 1, 20): 1,
    ('chemistry-classification-and-nomenclature', 1, 49): 1,
    ('chemistry-haloalkanes-and-haloarenes', 1, 16): 3,
    ('chemistry-haloalkanes-and-haloarenes', 3, 5): 2,
    ('chemistry-reaction-mechanism', 1, 44): 1,
    ('chemistry-reaction-mechanism', 1, 52): 1,
}
for (slug, ex, number), count in EXPECTED.items():
    original = json.loads((DATA / f'{slug}-ex{ex}.json').read_text())['questions'][number - 1]
    assert original['question_number'] == number
    assert len(original['figures']) == count, (slug, ex, number)
    assert not original['option_figures'], (slug, ex, number)
    assert original['options'] and all(original['options'][letter] for letter in 'ABCD')
    bank = json.loads((DATA / f'chemistry-{"general-organic-chemistry" if slug in ("chemistry-classification-and-nomenclature", "chemistry-reaction-mechanism") else "haloalkanes-and-haloarenes"}-allen-pdf-{slug.removeprefix("chemistry-")}-ex{ex}.json').read_text())
    published = next(q for q in bank['questions'] if q['id'] == f'{slug}-ex{ex}-q{number}')
    assert len(published['img']) == count and published['optionImages'] == [[], [], [], []]
    assert published['q'] == original['question_text']
    for name in published['img']:
        assert (ROOT / 'images' / name).is_file(), name
    if (slug, ex, number) == ('chemistry-haloalkanes-and-haloarenes', 1, 16):
        assert original['figure_labels'] == published['figureLabels'] == ['(b)', '(c)', '(d)']
        assert '(a) Ph' in published['q'] and 'CH}_2' in published['q']
        assert published['o'][0] == 'a > c > b > a'  # retain the source's printed typo
halo = json.loads((DATA / 'chemistry-haloalkanes-and-haloarenes-ex1.json').read_text())['questions'][8]
assert halo['question_number'] == 9 and halo['correct_answer'] == 'C'
assert all(option.endswith('^{+}$') for option in halo['options'].values())
assert not halo['figures'] and '⊕' not in halo['question_text']
alcohol = json.loads((DATA / 'chemistry-alcohols-phenols-and-ethers-ex3.json').read_text())['questions'][14]
assert alcohol['question_number'] == 15 and len(alcohol['figures']) == 5
assert alcohol['option_figures'] == {key: [f'Q15_fig{i}.png'] for i, key in enumerate('ABCD', 2)}
assert all(alcohol['options'][key] == '' for key in 'ABCD')
bank = json.loads((DATA / 'chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex3.json').read_text())
q = next(q for q in bank['questions'] if q['id'] == 'chemistry-alcohols-phenols-and-ethers-ex3-q15')
assert len(q['img']) == 1 and [len(group) for group in q['optionImages']] == [1, 1, 1, 1]
assert all((ROOT / 'images' / name).is_file() for group in [q['img'], *q['optionImages']] for name in group)
print('PASS: 8 PDF-reviewed diagram questions, source and browser banks agree')
