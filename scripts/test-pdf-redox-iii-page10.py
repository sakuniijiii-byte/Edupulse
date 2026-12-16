#!/usr/bin/env python3
"""Redox Reactions III PDF p.10 Q1–11 and p.12 printed answer grid."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_iii_page10_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_III_PRINTED_KEY == 'BDAAADBDACBAACDBCDCBCBA'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex3.json').read_text())['questions']
assert len(source) == len(bank) == len(printed.REDOX_III_PRINTED_KEY) == 23
assert set(printed.REDOX_III_PAGE10_REPAIRS) == set(range(1, 12))
for n, (q, live) in enumerate(zip(source, bank), 1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == printed.REDOX_III_PRINTED_KEY[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    if n > 11:
        continue
    assert q['page'] == live['sourcePage'] == 10
    stem, options = printed.REDOX_III_PAGE10_REPAIRS[n]
    assert (q['question_text'], list(q['options'].values())) == (stem, options), n
    assert stem == live['q'] and options == live['o'], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[4]['options']['C'] == r'Oxidation number of oxygen is $-\frac{1}{2}$ in superoxides'
assert r'\mathrm{XeF_5^-}' in source[7]['question_text']
assert r'\frac{z}{2}+\mathrm{H_2O}' in source[9]['question_text']  # unusual printed + sign kept
assert source[10]['question_text'].count(r'\rightarrow') == 4
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 751 and manifest['figures_assigned_to_answer_choices'] == 557
print('PASS Redox III PDF p.10 Q1–11 and complete 23-answer grid')
