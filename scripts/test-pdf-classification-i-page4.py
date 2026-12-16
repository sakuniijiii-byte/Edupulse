#!/usr/bin/env python3
"""Printed Classification Exercise I p.4 Q24–33 and p.6 key, in both banks."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_i_page4_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex1.json').read_text())['questions']
keys='CCDBCCBBAB'
rows={
 24: '5365d6291946c172539d30c758aa7e82f9890b4a5b3999b2252d2ac45249c8af',
 25: '48ca0a68d76fc7a2f604aab0f4478f89fae6496a155f981c6542280774cfd7b8',
 26: 'd3053b375fd04f08e921945570904785d245533f1980502edb9fba7fc0da3f12',
 27: 'aac54110296833f1a11ed209bca2cfe9ec77863314922f153a0b2b5fdc9e64f7',
 28: '05aa6e982d592a5450db6a90f76efa4356bedfb71ba4716cd30ad1890fa6dbdc',
 29: '18061f6548a18c4697ddd3147109c2db408bd34ae6a7ffd840d5789be6bd021a',
 30: '25a257d71b06e979a63c194933618f2e25f17687b65f6fba0e3a831d0e6ba5f2',
 31: 'd9221d26fbdb087b819c1906ebf256460c7d169bc35e1cca3ca8fcc4b1a2df34',
 32: 'af2599d4c2039e12ed2512580e6e8b6bd1530b1234096f933e78c98a59dec967',
 33: 'd9056da305a72e74f4a7d5b2020aa6a1095d403db6a6535f4cb379ab95a0ba85',
 }
figures={
 'Q24_fig1.png': 'c2516af31d9805675002dadc70fca35cb6efe324e074517cc7ba9525b9d4b7ac',
 'Q25_fig1.png': 'aab81fb274afc984dd5dfdc772ac38eb3554a9dd04e45d710b609fbe5d55c491',
 'Q26_fig1.png': '70e8a64b360a6675ebcef95999b60de6f391dd1ab85e92b7681312eabeea99c7',
 'Q27_fig1.png': 'f6de6b135fc81e0edcf82d1bb7a2ab87cec60189492e0efe974049242f2b0682',
 'Q28_fig1.png': '2fb843bf6ff3b718b588edf59e5d2e0bf15b29b8e07aea116fa856ddcb69a6a7',
 'Q30_fig1.png': '5f1f67fc38574cff27cd197472cb7b08b6b115f977a2401d1223bbe77958be6d',
 'Q31_fig1.png': '3de21b6dea9252b8557d99074098185ac97859d123fdfa46504e2ce5366dd8c4',
 'Q32_fig1.png': '4fac4ac536bebc76508e3ca9f29e1549cd14835c13ee56cac347cc48a94fe272',
 'Q33_fig1.png': 'b6a1835418929c5d92d7e829d00a2019c1f6545b5dc7a6924c3306cd1d314817',
 }
assert keys==r.CLASSIFICATION_I_PAGE4_KEYS and len(src)==len(bank)==51
assert set(rows)==set(range(24,34)) and len(figures)==9
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==4 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-24] and b['a']=='ABCD'.index(keys[n-24])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_I_PAGE4_STEMS:assert q['question_text']==r.CLASSIFICATION_I_PAGE4_STEMS[n],n
 expected=['Q%d_fig1.png'%n] if n!=29 else None
 assert q['figures']==expected and not q['option_figures'],n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in expected or []],n
 assert b['optionImages']==[[],[],[],[]],n
 assert not any(f'Q{n}_fig2.png' in name for name in figures),n
assert r.CLASSIFICATION_I_PAGE4_PANELS[25]==(78,224,235,280)
assert r.CLASSIFICATION_I_PAGE4_PANELS[27]==(76,541,203,581)
assert src[26]['options']==dict(zip('ABCD',['7','5','4','6']))
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex1-figures.zip') as z:
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex1-'+name)).read_bytes()==raw,name
 assert 'Q25_fig2.png' not in z.namelist() and 'Q27_fig2.png' not in z.namelist()
assert not (R/'images/pdf-figures/chemistry-classification-and-nomenclature-ex1-Q25_fig2.png').exists()
assert not (R/'images/pdf-figures/chemistry-classification-and-nomenclature-ex1-Q27_fig2.png').exists()
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,521)
print('PASS Classification I p.4 Q24–33, printed key and nine complete stem compounds')
