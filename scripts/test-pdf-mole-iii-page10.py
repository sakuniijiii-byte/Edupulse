#!/usr/bin/env python3
"""Mole Concept III PDF p.10 Q1–12 and p.12 printed answer grid."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_iii_page10_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_III_PAGE10_PRINTED_KEYS == 'DCBACADDABAC'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex3.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex3.json').read_text())['questions']
assert len(source) == len(bank) == 27
reviewed_rows = {
 1: 'f23413353506056fbeb1eb136568f909e5570d1ad376be9dd0db94141995c0b0',
 3: '8ea08c413380c179fa1a9a064b9791b137629a7bb43177b8729c01771fe6248b',
 4: '2ff074684f4631455eaa115e460f99c86cc2f5c757b64f4431d99f2e3b43e33b',
 7: 'f95f01a44462127bc372ecb619115e5d88c2192788cba952a45353f55787586d',
 8: '8b4829036b08e02d67ffe7458aebdfa71a259f2aab9763c097f7e316c88ccae7',
 9: 'bf4e9a93f57da483558716981d175bda6beab05a5a5b322e859650c7bab54521',
 11: 'ddbe36379a1b165670429a747ac0777289037ee43afc01d23c39a7aaff6a9ad6',
}
assert set(reviewed_rows) | set(printed.MOLE_III_PAGE10_REPAIRS) == set(range(1, 13))
for n in range(1, 13):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 10
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_III_PAGE10_PRINTED_KEYS[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_III_PAGE10_REPAIRS:
        assert (stem, options) == printed.MOLE_III_PAGE10_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert source[1]['question_text'].count(r'\mathrm{B_2A_3}') == 2
assert source[5]['options']['D'] == r'$\mathrm{CH_2(NH)_2}$'
assert r'2\mathrm{CHI_3}+6\mathrm{Ag}\rightarrow' in source[9]['question_text']
assert source[11]['question_text'].count(r'\mathrm{Mg_3(PO_4)_2}') == 1
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 716
print('PASS Mole Concept III PDF p.10 Q1–12, p.12 keys and restored reactions/formulae')
