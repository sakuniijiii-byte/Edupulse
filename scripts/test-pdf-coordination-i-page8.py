#!/usr/bin/env python3
"""Coordination Compounds Exercise I PDF p.8 Q87–93 and printed p.8 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_i_page8_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex1.json').read_text())['questions']
key='ADDBDCDABBBDBDBCCBAAAACBBBCDBBCACDBAABAABCCADBBBBBABDABBDBBCBCBABCBBDDCCBCCDABDDBBDCBCDDCDDCD'
assert len(src)==len(bank)==len(key)==93 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_I_PAGE8_KEYS==key[86:93]
rows={87: '89c45f6aede7ca4f6b6cab7b0f177c72ef52dc702d6c0d0a877bf654dc04b0c7',
 88: 'a7ebee2f39a755361a903579db876dd83da11f994c6fa052346c46ec410a5ce0',
 89: 'c3f40368215d9203e2ee68ccb5078edf05d1c3537d6e91e45746362a40bb44a9',
 90: '0dede60392c9ae991e8b7a4cfdd0348661994e50d50737d0739bcd777042dba6',
 91: '67ed91036fedfabcbb782cb331c88029e0cfd54d22a171a91256df80f1555108',
 92: '31bf735e50a836f261ac95602355ae6eacc4735f8c824a2de037384c78116455',
 93: '26d5a4f6618262d682f651f926869a6c5a91e6e1e33570899c10f5aff1f27a4c'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==8 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Coordination Compounds I p.8: 7 printed rows and complete key grid')
