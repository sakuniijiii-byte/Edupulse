#!/usr/bin/env python3
"""Atomic Structure I pp.2–11: complete printed key, reviewed rows and crop bytes.

Page hashes freeze the visually reviewed source/Practice row snapshots; the
independent answer strings below were transcribed from the printed p.11 grid.
The source PDF is an external review input, not checked into this repository.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('atomic_i', ROOT/'scripts/pdf_atomic_i_remaining.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
source = json.loads((ROOT/'data/chemistry-atomic-structure-ex1.json').read_text())['questions']
bank = json.loads((ROOT/'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 132
assert [len(row) for row in m.ATOMIC_I_PRINTED_KEY_ROWS] == [15]*8+[12]
printed = ''.join(m.ATOMIC_I_PRINTED_KEY_ROWS)
page_ranges = {2:(1,14), 3:(15,30), 4:(31,44), 5:(45,60), 6:(61,73),
               7:(74,90), 8:(91,106), 9:(107,117), 10:(118,130), 11:(131,132)}
# Snapshot of all source-reviewed stems, choices, keys and figure placements,
# including unchanged rows. This is a regression guard, not a substitute for
# the visual source review that produced it.
page_sha256 = {
    2:'8bb182167219fbd3d2b6cfc86ca7ca53d752cb0cc171547247365f5105518c7d',
    3:'ca7d4948987640b0c2b10ea4a50e4f603d19ad70f9004ca9f6973df52ba48a2b',
    4:'277f7f4ac79d209e0df33a55b1114300401f59a39e9cb4d11852ce493327b751',
    5:'a834428334fb1ef760fdc40c564064c0eb59e25b2ea80e9e48420bfbfd493095',
    6:'5e84877d7f3c171d716fa74385e43fabc9c8f1b1a4f0402b7af6a80f8d074ebe',
    7:'caa76ac3cdbf4674235b3361414ddabb07b7a03393c429c80a0c2fff33ca7ff2',
    8:'6c83382a473c0f5bb3686858bdb06d42e40297789cf356ffd34ad776baf779a4',
    9:'20154239cfee7ab4df89012d5bc2993903e97a991fd8c4b6af27c87c34cb783a',
    10:'5d9a73c47070cef636837e5cfb705ac962d11001e06a3b2cf693a278091a7078',
    11:'707dbaf7568c8c233eee069224c42224cf6789b7d5f57b5838fc6ffc44bdbe25',
}
for page, (start, stop) in page_ranges.items():
    rows = source[start-1:stop]
    assert [q['question_number'] for q in rows] == list(range(start,stop+1))
    assert all(q['page'] == page for q in rows)
    fixture = [(q['question_number'], q['question_text'], list(q['options'].values()),
                q['correct_answer'], q['figures'], q['option_figures']) for q in rows]
    digest = hashlib.sha256(json.dumps(fixture,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    assert digest == page_sha256[page], f'p.{page} source-reviewed row snapshot changed'

for n, (q, live) in enumerate(zip(source,bank),1):
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage']
    assert q['question_text'] == live['q']
    assert list(q['options'].values()) == live['o']
    key = 'ABCD'[int(printed[n-1])-1]
    assert q['correct_answer'] == key == 'ABCD'[live['a']-1], f'Q{n}: printed p.11 key'
    assert live['acceptedCorrect'] == [live['a']-1]
    assert live['lockOrder'] is True
assert len(m.ATOMIC_I_REMAINING) == len(m.ATOMIC_I_REMAINING_KEYS) == 7
for n, (stem, choices) in m.ATOMIC_I_REMAINING.items():
    q = source[n-1]
    assert q['question_text'] == stem and list(q['options'].values()) == choices
    assert q['correct_answer'] == m.ATOMIC_I_REMAINING_KEYS[n]

figure_sha256 = {
    32:'850d1e7e02e9bc2040aeb91b2c293f4d9683c6e42eb755e873634187adeed5a6',
    44:'71ea84ff3697ba7b3446b37d5af953fa7a9025c0e0d73ddfe45a11e6b791775b',
    69:'1c6219591e87b5fa815a201aa63b72fbb74c8f7522600c3f29e124c8efc3f89a',
    71:'adb9b03b031cc2f5ff067ea63a6723b029f009fe2d26e2535e0381b29dba0089',
    112:'cdf140edeba3282793736f3d24284b5662d645c732bf70dd4619ec483bb52461',
    113:'0383aa1a346b7f5a0ee419cc3a7abacb3a577421bc338ae168e4310f7e37b9ce',
    117:'0a3bb9b2c343103c1ac413075cbcda576f553fd1157fa1b78e62c36464f40f45',
    131:'88b40e10b5c3703f55d2a2583ef3d9ea42e64a98bb7d15eb31d56c50371e6cfd',
}
with ZipFile(ROOT/'images/chemistry-atomic-structure-ex1-figures.zip') as archive:
    for n, expected in figure_sha256.items():
        q, live = source[n-1], bank[n-1]
        names = q['figures']
        assert names == [f'Q{n}_fig{i}.png' for i in range(1, len(names)+1)]
        if n in (69,71,117):
            assert len(names) == 1 and q['option_figures'] is None
            assert live['img'] == [f'pdf-figures/chemistry-atomic-structure-ex1-{names[0]}']
            assert not any(live['optionImages'])
        else:
            assert len(names) == 4 and not live['img']
            assert q['option_figures'] == {letter:[names[i]] for i,letter in enumerate('ABCD')}
            assert live['optionImages'] == [[f'pdf-figures/chemistry-atomic-structure-ex1-{name}'] for name in names]
        images = [archive.read(name) for name in names]
        assert hashlib.sha256(b''.join(images)).hexdigest() == expected
        for name, image in zip(names, images):
            assert (ROOT/'images/pdf-figures'/f'chemistry-atomic-structure-ex1-{name}').read_bytes() == image
assert json.loads((ROOT/'data/pdf-site-manifest.json').read_text())['figures'] == 686
print('PASS: Atomic I 132 source-page snapshots, 132 printed p.11 answers and 23 figure bytes/placements match Practice')
