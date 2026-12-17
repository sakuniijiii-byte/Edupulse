#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.5 Q41–54 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page5_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE5_KEYS==key[40:54]
rows={41: 'fb097dcc6982ef6743b86c961283fa31c63da53ddbe9564ade6d364bd271e54b',
 42: '45cae4fea503669a87b92a7d09ff8e0351d422bbf16c20316a6d896a8dae0446',
 43: '4005e6a73717429b414683b62b80a4e4f7aa41ba05a66dd8c29f6f651a173381',
 44: 'a3f47e53c6db5d4181d0e0c307bf10edf31efa70abd0e5bbb1873eb4ef07db74',
 45: 'a13f44096be40490ad23a5fc3af9a2e7fc94e91962bb578e018a0ab5fcc196f4',
 46: '86bd4001402f5b9ed6d9ff4fc6392300fdc7a2159424e017f48b107e814a0fb0',
 47: '59942c4378129bf368eab3fbc1e9f13a99c91f05cf34eb0fc662b052dde18125',
 48: '29c2aab2522393e6dac44aea4c66aae30f37fb2ae605e138b7a8b7d078793848',
 49: '15beeb9a8c9c0d7258a0b9b5f589c7897eb298df66c3757cdac1fb6396912408',
 50: '38760a46e54158eff5c0f489b4ac3d4b3730409ea8976d5e0564a051a9a1110f',
 51: 'f972200864e3af7ffd3a2c76de3168a906de461e153408cfb0d813124e83af59',
 52: '1093d43e1ba4c04074c17d9130ffa01500f505a10fc784681817037fa4f4c17d',
 53: '3fe9466c859f467724554cb9abe02d6c7b9fd33663f086422527db977b30390f',
 54: '990f7901e1a3ade06b0e17bb712eb01865bcb0e4d5270c227994348698126ccc'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==5 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Periodic Table I p.5: fourteen printed rows and complete key grid')
