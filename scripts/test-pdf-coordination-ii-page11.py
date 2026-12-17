#!/usr/bin/env python3
"""Coordination Compounds Exercise II PDF p.11 Q24–30 and printed p.12 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_ii_page11_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex2.json').read_text())['questions']
key='DDBCCACDDABDABBBDBCADCBDCCCDBCD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_II_PAGE11_KEYS==key[23:30]
rows={24: 'ac24797f700e35c20f78b075820463c82cb07dbc2012d7e07df0ae76a604b7d0',
 25: 'ffe7450c8ee8ffbe0d2682d95af220b5cced890ca71d56b086e4fbb00b829a22',
 26: '5f4854f8ce717448e88259d531ebeb9f36a73e78c91a129527b0ef66eb6c80d9',
 27: '523e9912a4cac09390d4c66bca8bf6113066b01ec7baa4a854a91f48fa7fa005',
 28: '5a1c8f1ce5aaadd408b8129bbb0e8e61600a3e8fadc17b8f95347c3920d1b204',
 29: '210b8609dbf7cf4cf71cae9f7073efd56eee71595ae102f9d77f3618eac3e711',
 30: 'e7683dc3f751dc1dc586a4d1e684bb1cc5a45ad8a967efebe7d8a68a0c60bd4c'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==11 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,706,503)
print('PASS Coordination Compounds II p.11: 7 printed rows and complete key grid')
