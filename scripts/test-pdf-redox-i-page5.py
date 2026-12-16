#!/usr/bin/env python3
"""Redox Reactions I printed PDF p.5 Q53–66 and p.7 key cells."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_i_page5_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_I_PAGE5_PRINTED_KEYS == 'CAACBBBBDACCAA'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 89
assert set(printed.REDOX_I_PAGE5_REPAIRS) == set(range(53, 67))
for n in range(53, 67):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    stem, options = q['question_text'], list(q['options'].values())
    assert (stem, options) == printed.REDOX_I_PAGE5_REPAIRS[n], n
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.REDOX_I_PAGE5_PRINTED_KEYS[n-53], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{[Fe(CN)_6]^{3-}}' in source[53]['question_text']
assert r'\mathrm{[Fe(CN)_6]^{4-}}' in source[53]['question_text']
assert source[60]['options']['D'] == r'$\frac35$'
assert r'\mathrm{Cr_2O_7^{2-}}+\mathrm{I^-}+\mathrm{H^+}' in source[59]['question_text']
assert r'\mathrm{ClO_4^-}' in source[63]['question_text']
assert source[64]['options']['A'] == r'$2\mathrm{CuI_2}\rightarrow\mathrm{CuI}+\mathrm{I_2}$'
assert all(r'\n' not in source[n-1]['question_text'] for n in range(53, 67))
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 716 and manifest['figures_assigned_to_answer_choices'] == 521
print('PASS Redox I PDF p.5 Q53–66, p.7 keys, all reactions and four fractions')
