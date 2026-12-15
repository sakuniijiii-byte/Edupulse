#!/usr/bin/env python3
"""Chemical Equilibrium III PDF pp.16–17 Q48–56, printed keys and chart crop."""
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
source = json.loads((ROOT / 'data/chemistry-chemical-equilibrium-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-chemical-and-ionic-equilibrium-allen-pdf-chemical-equilibrium-ex3.json').read_text())['questions']
for page, start, stop in [(16, 48, 54), (17, 55, 56)]:
    spec = importlib.util.spec_from_file_location('source', ROOT / f'scripts/pdf_equilibrium_iii_page{page}_overrides.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    checked = getattr(module, f'EQUILIBRIUM_III_PAGE{page}')
    keys = getattr(module, f'EQUILIBRIUM_III_PAGE{page}_PRINTED_KEYS')
    assert sorted(checked) == list(range(start,stop+1))
    for n in range(start,stop+1):
        q, live = source[n-1], bank[n-1]
        assert q['question_number'] == live['no'] == n
        assert q['page'] == live['sourcePage'] == page
        assert (q['question_text'], list(q['options'].values())) == checked[n]
        assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
        assert q['correct_answer'] == keys[n-start] == 'ABCD'[live['a']-1]
        assert not any(live['optionImages'])
        if n != 49:
            assert not q['figures'] and not live['img']
        else:
            assert q['figures'] == ['Q49_fig1.png']
            assert live['img'] == ['pdf-figures/chemistry-chemical-equilibrium-ex3-Q49_fig1.png']
            archive = ROOT / 'images/chemistry-chemical-equilibrium-ex3-figures.zip'
            image = ROOT / 'images/pdf-figures' / 'chemistry-chemical-equilibrium-ex3-Q49_fig1.png'
            with zipfile.ZipFile(archive) as z:
                assert z.namelist() == ['Q49_fig1.png']
                assert image.read_bytes() == z.read('Q49_fig1.png')
assert r'\frac{[\mathrm{gas(aq)}]}{[\mathrm{gas(g)}]}' in source[51]['question_text']
assert r'\underset{\text{deep red}}' in source[55]['question_text']
print('PASS Chemical Equilibrium III pp.16–17 Q48–56, complete Q49 diagram and printed keys')
