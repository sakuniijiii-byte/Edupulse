#!/usr/bin/env python3
"""Mole Concept I printed PDF p.5 Q45–59 and p.6 key, both banks."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_i_page5_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_I_PAGE5_PRINTED_KEYS == 'CACDCBBDBBDDBBC'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 65
reviewed_rows = {
 46: '7720b4e287496db07c0cf47a48399a5faac17554bf9b3f503c42bec8eab58870',
 47: 'c91e512f8dd743fce8abb71d23527c69e39054229855b34da2d0fb48175a34df',
 48: 'aa07fd5e5554787069339ecc07ab380350ec524a468c50565ef5e599d46f551b',
 49: 'd4219896d4e4b94afd011863f9f2b8051845826930a0a78049d2d9b1420b7c0e',
 52: '1667c67032f9d83968d264ce4bbaea9635b0c7fe4d083b927b38fb0e7738c8c9',
 53: '79cc5e83ceb2e6b3504163b571f5192a52f31904c792b879a2b0700ec4330b78',
 54: 'b4829f68483ee23746e9f5e9763a486334b90a41eecc8c0cc5fa43fb6a0b3b6e',
 55: 'f32583f929e9407deca5e85beb881ed69389bb3807baead6c4fe2fa2c6ee5d90',
 57: '522281a5e3ca4f0e0453baa7aec4334358405d3678df2b04f73fe8a2fbbcf560',
 58: 'ed58b4f73ee6b124c66681a21bf0e99dc7be53159682997674f432cb48c5ae77',
 59: '6ff11cb3c090e80b9e2f83095bd5ef98713599a42080071a39ad200a407a3e7b',
}
assert set(reviewed_rows) | set(printed.MOLE_I_PAGE5_REPAIRS) == set(range(45, 60))
for n in range(45, 60):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_I_PAGE5_PRINTED_KEYS[n-45], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_I_PAGE5_REPAIRS:
        assert (stem, options) == printed.MOLE_I_PAGE5_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert source[44]['options']['C'] == r'$\mathrm{X_2Y_3}$'
assert source[50]['options']['B'] == r'$\mathrm{CH_3COOH}$'
assert r'\rightarrow2\mathrm{NH_3}' in source[55]['question_text']
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 766
print('PASS Mole Concept I PDF p.5 Q45–59, all printed keys, repaired subscripts and reaction')
