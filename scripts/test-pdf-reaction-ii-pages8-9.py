#!/usr/bin/env python3
"""PDF pp.8–9: Q1–14 compared with print, key and Practice figure positions."""
import hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from pdf_reaction_ii_pages8_9_overrides import REACTION_II_PAGE8_9_KEYS,REACTION_II_PAGE8_9_PANELS
ROWS={1: '87dde2287b64d4707a723ed3077ecf253365a5c48075575249e2b81db060970c', 2: 'f27602a9dc62e6935c0c05a62413a703eac6cb4a2185a42456f2770b319a3a16', 3: 'be01c77a0f4008873e626f365911e494fe3ff00209c8fa0be167324f04e5c79e', 4: '555dd61472a1c2e27c4cf438b825821d4f7d1edcf45ee802d2a64daf78b91cef', 5: '42b62a02fce89828eefc870675f5d97b2b93581ddffaec1023e4254ed8332d9a', 6: 'a06e80a5eacd8967309aebf3a8f81d7357c0a36a81f1f8174b506c0385bc48a3', 7: '4e3baee338367de692c6f4c09ae83a4dd85a6f3258b047b9ca0bb91c71d46716', 8: '55ef339e566d8948dab5caa26584ce184b7f3cb769b28d666e3f7f2f2fdee98a', 9: '4321db77e8f4ceae6c0f78b22629e45acb239beecadf7f049443ab7564615694', 10: 'be0a2697f1e78633f672599e28591737e6fa137956807c57aabf4731e9dae1b5', 11: 'b1ffe40857fcd4dc3bfe745f140ee0b9d7d8f733d6fb4786bd44c7c1d2c8bcc7', 12: '935477106ef05c03cf47437674de257c4d9633089f36e10d3a73445814fc6ce7', 13: 'bfbc789ab3a9b200442ba0d4f5615e700f3d3c88f091dab07fc25705b85f76a1', 14: '98abdf15d3f487fa7aaa54b6bb5dbb30927445f5b2e387fd3f0b6abb0677aabc'}
FIGURES={'chemistry-reaction-mechanism-ex2-Q1_fig1.png': 'd2a99d2a1a52802075ff3508510aefc8bb5b8f553aa75b5087a4b4c742d5e732', 'chemistry-reaction-mechanism-ex2-Q1_fig2.png': '13c65d4d13e01826ba4293b9500af6aa9f0854fefd95c4f73baa545c33574001', 'chemistry-reaction-mechanism-ex2-Q1_fig3.png': '5b756fbc3e722159a29107850fe224b6fe6211dd61f58823ead74fa4345aae93', 'chemistry-reaction-mechanism-ex2-Q1_fig4.png': '740a3dedb75a4ab7711bd1bd86aabe131ee3fb6fa91b24415d61f64fa55cc739', 'chemistry-reaction-mechanism-ex2-Q2_fig1.png': 'c2e905ec3364dd4e99ed98d35740c70b42599e23d9f2b9c98dea49ccbd734f54', 'chemistry-reaction-mechanism-ex2-Q3_fig1.png': '3cc7312dbf18827e7f28e9cd92a230bc20afbda779f73ac94eb609080f051d7c', 'chemistry-reaction-mechanism-ex2-Q4_fig1.png': '02d14782ff7d14988727777950f5d2fbbfd85d32c6f28c8f254d417a58ea6f7d', 'chemistry-reaction-mechanism-ex2-Q6_fig1.png': '74d38163937ee5c38eb2d031c35710e64a2afd1774a8e54ca4e506c0b5b32d67', 'chemistry-reaction-mechanism-ex2-Q9_fig1.png': '4d2655c63175026a99c7ab27043df0b81689c63cc780b5beb41e8fe482402866', 'chemistry-reaction-mechanism-ex2-Q10_fig1.png': '23eb8ef8fef4e635abda927406c8613bfca8ca2b6fa22a211d05abe6c9ad751d', 'chemistry-reaction-mechanism-ex2-Q12_fig1.png': '3fcafc1b1e7836802d0852296ead5bda4b7896d86d977babe523e698f6f1f2f5', 'chemistry-reaction-mechanism-ex2-Q12_fig2.png': '1b955966136fac0798e83ba00bfd4fe097a1aa127ff96365231a42b2239567e0', 'chemistry-reaction-mechanism-ex2-Q12_fig3.png': '7b2d4163edd6dd1ec7fb422b74603a5fc8250ff2d0508f73d7fff5bc155da980', 'chemistry-reaction-mechanism-ex2-Q12_fig4.png': '3e083874eb0e04c0fe82b0ee8150f1c439ffec408aeb80be9dfff93dfc475376', 'chemistry-reaction-mechanism-ex2-Q13_fig1.png': '79cc9d6341fff099be76658502023b16837aa60a052ba8d283e52c9694a52abd'}
q=json.loads((R/'data/chemistry-reaction-mechanism-ex2.json').read_text())['questions']
b=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-reaction-mechanism-ex2.json').read_text())['questions']
assert len(q)==len(b)==30 and len(REACTION_II_PAGE8_9_KEYS)==14
for n,digest in ROWS.items():
 x,y=q[n-1],b[n-1];page=8 if n<=7 else 9
 text=[x['question_text'],*[x['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert (x['question_number'],x['page'],x['correct_answer'])==(n,page,REACTION_II_PAGE8_9_KEYS[n-1])
 assert (y['no'],y['sourcePage'],y['a'],y['acceptedCorrect'])==(n,page,'ABCD'.index(x['correct_answer'])+1,['ABCD'.index(x['correct_answer'])])
 assert [y['q'],*y['o']]==text
 if n in REACTION_II_PAGE8_9_PANELS:assert len(x['figures'])==len(REACTION_II_PAGE8_9_PANELS[n])
 if n in (1,12):assert x['option_figures']=={c:[f'Q{n}_fig{i}.png'] for i,c in enumerate('ABCD',1)}
 if n in (2,3,4,6,9,10,13):assert not x['option_figures'] and len(y['img'])==1
 for i,c in enumerate('ABCD'):
  refs=(x['option_figures'] or {}).get(c,[])
  assert len(y['optionImages'][i])==len(refs)
  assert all(Path(f).name.endswith('-'+ref) for f,ref in zip(y['optionImages'][i],refs))
for filename,digest in FIGURES.items():
 assert hashlib.sha256((R/'images/pdf-figures'/filename).read_bytes()).hexdigest()==digest,filename
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,685,500)
print('PASS Reaction Mechanism II pp.8–9: 14 print-reviewed rows and 19 image placements')
