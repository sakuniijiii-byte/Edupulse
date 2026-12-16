#!/usr/bin/env python3
"""Printed Alcohols I pp.2–3 Q1–20, both banks, diagrams and p.6 keys."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('checked', ROOT/'scripts/pdf_alcohols_i_pages2_3_overrides.py')
checked = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checked)
key = ''.join(checked.ALCOHOLS_I_PRINTED_KEY_ROWS)
assert key == 'CACCCADCDDDCBDCCDDCCBCDBDBABDCDBDBACCAA' and len(key) == 39
src = json.loads((ROOT/'data/chemistry-alcohols-phenols-and-ethers-ex1.json').read_text())
bank = json.loads((ROOT/'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex1.json').read_text())
assert len(src['questions']) == len(bank['questions']) == 39
assert src['document_metadata']['total_figures_cropped'] == 20
hashes = {
 17: ('e6ab148ab5218cb6f732ddf4d47fb17a5c068c3ca5690f17fc94e8a38f63d1b3',
      'c16dbb5ab791fdbd1b2ccaf02bc350729b595ca2736272f3ddb6aefb1570620e',
      'a6c0aaab4df79a77d6a65acc544680f3680163c6da35965e630a7f815ce44619',
      '5eea0c19d23c6f8ab84669dd8fb0e960a63bebcfd3813b501844b193268b5402'),
 20: ('f278d48eb0f08f165add02c6ff02540f5c57da99d243136baecdcb2464ca400b',
      'ef9ddc1ffb63616f9119e765f398029d233f5f3c314e126ba69d175c15f602a9',
      '296049a1e827a924b7efcdf70b76f6ea9e86ed1b0cf2a819f564dcac49efc4e2',
      'a07dd4067a18bf3c3b4dcd9a22c388eacd3465d4317b42fba54760e66f3fe65c'),
}
with zipfile.ZipFile(ROOT/'images'/src['document_metadata']['figure_archive']) as figures:
    for n in range(1, 21):
        q, b = src['questions'][n-1], bank['questions'][n-1]
        assert q['question_number'] == b['no'] == n
        assert q['page'] == b['sourcePage'] == (2 if n <= 9 else 3), n
        assert q['correct_answer'] == key[n-1] and b['a'] == 'ABCD'.index(key[n-1])+1, n
        assert b['acceptedCorrect'] == [b['a']-1], n
        assert b['q'] == q['question_text'] and b['o'] == list(q['options'].values()), n
        assert len(q['options']) == 4 and all(len(o)>=0 for o in q['options'].values()), n
        expected = (checked.ALCOHOLS_I_PAGE2 if n <= 9 else checked.ALCOHOLS_I_PAGE3).get(n)
        if expected:
            assert (q['question_text'], list(q['options'].values())) == expected, n
        refs = q['option_figures'] or {}
        prefix = 'pdf-figures/chemistry-alcohols-phenols-and-ethers-ex1-'
        assert b['optionImages'] == [[prefix + v for v in refs.get(label, [])] for label in 'ABCD'], n
        assert b['img'] == [prefix + v for v in q['figures'] or []
                             if v not in sum(refs.values(), [])], n
        if n in checked.ALCOHOLS_I_TEXT_ONLY:
            assert not q['figures'] and not refs and not b['img'] and not any(b['optionImages']), n
        if n in hashes:
            names = [f'Q{n}_fig{i}.png' for i in range(1,5)]
            assert q['figures'] == names and refs == {label:[name] for label,name in zip('ABCD',names)}
            assert all(q['options'][label] == '' for label in 'ABCD')
            for name,digest in zip(names,hashes[n]):
                assert hashlib.sha256(figures.read(name)).hexdigest() == digest, name
assert 'O Na' not in src['questions'][18]['options']['D']
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,522)
print('PASS Alcohols I PDF pp.2–3 Q1–20, p.6 key cells and eight source image choices')
