#!/usr/bin/env python3
"""Printed Classification Exercise II p.8 Q8–15 and p.9 key, both banks."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_ii_page8_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex2.json').read_text())['questions']
keys='ACAADDAA'
rows={
 8: '9671067edeb717584613fc32e285f08dafe2f6fe894f0dd9a37546c7da0cc2c9',
 9: '4bcaad95bde164223ad99647a4b34553999e4bf3a2014abde0db9b1e6d170344',
 10: 'ee8ebecf30984638e4706d7aaf6709c14e043537875aaa4849a84c269eca24eb',
 11: '53413d5cc665b7b559dfc2e0ec51b8f480ab2f89415da1f400f712e78ac69d4e',
 12: '52b5ef468d08ddde1a644a40119d4b866b8badf2dac9305550b3aced9437c838',
 13: 'f5099fe9f24a518154de036a8ace0adccefad9977c4905b8b8673b52f879c0f8',
 14: 'd97ea9b6e460157bfcb4bd12f22d05f443406c75d8630a01d781dc5dfa197586',
 15: '7c880fdb59bee3b46d9d6dac2d262b172cecb4e06f5b9e913e3e91e1eef375d5',
 }
figures={
 'Q9_fig1.png': 'e241f6745779b288c647ee5fe4687452b82065a83c6e53c424a31ac1ead30393',
 'Q10_fig1.png': '419383641dac6db4611204ab5c3fe330b888145cb0e5ba469ae9e4d91c7702ba',
 'Q10_fig2.png': 'b7fbbdbbff71de162842dedd9b7f7c0ae297247fdd08dc19e823521dbab2f6b9',
 'Q10_fig3.png': '12d3b8efbf49eda67b9cc9adb9d4f267f47b573b1450888b7e354bfaa40b98e8',
 'Q10_fig4.png': 'cb1e64e2855d59ab1203ac33941ddae74dc3f1bc876f97d1dae794f80accfc68',
 'Q12_fig1.png': 'af4adb36e5fe83d864ad66e2c05893186a6adbe7cef93d030ea0c27e0bc0c840',
 'Q13_fig1.png': 'ab7072645b7bd30a7d50e43c36c50636b9afc7f65dd2f7820346c4fe8834713b',
 'Q14_fig1.png': '668ab6b3b9f06206d4e1a3a655f7a12bde66cffdffef98d4908972ba545610ab',
 }
assert keys==r.CLASSIFICATION_II_PAGE8_KEYS and len(src)==len(bank)==17
assert set(rows)==set(range(8,16)) and len(figures)==8
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==8 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-8] and b['a']=='ABCD'.index(keys[n-8])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_II_PAGE8_TEXT:assert text==[r.CLASSIFICATION_II_PAGE8_TEXT[n][0],*r.CLASSIFICATION_II_PAGE8_TEXT[n][1]],n
 expected={9:['Q9_fig1.png'],10:[f'Q10_fig{i}.png' for i in range(1,5)],12:['Q12_fig1.png'],13:['Q13_fig1.png'],14:['Q14_fig1.png']}.get(n)
 assert q['figures']==expected,n
 choices={c:[f'Q10_fig{i}.png'] for i,c in enumerate('ABCD',1)} if n==10 else {}
 assert (q['option_figures'] or {})==choices,n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex2-{f}' for f in expected or [] if f not in sum(choices.values(),[])],n
 assert b['optionImages']==[[f'pdf-figures/chemistry-classification-and-nomenclature-ex2-{f}' for f in choices.get(label,[])] for label in 'ABCD'],n
assert src[9]['options']==dict.fromkeys('ABCD','')
assert r.CLASSIFICATION_II_PAGE8_PANELS[12]==[(378,87,473,144)]
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex2-figures.zip') as z:
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex2-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS Classification II p.8 Q8–15, printed keys and eight full source panels')
