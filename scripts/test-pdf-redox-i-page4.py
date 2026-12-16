#!/usr/bin/env python3
"""Redox Reactions I PDF p.4 Q37–52 and p.7 printed answer grid."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_i_page4_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_I_PAGE4_PRINTED_KEYS == 'BAABBBBABACADACC'
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 89
reviewed_rows = {
 37: '7f131fc117793796442634986619d629b3c9d4c9057a7e0298c7c71126cc8b5f',
 39: '2f97c64face0ac76695475640d6dc91c6a82e1a675bf053317ead8d40f471824',
 44: '9f1b0b484d2bc59f4c9ef350b9fe556639ab888dd562ace04eb78950e58f3154',
 45: 'b5bc438a6e12982b5dd71330fa36843c369006a1f811998d0086715575d588f6',
}
assert set(reviewed_rows) | set(printed.REDOX_I_PAGE4_REPAIRS) == set(range(37, 53))
for n in range(37, 53):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 4
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.REDOX_I_PAGE4_PRINTED_KEYS[n-37], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.REDOX_I_PAGE4_REPAIRS:
        assert (stem, options) == printed.REDOX_I_PAGE4_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert source[42]['options']['B'] == r'$\mathrm{Cl_2}+\mathrm{H_2O_2}\rightarrow2\mathrm{HCl}+\mathrm{O_2}$'
assert source[47]['question_text'].endswith(r'$\mathrm{N_2}\rightarrow\mathrm{NH_3}$ is')
assert source[48]['options']['D'] == r'$\frac{17}{3}$'
assert r'\mathrm{S_2O_3^{2-}}' in source[49]['question_text']
assert r'\mathrm{BrO_3^-}\rightarrow\mathrm{Br^-}' in source[51]['question_text']
assert r'\n' not in source[51]['question_text']
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 716 and manifest['figures_assigned_to_answer_choices'] == 516
print('PASS Redox I PDF p.4 Q37–52, p.7 keys, reactions and fractional choices')
