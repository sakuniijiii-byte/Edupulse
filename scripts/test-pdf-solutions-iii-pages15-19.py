#!/usr/bin/env python3
"""Solutions III pp.15–19: Q23–65, source-cropped Q54 chart and entire key."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
def load(page):
    name = f'pdf_solutions_iii_page{page}_overrides'
    spec = importlib.util.spec_from_file_location(name, ROOT / f'scripts/{name}.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
pages = {p:load(p) for p in (13,15,16,17,18)}
key = ''.join(pages[13].SOLUTIONS_III_PRINTED_KEY_ROWS)
source = json.loads((ROOT / 'data/chemistry-solutions-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex3.json').read_text())['questions']
assert len(source) == len(bank) == len(key) == 65
repairs = {}
for page,nums in ((15,{25,28,29,33,34}),(16,{35,37,38,40,41,42,43,44,45}),
                  (17,{46,48,49,51,54,55}),(18,{57,60,62,63})):
    checked = getattr(pages[page], f'SOLUTIONS_III_PAGE{page}_REPAIRS')
    assert set(checked) == nums
    repairs.update(checked)
for n,(q,live) in enumerate(zip(source,bank),1):
    assert q['question_number'] == live['no'] == n
    assert q['correct_answer'] == key[n-1] and live['a'] == 'ABCD'.index(key[n-1])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    if n < 23: continue
    page = 15 if n <= 34 else 16 if n <= 45 else 17 if n <= 55 else 18 if n <= 63 else 19
    assert q['page'] == live['sourcePage'] == page, n
    stem,opts = q['question_text'],list(q['options'].values())
    assert stem == live['q'] and opts == live['o'] and len(opts) == 4, n
    if n in repairs: assert (stem,opts) == repairs[n], n
    if n != 54:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages']),n
assert source[24]['options']['A'] == r'$(\mathrm{CH_3})_2\mathrm{CO}+\mathrm{C_2H_5OH}$'
assert r'$\frac{\Delta T_f}{K_f}$' in source[32]['question_text']
assert r'$\alpha=\frac{i-1}{x+y-1}$' == source[39]['options']['C']
assert 'Gas | $K_H$/kbar' in source[56]['question_text']
assert r'$\frac{d\ln P}{dt}=+\frac{\Delta H_v}{RT^2}$' in source[59]['question_text']
q,live = source[53],bank[53]
assert q['figures'] == ['Q54_fig1.png'] and q['option_figures'] is None
assert len(live['img']) == 1 and not any(live['optionImages'])
assert live['img'] == ['pdf-figures/chemistry-solutions-ex3-Q54_fig1.png']
name = 'Q54_fig1.png'
with zipfile.ZipFile(ROOT / 'images/chemistry-solutions-ex3-figures.zip') as archive:
    assert name in archive.namelist() and len(archive.namelist()) == 1
    b = archive.read(name)
    assert b == (ROOT / 'images/pdf-figures/chemistry-solutions-ex3-Q54_fig1.png').read_bytes()
    assert hashlib.sha256(b).hexdigest() == '6e87f28b498ff067480cce8fe435651675a8797913f56893dc93f6d32d4bebdc'
    with Image.open(ROOT / 'images/pdf-figures/chemistry-solutions-ex3-Q54_fig1.png') as im:
        assert im.size == (661,428)
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['questions'] == 2642 and manifest['figures'] == 766
assert manifest['figures_assigned_to_answer_choices'] == 566
print('PASS Solutions III pp.15–19 Q23–65, 65 printed keys and complete source graph')
