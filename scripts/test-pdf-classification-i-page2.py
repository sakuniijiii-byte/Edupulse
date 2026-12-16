#!/usr/bin/env python3
"""Printed Classification Exercise I p.2 Q1–12 and p.6 key, in both banks."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_i_page2_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex1.json').read_text())['questions']
# Each compact UTF-8 row was compared with the printed page, not merely copied
# from the current extraction. Figure digests separately guard source-page crops.
keys='AADCCACBDACC'
rows={
 1: '51ddeb776899208d2c36cc3774936a820f918dc95e363b4006084001a2c8bd32',
 2: '35e10287a37aa69aa65bff759a57971fa15d4dfdebf3e5041ddec66ec29c099e',
 3: '1644862e080e3e481803b1c78480ef8c72a8d710cb2a196a3a8fed9981e03e7b',
 4: '841087d621c8f289abf9fcda6485d1f598bfd2a0bad177eabbed382384dd8015',
 5: 'b687a72ba135d46d27a3d9437756cc5c01e1e5367d8925b82b61f16b1515e13d',
 6: 'b2bdd6ae23e89b792306799c74c85421be8eeec534eea87b0b0e769395cf9d03',
 7: '5c03d28006700eb46d8a9af083fc4fb5638db7c1e1c78475527a47892b6f3cca',
 8: '1ad2695003acb857b9c7ecd1891fa02e931ac8dfa48471ecfccf134ce85ef1bb',
 9: '485825dfdb30410fec60c53b646f4969c0b3afdfebec932b8f87ac9a785ca924',
 10: '5c62787f7ebe342781bc5281c3816c26665116777ce4b365bc0836229a9dafe3',
 11: 'fa77eed8d1a9c658e38dcd1d03c47427d30f1e24854d3cdb40621c3768dadc91',
 12: '4150de957155004ba6f824ce4ca589f6d743d97ab3e0c9c2031ccd846cf616a4',
 }
figures={
 'Q4_fig1.png': 'f00dc3f45242c1ea91b7d4625ea06944dba3041d2a6c9de1fd34e660a232a89d',
 'Q4_fig2.png': 'b3b7058d2970e162295105f2995f95a287064a099a130a2264897062a6e610c3',
 'Q6_fig1.png': '427a52fc4006bdac9ed740221ad7b89c18448649091265db2fe120f0b86a00a8',
 'Q7_fig1.png': '718eb79b9ea1a81b17c216c8f9bd5777136b61fb6c423bf505fe86888cc95df7',
 'Q9_fig1.png': '1a044c6d814f014a9904f924b6cbd59ba3edf32c69ded2f05a6f6c7855b97f19',
 'Q9_fig2.png': '6a6ddca53442f96c98112987da4a0ca32fad36ef89a47cbbe3d4b43321794824',
 'Q10_fig1.png': 'c7ca2ea5702aaa9a78f8574ce33591da5e6c0f3f1a0d758b1a087c56dc1946d2',
 }
assert r.CLASSIFICATION_I_PAGE2_KEYS==keys and len(src)==len(bank)==51
assert set(rows)==set(range(1,13)) and len(figures)==7
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==2 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-1] and b['a']=='ABCD'.index(keys[n-1])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_I_PAGE2_TEXT:
  assert text==[r.CLASSIFICATION_I_PAGE2_TEXT[n][0],*r.CLASSIFICATION_I_PAGE2_TEXT[n][1]],n
 expected={4:{'A':['Q4_fig1.png'],'D':['Q4_fig2.png']},9:{'A':['Q9_fig1.png'],'D':['Q9_fig2.png']}}.get(n,{})
 assert (q['option_figures'] or {})==expected,n
 assert q['figures']==({4:['Q4_fig1.png','Q4_fig2.png'],6:['Q6_fig1.png'],7:['Q7_fig1.png'],9:['Q9_fig1.png','Q9_fig2.png'],10:['Q10_fig1.png']}.get(n)),n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in q['figures'] or [] if f not in sum(expected.values(),[])],n
 assert b['optionImages']==[[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in expected.get(label,[])] for label in 'ABCD'],n
assert src[5]['options']==src[6]['options']==dict(zip('ABCD',['2','3','1','4']))
assert r.CLASSIFICATION_I_PAGE2_PANELS[9]==[(347,309,410,344),(347,374.8,467,411)]
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex1-figures.zip') as z:
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex1-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,520)
print('PASS Classification I p.2 Q1–12, printed key, choices and complete diagram placement')
