#!/usr/bin/env python3
"""Redox Reactions I PDF p.3 Q19–36, p.7 keys and source-aligned Q22 lists."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_redox_i_page3_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.REDOX_I_PAGE3_PRINTED_KEYS == 'CCDAAADCDAAADCDDDA'
assert printed.REDOX_I_Q22_MATCHING_LIST == (73, 346.8, 275, 442)
source = json.loads((ROOT / 'data/chemistry-redox-reactions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-electrochemistry-and-redox-reactions-allen-pdf-redox-reactions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 89
reviewed_rows = {
 25: 'e9d475ae8f834f7d8af381098be776174011f81c244c2cde79daab02ebae9404',
 26: '931309d73603d738ead3b5121fb5b287793f7d6e62ee9d1fa25865d2ab036100',
 28: '7a4a480691387781061fbaedbc6c73798abd5f00a6c3d83a3d79ebf752ba5fed',
 31: 'aa413b02843ef3f7c1c60c57e324fab156967a20f04739b2d28763b944637a06',
}
assert set(reviewed_rows) | set(printed.REDOX_I_PAGE3_REPAIRS) == set(range(19, 37))
for n in range(19, 37):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 3
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.REDOX_I_PAGE3_PRINTED_KEYS[n-19], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    if n in printed.REDOX_I_PAGE3_REPAIRS:
        assert (stem, options) == printed.REDOX_I_PAGE3_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
    if n != 22:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert source[23]['question_text'].count(r'\mathrm{BrO_3^-}') == 1
assert source[28]['options']['A'] == r'$-\frac13$'
assert source[28]['options']['D'] == r'$+\frac23$'
assert source[21]['figures'] == ['Q22_fig1.png'] and not source[21]['option_figures']
assert bank[21]['img'] == ['pdf-figures/chemistry-redox-reactions-ex1-Q22_fig1.png']
assert not any(bank[21]['optionImages'])
with zipfile.ZipFile(ROOT / 'images/chemistry-redox-reactions-ex1-figures.zip') as archive:
    raw = archive.read('Q22_fig1.png')
    assert raw == (ROOT / 'images/pdf-figures/chemistry-redox-reactions-ex1-Q22_fig1.png').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '4e90190128075febaad8ad6a4873a20fda64d1d18dd7bb86850e67ed2d3023c7'
    assert struct.unpack('>II', raw[16:24]) == (842, 397)
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 718 and manifest['figures_assigned_to_answer_choices'] == 521
print('PASS Redox I p.3 Q19–36, p.7 keys, Q22 complete matching-list crop')
