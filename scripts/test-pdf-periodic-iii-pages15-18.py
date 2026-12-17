#!/usr/bin/env python3
"""Periodic Table Exercise III PDF pp.15–18, 38 printed questions and key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
src=json.loads((R/'data/chemistry-periodic-table-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex3.json').read_text())['questions']
key='ABBCCCDCCDBBCADBCBCBDDBDBCBDDACCBADCBC'
assert len(src)==len(bank)==len(key)==38 and ''.join(q['correct_answer'] for q in src)==key
for page,start,end in ((15,1,10),(16,11,23),(17,24,37)):
 spec=importlib.util.spec_from_file_location('review',R/f'scripts/pdf_periodic_iii_page{page}_overrides.py')
 review=importlib.util.module_from_spec(spec);spec.loader.exec_module(review)
 assert getattr(review,f'PERIODIC_III_PAGE{page}_KEYS')==key[start-1:end]
rows={1: 'd69a108b0a43f19c47c5e15460c701b02fc66b63669588ced8a9d6581f76dcf6',
 2: '3d40b72249e339f5a8f7b66a8510c94c4b808ba35d462742fa8527df175736ae',
 3: '58daa776ee5501153c1d95d9f053675bcb62035031a83c064b7ea0b0dc533ddf',
 4: 'c1732c95d7cabc841c1c4404b1dae4c4f9be917cfa95aa9672797dc2395e8f39',
 5: 'a087fea98c1fcae42f840d80e5468273567004fdd059fd9cbfd5192acbaa47da',
 6: '6caef8493ddbf8f6d30c5b4ccac1028d87a85a3e4bb199e7aeaec7acea0070d1',
 7: '9b54877a083486895f9b7e5542e38eba767a76be09f8ab6264418aac62bae8cd',
 8: 'ddb4733c987ae7f5ef7ef6b50dd6d1acf5f1b7b3766684100f6edeae60f62974',
 9: '08eb7ee6556d513d335ae65cc9ab87631719f30cb832875e3230a7eaece20bcb',
 10: 'b8f26442ffadf27a30966743216d90bf591522e7cac8d6287a3649cefbe8df73',
 11: 'c3f5a17044ec1e91f0ef36f84e6bfe1ea78eda5a0fdbcc8bc906d3e971768b0f',
 12: '69151cd6f7f433b3183f40b3f2b9b0accc2e11d39f9a04de02af57dfbea2d819',
 13: '1a43674793ed99ff9d2dc289023cfb3c842804f405941c589696a8e1ecbd39fd',
 14: '43cc8fd0ff8f48663a37c2ec0c980eee90bc3b65167a227c9ed984abd950808a',
 15: '2dfd16b6feef3f2ea069efead3273fec67bc4ccc095d81545cf0a0b453c51c18',
 16: 'f64e09529b7690d5595cb74db9e7218520411fbce8eb631b27013e97011537b9',
 17: '6ebce631d5691a518c089064ef95e2ce09fb04a50563ff72e92713b0b4e95e38',
 18: '57d773e8b11fef684fbd721d12798320aa1559c5f8532c0145173a1243876497',
 19: '550dac6d7369984009d4252408bec3cd71a78c0407a1cc703715bb31a5127e3b',
 20: 'd353d0525ca3a8cd5c3f3a35300498c70476d385dc5732e0db5cc1e3b34603ae',
 21: '10bec11f96c7772f0037626e976e59b1e0d2c71f56949fb248782f6eb3ac422f',
 22: 'ca2e98f2d279a4e95e9a61a95dc2f55250549aa9f08cad2b1e905cd61412dec3',
 23: '76cda4eccbcb566e0b600804b93343027074b3b37d69f99edddf37b9fb90add9',
 24: '2c6d09d96a83ffd65b56d0b6b00a292e42ed5ca805d287ac8212dbb90d669645',
 25: '0e832f7e484eccf1b849a9328627b8802960fb73eb6267b8b68f0114d69f9546',
 26: 'b45744248cc52ce736d759f9985cefc052872177fa307fdee3eed1a69e72e39e',
 27: '95e55d48182ef1bcb875351f93d0b9a39d6913f19394b43f158fd69af99e0a56',
 28: '857810cbdbc23e468373bedee167a391c316e859d286f94dfce794072233acbb',
 29: '96c1bda8364528590c80585ff8d582494ecaa0f0907d8fe2f52779139738eb3e',
 30: '74805209d9d52832a2b03d64afde0590bbf5b427130fe5a1a0e9f31d75586b28',
 31: 'f7d5fd2c7333d1f4658471afaf9541ba930438d4304801fba16c0eb965a190a7',
 32: '013b1f174315c0e19ca5518ab193b4f14f714a288cd76e98e70e44dffa4c5581',
 33: '7f420c8bbc699debbbdc3bfbcfc2da0d7a68663130fb037fcc3ea8f0dc446e44',
 34: 'a0e0d671dfa587f867162c38450856e1febbf44ca967f171f6770688ceccd2ec',
 35: 'dd998a2abf21eaeac6412023e1b111ee807aa6b83233e3c3435b1d50bd76791f',
 36: '674384b626263032b5917d47be4390a9206e4d1ddd926a943fd3c5fb5b7dda37',
 37: '49d97d00d48d1760a30f2770f3a4fdb5ed96708778a926c82bfed26c569bf683',
 38: 'b71a2a60343c6553c22eb687d84d07e67cd477cce1e27859918f6b35f18e427c'}
figures={1: '1cceeaa8000a3ce54239aa80cbdbfa6dc42314180377db625bc1e1e545dd55a8',
 2: 'a3c67b22e089c87fd93f8d64db95f40643a72f24b2a05a975a8a8a25af0d1f27',
 3: 'dbba4b01c51a9dd80dbcc43cf80a65c31ab2cb741a302ac2a3c33e283d86b296',
 4: '625ff65433193b43933314a307cc771ee571c03094077815f45d61a7c56fb1f1'}
with zipfile.ZipFile(R/'images/chemistry-periodic-table-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  page=(15 if n<=10 else 16 if n<=23 else 17 if n<=37 else 18)
  assert q['page']==b['sourcePage']==page and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text and b['img']==[]
  if n==8:
   assert q['figures']==[f'Q8_fig{i}.png' for i in range(1,5)]
   for i in range(1,5):
    name=f'Q8_fig{i}.png';raw=z.read(name)
    assert hashlib.sha256(raw).hexdigest()==figures[i]
    assert (R/f'images/pdf-figures/chemistry-periodic-table-ex3-{name}').read_bytes()==raw
   assert q['option_figures']=={c:[f'Q8_fig{i}.png'] for i,c in enumerate('ABCD',1)}
   assert b['optionImages']==[[f'pdf-figures/chemistry-periodic-table-ex3-Q8_fig{i}.png'] for i in range(1,5)]
  else:assert not q['figures'] and not q['option_figures'] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,711,511)
print('PASS Periodic Table III: 38 printed rows, key and four source diagram choices')
