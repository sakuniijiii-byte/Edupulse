#!/usr/bin/env python3
"""Printed Classification Exercise I p.3 Q13–23 and p.6 key, in both banks."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_i_page3_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex1.json').read_text())['questions']
keys='DCADCADDCBC'
rows={
 13: '54a200e74db38d339df752cf1e71f4afe5834bd401e81bf7d92ec69bec5ca952',
 14: '06530ad68de6f1ec39fc8985df9eb998d06bee00f8e52da445e01768ea06c04e',
 15: 'f6ddbcf2d91b06e9952a2bdf1d748109c331f9284f3f5caa69e97a7876997d19',
 16: '37cf3ba6cf8043f51cb5afe0727c8e5a062fb48fcc62ab05737a8a5e0271624c',
 17: '1429f8cf13c07e5e7cf1e74bafee1464ecfd713b85663b753ab5ec1a7774dd3c',
 18: '18cfedd3251a11fc933ca943278d4115f950c0cf92d32587f5973fc6425a27d6',
 19: 'cfe7d533a62b505b7ccccf4924f12a75ae588debe2710fa44600ea373955082b',
 20: '26735ebb67d6b5fb68f4b1b88fcd7f8309d0771627b765ea6ccb8d79ad5dc585',
 21: '97d85cba3ff07d639877271d86f09e0f789ec4a5170bdfa11c708a2dc4f51a8b',
 22: '1c7a8e5aaeb23f34c889f03e6d0f703b970d80f7396d61642a2478dc9cebc4f4',
 23: 'da000a2b781c311a5fe3ad477e44d32da39cafc7e40d2ee67c2d1b6f49292eb1',
 }
figures={
 'Q17_fig1.png': 'eb2af6b2594eecae2d2df95b40a06349ed8e401660559732a2b696f27e5ed3f9',
 'Q18_fig1.png': '807154095510df5afdec016cb03be63cdb38175f2fe18d285e170352b4f99883',
 'Q20_fig1.png': '5b7047414843367859ebbc20bd106b698a5e43a4a1151818fbb922d9b501ca16',
 'Q21_fig1.png': '878442afd1772424f1e77df26404b463d7d0b13c59a3adfb5631e88d2999370f',
 'Q21_fig2.png': '6fa74d44495de5b3c4b54b962cc18a442d39fb3354daf09517da4cbc20d6f835',
 'Q22_fig1.png': 'e3a3469a12d3af6e4f6766d4e52a0a4326550a194efa0bcf24972d5f1244f027',
 'Q22_fig2.png': '85fb644b490ae7879d0fbb2be7562fe289a5e5c8611bd5c1fd66c5ea241b7035',
 }
assert keys==r.CLASSIFICATION_I_PAGE3_KEYS and len(src)==len(bank)==51
assert set(rows)==set(range(13,24)) and len(figures)==7
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==3 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-13] and b['a']=='ABCD'.index(keys[n-13])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 if n in r.CLASSIFICATION_I_PAGE3_TEXT:
  assert text==[r.CLASSIFICATION_I_PAGE3_TEXT[n][0],*r.CLASSIFICATION_I_PAGE3_TEXT[n][1]],n
 expected={22:{'A':['Q22_fig1.png'],'B':['Q22_fig2.png']}}.get(n,{})
 assert (q['option_figures'] or {})==expected,n
 assert q['figures']==({17:['Q17_fig1.png'],18:['Q18_fig1.png'],20:['Q20_fig1.png'],21:['Q21_fig1.png','Q21_fig2.png'],22:['Q22_fig1.png','Q22_fig2.png']}.get(n)),n
 assert b['img']==[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in q['figures'] or [] if f not in sum(expected.values(),[])],n
 assert b['optionImages']==[[f'pdf-figures/chemistry-classification-and-nomenclature-ex1-{f}' for f in expected.get(label,[])] for label in 'ABCD'],n
assert r.CLASSIFICATION_I_PAGE3_PANELS[22][1]==(347,549,400,604)
assert src[21]['options']['B']=='⇒ Neobutyl'  # printed wrong match, not the neopentyl choice
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex1-figures.zip') as z:
 for name,digest in figures.items():
  raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()==digest,name
  assert (R/'images/pdf-figures'/('chemistry-classification-and-nomenclature-ex1-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,707,511)
print('PASS Classification I p.3 Q13–23, printed keys and seven source figure panels')
