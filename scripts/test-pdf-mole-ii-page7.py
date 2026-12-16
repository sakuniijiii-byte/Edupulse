#!/usr/bin/env python3
"""Mole Concept II printed PDF p.7 Q1–12, p.9 keys and both banks."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_mole_ii_page7_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.MOLE_II_PAGE7_PRINTED_KEYS == 'CAAABDBBCCAC'
source = json.loads((ROOT / 'data/chemistry-mole-concept-ex2.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-some-basic-concepts-of-chemistry-allen-pdf-mole-concept-ex2.json').read_text())['questions']
assert len(source) == len(bank) == 24
reviewed_rows = {
 2: 'f4b15a9dccc16ec19ff22bfcb6db7785ac9fe98e81ae0cab9a3217957eccb61e',
 3: '54b7025b063ff739ae2f9d4565fcd2d2cd0af6ccabc9adb3e961d5fe9d796b47',
 4: '2164f06fef01bdc49695f41a819a22ba511dfcc0361641b973992e1149dcaf09',
 5: 'c23295cc1547414add34946b28482e1705f791bf78befdb8ebbed1dd4015b69c',
 7: '78f9c2ad80a34350e8a4eaf0a41f727aab61487c766bfad8e1f9ff7cf47ef797',
 8: '977072ae42778471507fa7d4b0e65d2c90261f2b7312bda8c36e0e33ee4bd769',
}
assert set(reviewed_rows) | set(printed.MOLE_II_PAGE7_REPAIRS) == set(range(1, 13))
for n in range(1, 13):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 7
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    assert q['correct_answer'] == printed.MOLE_II_PAGE7_PRINTED_KEYS[n-1], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    if n in printed.MOLE_II_PAGE7_REPAIRS:
        assert (stem, options) == printed.MOLE_II_PAGE7_REPAIRS[n], n
    else:
        row = json.dumps([stem, options], ensure_ascii=False, separators=(',', ':')).encode()
        assert hashlib.sha256(row).hexdigest() == reviewed_rows[n], n
assert source[5]['question_text'].count(r'\mathrm{mol^{-1}}') == 2
assert source[9]['question_text'].count(r'\xrightarrow{\mathrm{H_2SO_4}}') == 2
assert source[9]['question_text'].count('\n') == 5
assert r'\n' not in source[9]['question_text'], 'no literal escaped newline in Practice'
assert source[10]['options']['D'] == r'$10^{-3}$ mol of water'
assert not source[11]['question_text'].startswith('( )')
assert json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())['figures'] == 716
print('PASS Mole Concept II p.7 Q1–12, p.9 printed keys and complete two-step reaction')
