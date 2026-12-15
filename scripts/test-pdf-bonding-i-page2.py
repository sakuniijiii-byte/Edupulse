#!/usr/bin/env python3
"""Chemical Bonding I p.2 Q1–14, p.9 printed keys and Q14 stem diagram."""
import importlib.util
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_bonding_i_page2_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert module.BONDING_I_PAGE2_PRINTED_KEYS == 'BDCC CDBDD CADBD'.replace(' ', '')
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex1.json').read_text())
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex1.json').read_text())
for n in range(1, 15):
    q, live = source['questions'][n-1], bank['questions'][n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    assert q['correct_answer'] == module.BONDING_I_PAGE2_PRINTED_KEYS[n-1] == 'ABCD'[live['a']-1]
    assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
    if n in module.BONDING_I_PAGE2:
        assert (q['question_text'], list(q['options'].values())) == module.BONDING_I_PAGE2[n]
    if n != 14:
        assert not q['figures'] and not live['img'] and not any(live['optionImages'])
assert source['questions'][0]['options']['D'] == r'$\mathrm{NH_4}^{+}$'
assert source['questions'][13]['figures'] == ['Q14_fig1.png']
assert not source['questions'][13]['option_figures']
assert bank['questions'][13]['img'] == ['pdf-figures/chemistry-chemical-bonding-ex1-Q14_fig1.png']
assert not any(bank['questions'][13]['optionImages'])
with zipfile.ZipFile(ROOT / 'images/chemistry-chemical-bonding-ex1-figures.zip') as z:
    assert z.read('Q14_fig1.png') == (ROOT / 'images/pdf-figures/chemistry-chemical-bonding-ex1-Q14_fig1.png').read_bytes()
print('PASS Chemical Bonding I p.2 Q1–14 keys, ions and stem-only labelled compound')
