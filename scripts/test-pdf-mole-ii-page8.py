#!/usr/bin/env python3
"""Mole Concept II PDF p.8 Q13–22, p.9 printed keys and Q22 columns."""
import hashlib
import importlib.util
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_ii_page8_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_II_PAGE8_PRINTED_KEYS == 'DADCCBDAAA'
assert printed.MOLE_II_Q22_MATCHING_TABLE == (328, 504, 556, 686)
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex2.json').read_text())['questions']
assert len(source) == len(bank) == 24
reviewed_rows = {
 14: '7b719fefded1b8f969edf1a6b2f44c603fc7abe6760c2d8754f04ec1b5d1b1be',
 15: 'b842594bc95cbc6534fed6b956e579cee5ac0dd2c12b5df0919f2cac379a2dba',
 16: '0bc5050c1e39367ad42680e100cf1f1c25490cb988c8f39f772e57dd7f64ea83',
 17: 'ad0d4f699bac2ba1eaaf8de64a136142c1f602ad353bba93b8a5e1fa6a4ec4a6',
 20: '5634ec2dcced536b1f4ada9ca23e54a3f1e1c24c39d4fe13911f53ef60d065f0',
}
assert set(reviewed_rows) | set(printed.MOLE_II_PAGE8_REPAIRS) == set(range(13, 23))
for n in range(13, 23):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 8
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_II_PAGE8_PRINTED_KEYS[n-13], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    if n in printed.MOLE_II_PAGE8_REPAIRS:
        assert (stem, options) == printed.MOLE_II_PAGE8_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
    if n != 22:
        assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
assert r'\mathrm{bar\,L\,K^{-1}\,mol^{-1}}' in source[12]['question_text']
assert r'\mathrm{CaCO_3}_{(s)}+2\mathrm{HCl}_{(aq)}' in source[20]['question_text']
assert r'\n' not in source[20]['question_text']
assert source[21]['question_text'] == 'Match List-I with List-II :'
assert source[21]['figures'] == ['Q22_fig1.png'] and not source[21]['option_figures']
assert bank[21]['img'] == ['pdf-figures/chemistry-mole-concept-ex2-Q22_fig1.png']
assert not any(bank[21]['optionImages'])
assert source[21]['options']['A'] == '(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)'
with zipfile.ZipFile(ROOT / 'images/chemistry-mole-concept-ex2-figures.zip') as archive:
    raw = archive.read('Q22_fig1.png')
    assert raw == (ROOT / 'images/pdf-figures/chemistry-mole-concept-ex2-Q22_fig1.png').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '32ef4e06f535faf59bee251f922d954ff202b674d4729f42b4fd3cb9d0f78ea2'
    assert struct.unpack('>II', raw[16:24]) == (951, 759)
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 715 and manifest['figures_assigned_to_answer_choices'] == 519
print('PASS Mole Concept II p.8 Q13–22, p.9 keys and complete source-cropped Q22 stem table')
