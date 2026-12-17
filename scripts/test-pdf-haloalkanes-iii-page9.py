#!/usr/bin/env python3
"""Haloalkanes III printed p.9 Q1–9 and corresponding p.12 key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_haloalkanes_iii_page9_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex3.json').read_text())['questions']
key='ABCDCDDCABDDDBDDBABDCCACABBDBBD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.HALOALKANES_III_PAGE9_KEYS==key[:9]
rows={1: 'f4b437ad52830f9d0b3dd6dafffba5998bba1c5dec0d808b01b809f8ece30eb1',
 2: '9e7b5c99f4864c1b06f74740cca4f9478d6e379babdf4e3cfec5da8c9563ff6d',
 3: 'b508a39b78fc7d15593f9930d4e869a2b6d086d6ad587cc21f4bd0590e907834',
 4: '33f8caf765f44af5b3bf060719a79cbc80fc182f9dd699abb13b91cf2c14c330',
 5: '03d84b53c5bd1657726e3a1603e6971eecf2208ff5ad61c72c80451125392ead',
 6: 'b0457c5aac6024df90a011d9f12811355cc8d9fdc5280b3af9670acd348abf71',
 7: 'b2c0767cc702335f6e813d339ecafc2eef4f31cb5793425d998830f4ac0182d0',
 8: '4b3d5b22e0292baa0bfab54b196bf67fa191d95712eae60a2e852e7545c54147',
 9: 'b98b4a1b90193ced956b542feb79461aa30eddfd1dc65ad5666857df3a14f4b0'}
figures={'Q2_fig1.png': '3a2f814fe29adeab00f1d54309eaebd3ed305ac6fff6be4ca71f980c5f997029',
 'Q4_fig1.png': '77939d1df0d4e3a95e47090a1bdca290cff8f1a47c2b9fadb194eb1278094612',
 'Q4_fig2.png': '1c036e07ecb1a03f61d70c41e748cff3010ea9c6d5c0141db2ffc25f03268811',
 'Q4_fig3.png': '9c27f3dce5b25011e14af0b41986640abc456df96f36c621aa3c3cba4a60f8d4',
 'Q4_fig4.png': 'f1d26acbbd4fb1cca87f8e54e646f5ba828fa883a16e60646107143629ce2168',
 'Q5_fig1.png': 'bb96b4f99750f85fdd31096a6d13cdeceae30d0e6f7a57ab791c6fd242a86cd3',
 'Q5_fig2.png': 'f3c93a97a1aeabbe554e02fadbcf902eb22e0ea62b9184fc1df5302f494d0a42',
 'Q9_fig1.png': '544394886e35e6e235dd7a995e38249550465af8c9dd13820f93da41c283f65b'}
counts={2:1,4:4,5:2,9:1}
ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex3-'+f
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==9 and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text
  names=[f'Q{n}_fig{i}.png' for i in range(1,counts.get(n,0)+1)]
  expected={c:[names[i]] for i,c in enumerate('ABCD')} if n==4 else {}
  assert (q['figures'] or [])==names and (q['option_figures'] or {})==expected,n
  assert b['img']==[ref(f) for f in names if f not in sum(expected.values(),[])]
  assert b['optionImages']==[[ref(f) for f in expected.get(c,[])] for c in 'ABCD']
  for name in names:
   raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==figures[name],name
   assert (R/'images'/ref(name)).read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,509)
print('PASS Haloalkanes III p.9: nine printed questions, complete key and source reaction diagrams')
