#!/usr/bin/env python3
"""Kinetics Exercise I PDF p.9 Q80–93 and the p.11 printed key."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_kinetics_i_page9_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert list(module.KINETICS_I_PAGE9) == list(range(80, 94))
assert module.KINETICS_I_PAGE9_PRINTED_KEYS == 'CBACCDDBCCCDDD'
source = json.loads((ROOT / 'data/chemistry-chemical-kinetics-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-kinetics-allen-pdf-chemical-kinetics-ex1.json').read_text())['questions']
for n in range(80, 94):
    q, live = source[n-1], bank[n-1]
    stem, choices = module.KINETICS_I_PAGE9[n]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 9
    assert q['question_text'] == live['q'] == stem, n
    assert list(q['options'].values()) == live['o'] == choices, n
    key = module.KINETICS_I_PAGE9_PRINTED_KEYS[n-80]
    assert q['correct_answer'] == key and live['a'] == 'ABCD'.index(key)+1
    assert live['acceptedCorrect'] == ['ABCD'.index(key)]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'60^\circ\mathrm C' in source[82]['question_text']
assert source[83]['options'] == dict(zip('ABCD', [r'$T$', r'$\log T$', r'$\dfrac1T$', r'$\log\dfrac1T$']))
assert source[84]['options']['D'] == r'$\ln k$ v/s $\dfrac1T$'
assert source[85]['options']['A'] == r'$A/2.303$'
assert r'\lim_{T\to\infty}\log k' in source[85]['question_text']
assert r'6.0\times10^{14}\,\mathrm{s^{-1}}' in source[86]['question_text']
assert source[88]['options']['D'] == r'$3k^2$'
assert r'2\mathrm{N_2O_5}(g)\rightarrow4\mathrm{NO_2}(g)+\mathrm{O_2}(g)' in source[92]['question_text']
assert r'\frac12\mathrm{O_2}(g)' in source[92]['question_text']
assert source[92]['options']['D'] == r'$E_a=E_a^{\prime}$'
print('PASS Kinetics I PDF p.9 Q80–93, Arrhenius plots, N2O5 equations and printed keys')
