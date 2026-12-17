#!/usr/bin/env python3
"""Printed Classification Exercise I p.6 Q46–51, entire p.6 answer grid."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_i_page6_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex1.json').read_text())['questions']
# Five full printed rows Q1–51 (earlier pages checked independently).
key_rows=('AADCCACBDACCDCA', 'DCADDCBCCCDBCCB', 'BABBCACCBCDCBCB', 'DCCCCC')
all_keys=''.join(row.replace(' ','') for row in key_rows)
assert len(all_keys)==51 and all_keys==''.join(q['correct_answer'] for q in src)
keys='DCCCCC'
rows={
 46: '39e8488c1600bdf217794fafb7d8faa1baef30e38ee76536bf2ddb0402efa66b',
 47: '5223b669f16e1442ed0a13595ead035b6692154204f9a4302386f2e0ff6e5b4f',
 48: 'eaa1af9d9904dbc6b1a8c639048b1fb0c1e209ad304a49e00f3c187a6ed30de2',
 49: '4ff67a5f95c82cac8fdc2c23a3ba45d71e41e1db3b8674d92424342cd0c67dd0',
 50: '8d2a3c7c5903dd9c2ad555cd3b337acce5b783dc2faed9a656a7fd61f0e12bdd',
 51: '34e060d7b33811792a3454d464c4ccc77e3db0c921b961002359749f596293c0',
 }
figures={
 'Q47_fig1.png': 'd2a9302b7d85be5a02e479374d0ca52153bf641bcbbd30e0752e1b3523a73377',
 'Q49_fig1.png': 'b4430753d9621d68782a4a92486324753eefd579fcfbe4881cf96c83df756bc6',
 'Q50_fig1.png': '9fc6e3df5b4119be65d8f1678d9dd9091a8e9983768245361e80eb3fc60ab3b6',
 'Q50_fig2.png': '01e172bca6cc26c6fd21bfa7e98827e9414c32ac96475f056b641ed909053a1d',
 'Q51_fig1.png': '27f7b99373705e43f13444f032e33f0a569aa644bdacded897a70d1b511bc0b7',
 'Q51_fig2.png': '3d17929c5725684cd075cc877182881358273285dacd9398e7893745617547b0',
 'Q51_fig3.png': 'ba7c8635960751be01c62986bebf44b947337cccb0cee372218e328bd83e8e21',
 'Q51_fig4.png': '00dd740541067d706e87be10350770649ab1cf3289f1185ba52e442f24cd48eb',
 }
assert keys==r.CLASSIFICATION_I_PAGE6_KEYS and len(src)==len(bank)==51
assert set(rows)==set(range(46,52)) and len(figures)==8
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==6 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-46] and b['a']=='ABCD'.index(keys[n-46])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_I_PAGE6_STEMS:assert q['question_text']==r.CLASSIFICATION_I_PAGE6_STEMS[n],n
 if n in r.CLASSIFICATION_I_PAGE6_OPTIONS:assert list(q['options'].values())==r.CLASSIFICATION_I_PAGE6_OPTIONS[n],n
 expected={47:['Q47_fig1.png'],49:['Q49_fig1.png'],50:['Q50_fig1.png','Q50_fig2.png'],51:[f'Q51_fig{i}.png' for i in range(1,5)]}.get(n)
 assert q['figures']==expected,n
 choices={50:{'A':['Q50_fig1.png'],'C':['Q50_fig2.png']},51:{c:[f'Q51_fig{i}.png'] for i,c in enumerate('ABCD',1)}}.get(n,{})
 assert (q['option_figures'] or {})==choices,n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in expected or [] if f not in sum(choices.values(),[])],n
 assert b['optionImages']==[[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in choices.get(label,[])] for label in 'ABCD'],n
assert src[49]['options']['C']=='is benzenoid structure'
assert not (R/'images/pdf-figures/chemistry-classification-and-nomenclature-ex1-Q47_fig2.png').exists()
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex1-figures.zip') as z:
 assert 'Q47_fig2.png' not in z.namelist()
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex1-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS Classification I p.6 Q46–51, complete 51-cell printed grid and eight source panels')
