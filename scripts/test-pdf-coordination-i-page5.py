#!/usr/bin/env python3
"""Coordination Compounds Exercise I PDF p.5 Q46–59 and printed p.8 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_i_page5_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex1.json').read_text())['questions']
key='ADDBDCDABBBDBDBCCBAAAACBBBCDBBCACDBAABAABCCADBBBBBABDABBDBBCBCBABCBBDDCCBCCDABDDBBDCBCDDCDDCD'
assert len(src)==len(bank)==len(key)==93 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_I_PAGE5_KEYS==key[45:59]
rows={46: '54640ccb1ac3c16f42e7a3c8b97f28aaf7a987056d565220cf24edfac16f3ea4',
 47: '0301d4ad0e67e97f0427bb75c074a6c56525c8acee1cefc215cce742c0680e4a',
 48: 'cd778fef2a32425806e526ce0eac9b4a16be8a3e2cb21816936a90d94ede13f7',
 49: '5536babc722cc0b12146199bb9d56fe01ea1c8ab4cd0bbcb09040b509f10f66f',
 50: 'a8f499c0822486ceb2e6ee56d39dddb26c386ace11c1d1d9b4328f2b60f582fe',
 51: '199c17165077b800ff7aee69a63bc7d899e06e490bc5a517e1a5fc4d339dc5c2',
 52: '9490b7590c0f371fa63254a4d7e6cd8fec49c274552d15e6f0362c8ded073367',
 53: '33358e22afc5852c39bfdef23c5da6feb0dab41de7184163b3ae4317d1786deb',
 54: '22a2e624818ed002a7a893ea1efceb1edc796324c5a3468c38197926b8ec684f',
 55: 'f69126f7d674fd8fd19250861977153fb633770926e45c8661928f761e659531',
 56: 'd27f83a4bb26e2ea04f7ca26c7482ccb261d327f42482b0ec80d551bc7af0867',
 57: '4ae0f86f16aec3449743f0cb37512d412d9d77ecde4bcc3dfd082191721b394f',
 58: 'bdd2df5eb60c513b279ada1f8222210ae8d3476555bc107207d5ce877cff9c38',
 59: 'ff9bc3eb3e5cfee36712ff242bdf6fdba3ba9324b4464773fc48c10bf69d223a'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==5 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,706,503)
print('PASS Coordination Compounds I p.5: fourteen printed rows and complete key grid')
