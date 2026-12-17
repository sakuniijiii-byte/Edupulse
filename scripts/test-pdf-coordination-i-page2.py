#!/usr/bin/env python3
"""Coordination Compounds Exercise I PDF p.2 Q1–13 and printed p.8 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_i_page2_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex1.json').read_text())['questions']
key='ADDBDCDABBBDBDBCCBAAAACBBBCDBBCACDBAABAABCCADBBBBBABDABBDBBCBCBABCBBDDCCBCCDABDDBBDCBCDDCDDCD'
assert len(src)==len(bank)==len(key)==93 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_I_PAGE2_KEYS==key[:13]
rows={1: '8aeab8b6eb43fd37907e30e2761ac2f796630c9221d58a47627aae9e714a43ac',
 2: '3fdffd8b815f27242128fbe52004fe10e58a22862b545984b10b601936424642',
 3: 'a438ec75bf158d26edff98f12f49a7d5520ab9a977f4e3b596df4b6f8d83e3f9',
 4: 'aee53f39048aa221f4d403542de43268b230eb120ba9253ba46a3f79656f8a9b',
 5: '96a1c9c69856a556a88d89a364fb92ec60cad28a67d7f7badbd87ce95c7f4d98',
 6: '4034b1d573d9fed4f88cc2c4ff81c1da94856ee74f7a90df0894d2dbd1096d92',
 7: '7a4cf36137e469129797b5003e3de4bc741aef1f7ffb8a2509e3884455ffec07',
 8: '8729153b8978ddf92199a270c391c9f452675d6ec564f8f2c94f71ec3992899f',
 9: 'cbd06b375c5a3b04cfcb34bbcf5af46136cde34c3416af85de082c25ebfa3c84',
 10: '1e5aa20045c0693f8e9fa7ef515ac6fe1d37c30bee4250bab9f0f3c4ad80b486',
 11: '3e0a050a5c734663be30150eb328fc7e5449fd5ad6b08797288ff34eaef48b43',
 12: '0c97455d768ee40a11db2b2e3716db93af277bed6a57d97329b369c0fd600e89',
 13: 'e74771da11e356196ba97da9aa3b22bee34750f093d0877ead7d343e69cba98e'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==2 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,706,503)
print('PASS Coordination Compounds I p.2: thirteen printed rows and complete key grid')
