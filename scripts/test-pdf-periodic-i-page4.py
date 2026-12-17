#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.4 Q26–40 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page4_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE4_KEYS==key[25:40]
rows={26: '2049271c4940131fc9ca94df6027cc6422b1fda53b8bbb954f389c7f60b0c6e8',
 27: 'f79d042772414438858e53c3e35c494a461648c740a2c1bb0b94717c4e1e612f',
 28: '42124bc502514b030e61f1ea68cbd40425f5eab349b1bdaf7a6187c6e110bc9c',
 29: 'b7e7a880fcaa2e03dcb1833563117ce914f9f87ea1f1051044a4f001a6286e15',
 30: 'ede9133889860b9d677dc27a8cb9936af602bf4c3c41560879fa800f03eeef3a',
 31: 'b44d6b0f525566e925d3ce3c912c6a752cd6b1bc3e2ee96599416eb5a6a0c1d4',
 32: '8e985dbc017cd115b2efca5b2df7793a0357a59015e1c8843be9e5543633f7a5',
 33: 'd2ade27364d56d0d3798b36ebbaac4560025ba55db3bf49b52ef03d4cc6ccf14',
 34: '619d9b9feabc57bc53a775b6507bda83c8ba8a89e501849cdd737f9b8f9f451e',
 35: '092eb91ee1847707c4d491beb61f9bb9954dfc9278a8b7699a226b0e780f9d49',
 36: '55f0e7bb3a47434c7d200878bffe8c5e2bdfd61decd903e33b5c984e8b7973ca',
 37: '855d8636267a2b78b3fc34b6ccc9d1304e2c031e9234e09afb52a8edc446fdd7',
 38: '47874f19e7e25f6466b0cabf5b0993d8bf5653713b3f081aa2c1afeaf5aa1cbe',
 39: '3e8f6ce7b33bf8ddcc91f81c50536a29faa0efef5807b3531542f9009964ed76',
 40: 'e458d19600f0835b4b343d4cf776ec9b1f7b55dfd84d20a79dc35ad0eec05db8'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==4 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,685,500)
print('PASS Periodic Table I p.4: fifteen printed rows and complete key grid')
