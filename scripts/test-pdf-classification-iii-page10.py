#!/usr/bin/env python3
"""Source-checked Classification Exercise III p.10 Q1–10 and p.13 key."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('overrides', R/'scripts/pdf_classification_iii_page10_overrides.py')
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
source = json.loads((R/'data/chemistry-classification-and-nomenclature-ex3.json').read_text())['questions']
bank = json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex3.json').read_text())['questions']
assert len(source) == len(bank) == 28
# The complete grid has two rows of fifteen and thirteen cells, respectively.
assert ''.join(q['correct_answer'] for q in source) == 'DCBCCBCDBCCBAAADBCCDDDDAAACC'
assert r.CLASSIFICATION_III_PAGE10_KEYS == 'DCBCCBCDBC'
rows = {
    1: 'f2266066f8c83aad8bb01c24cd70265e469ac3415ce3973e0116ffbd0d9bee4b',
    2: '182e4f0b75ff872a9a6ede7860fd5ea8fa7fd03a000134ae6a74b7464af56137',
    3: '75a4ec5f7e362f373bc0c6f678bce35536b073828f9d7632658c32831a7f1df5',
    4: 'd70951d3785156e60fc880609bf4a95333b4efd3e918399dc867d750b0fdef16',
    5: 'c0be5cb226abcb6846b0a31407abe03449fb67667f53dc5801d59a09e3c692bf',
    6: '9a59379a51a2169f7db1cdc570a7750e50c0e6c9dea64c002ebfb36e3782f54e',
    7: '1162db642b899bd20ff5ef572443c812e63674982f587f33dcc177920b382992',
    8: 'd33440e1b3390470e73de53f0da42714a8792474433ad7a3a91172515dc3bc7a',
    9: '59e206598a3ba54ca05f7e31e80b9a73fd702f91eb13876c758e6ad7229d44af',
    10: '4c5d7c854b008689871e5b135e1c02741ff1583aaa23bff957a73c71b544f525',
}
figures = {
    1: 'e47056fae93e17f41f3af6c897577fc85981d3d612eae578133c46eb19f218a7',
    3: '65b0e7a722738b7769b82dc6815d45b4529b251c188f8cb21157685c74be79a4',
    4: 'c52e70be70753c552c64288900077a67924013a16ded51e5d0368c47e81c0bd8',
    8: 'fea38be66082660ab2aeaddce3e3c979582e755b18903478174c1db72fa05239',
}
assert r.CLASSIFICATION_III_PAGE10_PANELS == {1:(77,114,141,139),3:(76,301,182,432),4:(124,525,218,577),8:(332,378,463,414)}
assert set(rows) == set(range(1,11))
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex3-figures.zip') as z:
    for n in rows:
        q,b = source[n-1],bank[n-1]
        text = [q['question_text'], *(q['options'][letter] for letter in 'ABCD')]
        assert q['page'] == b['sourcePage'] == 10 and q['question_number'] == b['no'] == n
        assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest() == rows[n], n
        assert q['correct_answer'] == r.CLASSIFICATION_III_PAGE10_KEYS[n-1]
        assert b['a'] == 'ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect'] == [b['a']-1]
        assert [b['q'],*b['o']] == text and b['optionImages'] == [[],[],[],[]]
        name = f'Q{n}_fig1.png'
        expected = [name] if n in (1,3,4,7,8,9,10) else None
        assert q['figures'] == expected and not q['option_figures'], n
        path = f'pdf-figures/chemistry-classification-and-nomenclature-ex3-{name}'
        assert b['img'] == ([path] if expected else []), n
        if n in figures:
            raw = z.read(name)
            assert hashlib.sha256(raw).hexdigest() == figures[n], n
            assert (R/'images'/path).read_bytes() == raw
assert source[5]['options']['D'] == r.CLASSIFICATION_III_Q6_D
m = json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices']) == (2642,720,520)
print('PASS Classification III p.10 Q1–10: complete source/key and stem diagrams')
