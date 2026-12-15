#!/usr/bin/env python3
"""Guard three visually compared printed exercises and their Practice banks."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_cross_page_math_overrides.py')
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)
assert len(source.CROSS_PAGE_REVIEWED) == 3
site_chapters = {
    'chemistry-chemical-equilibrium': 'chemistry-chemical-and-ionic-equilibrium',
    'chemistry-chemical-bonding': 'chemistry-chemical-bonding',
    'chemistry-redox-reactions': 'chemistry-electrochemistry-and-redox-reactions',
}
for (slug, ex, n), (stem, choices, page, key) in source.CROSS_PAGE_REVIEWED.items():
    q = json.loads((ROOT / f'data/{slug}-ex{ex}.json').read_text())['questions'][n-1]
    bank_path = ROOT / f'data/{site_chapters[slug]}-allen-pdf-{slug.removeprefix("chemistry-")}-ex{ex}.json'
    live = json.loads(bank_path.read_text())['questions'][n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == page
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o'] == choices
    assert q['correct_answer'] == 'ABCD'[live['a']-1] == key
    assert not q['figures'] and not live['img']
print('PASS: equilibrium III Q51, bonding II Q53 and redox I Q33 match printed math and live banks')
