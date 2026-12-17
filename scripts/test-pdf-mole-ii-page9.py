#!/usr/bin/env python3
"""Mole Concept II PDF p.9 Q23–24 and the complete 24-answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_ii_page9_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_II_PRINTED_KEY_ROWS == ('CAAABDBBCCACDAD', 'CCBDAAABA')
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex2.json').read_text())['questions']
assert len(source) == len(bank) == 24
for n in (23, 24):
    q, live = source[n-1], bank[n-1]
    stem, choices = printed.MOLE_II_PAGE9[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 9
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o'] == choices
    expected = printed.MOLE_II_PRINTED_KEY_ROWS[1][n-16]
    assert q['correct_answer'] == expected and live['a'] == 'ABCD'.index(expected)+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
for start, expected in zip((0, 15), printed.MOLE_II_PRINTED_KEY_ROWS):
    assert ''.join(q['correct_answer'] for q in source[start:start+len(expected)]) == expected
    assert ''.join('ABCD'[q['a']-1] for q in bank[start:start+len(expected)]) == expected
assert r'\mathrm{g\,mL^{-1}}' in source[22]['question_text']
assert r'\xrightarrow{1200\,\mathrm K}' in source[23]['question_text']
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 712
print('PASS Mole Concept II p.9 Q23–24 and complete 24-key printed grid')
