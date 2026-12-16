#!/usr/bin/env python3
"""Printed Classification Exercise I p.5 Q34–45 and p.6 key, both banks."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_i_page5_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex1.json').read_text())['questions']
keys='BCACCBCDCBCB'
rows={
 34: '38b184e43774bd256e52301fb5a4d3c0450f7bc404402128d1d86badd2358a56',
 35: '99bbbce5d635d0ee1996eb23b6d600cd1419b946ced644a2e28257ce21d59fbc',
 36: 'fd696f1316612ceabe72a48c66d06f0506484cb38ac06bc6513614cd9e55edf6',
 37: '5f9d457b7472514a429a2f5ba6dfbdaf3079e3e92d35c9286ea4da8939208d7d',
 38: 'cac21b51d1af8d6040e880e691d8a3d7dfe65b9bc55f460d37a7dceb83b7fd09',
 39: '73c05b447e9d725d4e91019dc5851154eed487f64ad19ce7e87bf60fdc9d7bdc',
 40: '451f421530240d4282fbb25b73b9ff2ce247addd5e3569ce6ef8615bdb073630',
 41: '84f57a2678f9932b67be7a3d6683fdee099d12cf1cba2804601992de63b26f64',
 42: 'faae34fe7bb9f0096006a6c7ddc89f7a7490e3930ef6577a25e721f35c668efb',
 43: '7e60900a1c3023639f13473886a206057da6cef6a636006881670e4c63126eb4',
 44: '2ea9ba99a7329995c69514ba30d8270eb117c0edd931a32897b9d595ff687304',
 45: '4f9cd4205d4f35f2516ab4e3c6572637a14cac1d37bf74fc911fe6b3208b22dc',
 }
figures={
 'Q34_fig1.png': 'ea0cd36b541dc45b74df6dd5f43b7f1cf847119599ea70b3decf552699516e76',
 'Q35_fig1.png': 'ebad361436791b343701f6121b1b8e381cd865cfd23c1687d9e9d4bd8a7812f5',
 'Q37_fig1.png': '9cc9e0357c4bfbe68d27bf072ce9cc839c413c9b5a1a5eb7f0d0faa9e3fad820',
 'Q38_fig1.png': '10a4e15c70f3fc7abcde1a8f1a6312a2eee8c63127429c937054bcc8921c394d',
 'Q39_fig1.png': '10da785ace58d4254fd8cbc7ce2e82adb8081e36cd385e3ae5545a51be13d651',
 'Q40_fig1.png': 'fa6644fba24d6823394a6b83264b44b3c3c4daaf30bd963294110ef5b15c1fe5',
 'Q41_fig1.png': '2eac292c79cde847b28bbb73d3fcaf44534492e17ab58f99950483efd536b1fd',
 'Q42_fig1.png': '7808ba7ec16eb8ea0e1573258372491d215bdffb81711068838cde17c2b05dd9',
 'Q45_fig1.png': '4335d65836538404b93f71f918434c05d038b6c4666a4983e685bc41a5a6dab0',
 }
assert keys==r.CLASSIFICATION_I_PAGE5_KEYS and len(src)==len(bank)==51
assert set(rows)==set(range(34,46)) and len(figures)==9
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==5 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-34] and b['a']=='ABCD'.index(keys[n-34])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_I_PAGE5_TEXT:
  expected_stem,expected_opts=r.CLASSIFICATION_I_PAGE5_TEXT[n]
  if expected_stem is not None:assert q['question_text']==expected_stem,n
  if expected_opts is not None:assert list(q['options'].values())==expected_opts,n
 expected=['Q%d_fig1.png'%n] if n in (34,35,37,38,39,40,41,42,45) else None
 assert q['figures']==expected,n
 assert (q['option_figures'] or {})==({'C':['Q40_fig1.png']} if n==40 else {}),n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in expected or [] if n!=40],n
 assert b['optionImages']==([[],[],['pdf-figures/chemistry-classification-and-nomenclature-ex1-Q40_fig1.png'],[]] if n==40 else [[],[],[],[]]),n
assert src[37]['options']['D'].endswith('dicyanide')
assert src[42]['options']['D'].endswith('1-Methylpentane')
assert src[34]['figures']==['Q35_fig1.png']  # previously missing ketone skeleton
assert r.CLASSIFICATION_I_PAGE5_PANELS[42]==(393,343.3,457,392)
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex1-figures.zip') as z:
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex1-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,522)
print('PASS Classification I p.5 Q34–45, printed keys and nine complete source figures')
