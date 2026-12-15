#!/usr/bin/env python3
"""Source-checked regressions for nested choice references and column headings.

Run after extraction and publication. These targeted cases do not imply that
all 2,642 questions or 760 diagrams have been visually proofread against PDFs.
"""
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('extractor', ROOT / 'scripts/extract-exercise-pdfs.py')
extractor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(extractor)

stem, choices = extractor.split_options('A question\n(1) first (2) second\n(3) Both (1) and (2) are right (4) fourth')
assert stem == 'A question'
assert choices == {'A': 'first', 'B': 'second',
                   'C': 'Both (1) and (2) are right', 'D': 'fourth'}

# The numbered references in these actual PDF answers were previously treated
# as fresh option markers. The last nine rows include two printed matching
# columns / reagent steps where (1)–(5) are not answer labels at all.
references = [
    ('chemistry-chemical-bonding', 1, 104, 'D', 'Both (1) and (2)'),
    ('chemistry-chemical-kinetics', 1, 103, 'D', 'Both (1) & (2)'),
    ('chemistry-ionic-equilibrium', 1, 34, 'D', 'Both (1) and (2)'),
    ('chemistry-mole-concept', 1, 24, 'C', 'both (1) & (2) are correct'),
    ('chemistry-p-block', 2, 17, 'C', 'Both (1) and (2)'),
    ('chemistry-purification-and-analysis', 1, 10, 'D', 'Both (1) and (2)'),
    ('chemistry-solutions', 3, 20, 'C', 'Both (1) and (2)'),
    ('physics-basic-mathematics-and-vectors', 1, 8, 'C', 'Both (1) and (2)'),
]
for slug, exercise, number, label, text in references:
    source = json.loads((ROOT / 'data' / f'{slug}-ex{exercise}.json').read_text())
    q = source['questions'][number - 1]
    assert q['options'][label] == text, (slug, number, q['options'][label])

halo = json.loads((ROOT / 'data/chemistry-haloalkanes-and-haloarenes-ex2.json').read_text())['questions'][4]
assert all('X =' in halo['options'][letter] and 'Y =' in halo['options'][letter] for letter in 'ABCD')
assert halo['options']['A'] == 'X = 1-Butyne ; Y = 3-Hexyne'
assert halo['options']['B'] == 'X = 2-Butyne ; Y = 3-Hexyne'
assert halo['options']['C'] == 'X = 2-Butyne ; Y = 2-Hexyne'
assert halo['options']['D'] == 'X = 1-Butyne ; Y = 2-Hexyne'
assert 'NaNH_2' in halo['question_text'] and 'X and Y are :' in halo['question_text']

alcohol = json.loads((ROOT / 'data/chemistry-alcohols-phenols-and-ethers-ex3.json').read_text())['questions'][3]
assert len(alcohol['figures']) == 2 and not alcohol['option_figures']
assert 'Column-II' in alcohol['question_text'] and '(5) Rearrangement reaction' in alcohol['question_text']
assert [re.sub(r'\$\\rightarrow\$', '→', alcohol['options'][key]) for key in 'ABCD'] == [
    'a, d → 1 , b → 4, c → 2 , e → 1',
    'e, a, d → 1 , b → 4, c → 3',
    'a, e → 1 , b → 4, c → 2 , d → 5',
    'a, c → 1 , b → 4, e → 3 , d → 5',
]
for slug, exercise, number in [(x[0], x[1], x[2]) for x in references] + [
    ('chemistry-haloalkanes-and-haloarenes', 2, 5),
    ('chemistry-alcohols-phenols-and-ethers', 3, 4),
]:
    source = json.loads((ROOT / 'data' / f'{slug}-ex{exercise}.json').read_text())
    q = source['questions'][number - 1]
    source_slug = slug.removeprefix('chemistry-').removeprefix('physics-')
    banks = list((ROOT / 'data').glob(f'*-allen-pdf-{source_slug}-ex{exercise}.json'))
    assert len(banks) == 1, (slug, banks)
    live = next(x for x in json.loads(banks[0].read_text())['questions']
                if x['id'] == f'{slug}-ex{exercise}-q{number}')
    assert live['q'] == q['question_text']
    assert live['o'] == list(q['options'].values())
    assert live['a'] - 1 in live['acceptedCorrect']

assert extractor.SUBSECTION_FOOTER.sub('', 'A choice\nRATE LAW / ORDER / MOLECULARITY') == 'A choice'
assert extractor.CHOICE_FOOTER.sub('', '1.32 m\n/ NEET (UG) 2020') == '1.32 m'
assert extractor.clean('> FCH2COOHGC0062') == '> FCH2COOH'
print('PASS: 10 PDF-reviewed answer-boundary cases agree with published banks; publisher footer regressions pass')
