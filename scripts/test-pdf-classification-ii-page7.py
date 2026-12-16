#!/usr/bin/env python3
"""Printed Classification Exercise II p.7 Q1–7 and p.9 key, both banks."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_ii_page7_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex2.json').read_text())['questions']
keys='BADDCDB'
rows={
 1: '7e5fc31d0f4edd67e312ec40fbe5a109bf25d9e494edd19afee99800fc42b4a0',
 2: '16082d6a9cfce01b4cf5eba87ca3186f15ac334a3b33df67cbe825e0921772fa',
 3: '2fb562a2701501c214532837f0cc4ab332f4d48ca725708646fff06477706200',
 4: '708e18d3881de0525678102f46dc1cf002c263a4ee5bbe5f6ecef2afe6d7eb95',
 5: '6f4918d97610dcceb00884e19e01dc6cee74db71a4da06cd73696a8cfb97aaad',
 6: 'accc745175b2a764991bf579caa89a77dfbf20d94dd5f1deac093b310608d4cc',
 7: '21313116dcf7fa99a274dd774c880c60e257a5d536f7083b5fbe98d831949406',
 }
figures={
 'Q2_fig1.png': '4a39338749678d518a1562b08395652686c6dcba3111b09384a2146b55f8bab6',
 'Q3_fig1.png': 'c7979512cc4dc8d411894bccd2dd6b47d98b8371f70a58409a33e78dcd6989d9',
 'Q5_fig1.png': '00f3e42478cd6ddcd9e977533ffbcffff58ac043e88b59d5e69cfc64dd7fa802',
 'Q5_fig2.png': '62f206f1f7490917a50b3055c9acadfc46699ac8aa03c202a97bbd39e0d7e3cd',
 'Q5_fig3.png': '5b26a80e0a25ef67dea6bc28c971dcb89153157799d66d720bd6b207f3e476a1',
 'Q5_fig4.png': '2ca0aabd3d7ff6fd1cd1ddf263e58572acc64e5a325af84c7fe85f4246aa20d0',
 'Q6_fig1.png': '23c71e4fc5c0622dd0b7d760c981abe8953431929a53e0ebd64a2a7461449c50',
 }
assert keys==r.CLASSIFICATION_II_PAGE7_KEYS and len(src)==len(bank)==17
assert set(rows)==set(range(1,8)) and len(figures)==7
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==7 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-1] and b['a']=='ABCD'.index(keys[n-1])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_II_PAGE7_TEXT:
  assert text==[r.CLASSIFICATION_II_PAGE7_TEXT[n][0],*r.CLASSIFICATION_II_PAGE7_TEXT[n][1]],n
 expected={2:['Q2_fig1.png'],3:['Q3_fig1.png'],5:[f'Q5_fig{i}.png' for i in range(1,5)],6:['Q6_fig1.png']}.get(n)
 assert q['figures']==expected,n
 choices={c:[f'Q5_fig{i}.png'] for i,c in enumerate('ABCD',1)} if n==5 else {}
 assert (q['option_figures'] or {})==choices,n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex2-{f}' for f in expected or [] if f not in sum(choices.values(),[])],n
 assert b['optionImages']==[[f'pdf-figures/chemistry-classification-and-nomenclature-ex2-{f}' for f in choices.get(label,[])] for label in 'ABCD'],n
assert r.CLASSIFICATION_II_Q2_POLYENE==(103,318,235,379)
assert src[4]['options']==dict.fromkeys('ABCD','')
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex2-figures.zip') as z:
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex2-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,715,520)
print('PASS Classification II p.7 Q1–7, printed keys, 28 choices and seven source diagrams')
