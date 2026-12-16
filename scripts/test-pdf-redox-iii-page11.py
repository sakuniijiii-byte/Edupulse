#!/usr/bin/env python3
"""Redox Reactions III PDF p.11 Q12–20 and printed 23-key grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f'scripts/pdf_redox_iii_{name}_overrides.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
p10, printed = load('page10'), load('page11')
assert p10.REDOX_III_PRINTED_KEY == 'BDAAADBDACBAACDBCDCBCBA'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex3.json').read_text())['questions']
assert len(source) == len(bank) == len(p10.REDOX_III_PRINTED_KEY) == 23
assert set(printed.REDOX_III_PAGE11_REPAIRS) == set(range(12, 21))
for n, (q, live) in enumerate(zip(source, bank), 1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == p10.REDOX_III_PRINTED_KEY[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    if not 12 <= n <= 20:
        continue
    assert q['page'] == live['sourcePage'] == 11
    stem, options = printed.REDOX_III_PAGE11_REPAIRS[n]
    assert (q['question_text'], list(q['options'].values())) == (stem, options), n
    assert stem == live['q'] and options == live['o'], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert 'Column-I\n' in source[17]['question_text'] and 'Column-II\n' in source[17]['question_text']
assert '(P) 8' in source[17]['question_text']  # source repeats P, choices mention S
assert 'A $\\rightarrow$ R; B $\\rightarrow$ S; C $\\rightarrow$ Q; D $\\rightarrow$ P' == source[17]['options']['D']
assert 'A $\\rightarrow$ R; B $\\rightarrow$ P; C $\\rightarrow$ S; D $\\rightarrow$ Q' == source[18]['options']['C']
assert r'\mathrm{MnO_4^-}' in source[16]['options']['D']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 769 and manifest['figures_assigned_to_answer_choices'] == 568
print('PASS Redox III PDF p.11 Q12–20, matching lists and 23-answer grid')
