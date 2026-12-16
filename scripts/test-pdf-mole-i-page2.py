#!/usr/bin/env python3
"""Printed Mole Concept Exercise I PDF p.2 Q1–16 and p.6 answer grid."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_i_page2_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_I_PAGE2_PRINTED_KEYS == 'CDDABBCCADAABBCA'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 65
# The remaining twelve p.2 transcriptions were visually compared with print.
# Pin each complete stem and ordered four-choice row, not only their keys.
reviewed_rows = {
 1: 'b1cc4b63c8ad5036bf2ec93bfaa7baf9d9b3a9fa3568cff90502bf87ddc37c20',
 2: '129ca77730a1fd34b1dfb88df3cf6fb7ceabc453bfef28c5167275e0198c4712',
 3: '9faf4271b6b2f411821ac872c366bf55d7916a5e8dd43bf01ca380e60c356455',
 4: '668219037e400d7fb66f6755f37a26f17de4ddbd9de5a14492c667f856e49bdd',
 5: '062cc633d8d9cf8c23fcf6037e8ca292320fe6a1a4137070e639a3ae5fa35c9f',
 6: 'b82093a469178abd584e6da6454f1609ce9fc2a8c0f8d035813ce21e30a6c973',
 7: 'c02edc768d543330701dea6eaaf188bb8efe8f038cbf6595d9509b357161ffd3',
 9: 'e32109ace40f1ab206eca86b3766800f9bef7d53b65748ad49c7cf5df4942e62',
 10: '4c5bb10654116e7d8bc4a161d02296fc16e402160c6075b37664518f76b24249',
 11: 'df6ded5bd9cea479cc049f9e0117220c7f0d26166caf3eb62394eaf595603885',
 14: '95f3245705a9e10118d13a489db89ef5f52159cbdeecf5c796972dcac1e97795',
 16: '4604c09abe495e38ba8e8d0b91d3ffe2670d1ec45082b90d0fcc87c0fb15bc48',
}
assert set(reviewed_rows) | set(printed.MOLE_I_PAGE2_REPAIRS) == set(range(1, 17))
for n in range(1, 17):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 2
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_I_PAGE2_PRINTED_KEYS[n-1]
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_I_PAGE2_REPAIRS:
        assert (stem, options) == printed.MOLE_I_PAGE2_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert r'$\frac{V}{W}\times 22.4$' == source[11]['options']['B']
assert r'$\frac{W\times 1}{V\times 22400}$' == source[11]['options']['D']
assert '23 23' not in source[12]['question_text']
assert source[7]['question_text'].startswith(r'A gas is found to have the formula $(\mathrm{CO})_x$')
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 718
print('PASS Mole Concept I PDF p.2 Q1–16, all printed keys, four restored math rows')
