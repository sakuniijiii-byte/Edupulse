#!/usr/bin/env python3
"""Guard the visually checked Chemical Bonding III source page 22."""
import importlib.util
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('bonding_page', ROOT / 'scripts/pdf_bonding_iii_source_overrides.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert len(module.BONDING_III_PAGE_22) == 12
source = json.loads((ROOT / 'data/chemistry-chemical-bonding-ex3.json').read_text())
bank = json.loads((ROOT / 'data/chemistry-chemical-bonding-allen-pdf-chemical-bonding-ex3.json').read_text())
with zipfile.ZipFile(ROOT / 'images' / source['document_metadata']['figure_archive']) as z:
    for n in range(66, 78):
        q, live = source['questions'][n-1], bank['questions'][n-1]
        assert q['question_number'] == live['no'] == n and q['page'] == live['sourcePage'] == 22
        assert q['correct_answer'] == 'ABCD'[live['a'] - 1] == module.BONDING_III_PRINTED_KEYS[n-66]
        assert q['question_text'] == live['q']
        assert list(q['options'].values()) == live['o']
        if n in module.BONDING_III_PAGE_22:
            assert (q['question_text'], list(q['options'].values())) == module.BONDING_III_PAGE_22[n]
        if n == 66:
            assert q['option_figures'] == {letter: [f'Q66_fig{i}.png']
                                           for i,letter in enumerate('ABCD',1)}
            assert all(not text for text in q['options'].values())
            assert all(z.getinfo(f'Q66_fig{i}.png').file_size > 1000 for i in range(1,5))
            assert not live['img']
            assert all(len(figs) == 1 for figs in live['optionImages'])
        else:
            assert not q['figures'] and not live['img']
    assert source['questions'][71]['options']['B'] == r'$\mathrm{He_2}^{+}<\mathrm{O_2}^{-}<\mathrm{NO}<\mathrm{C_2}^{2-}$'
    assert source['questions'][76]['options']['D'] == r'$\mathrm{CN}^{-}$'
print('PASS: Chemical Bonding III PDF p.22 Q66–77 source keys, notation and diagrams match published bank')
