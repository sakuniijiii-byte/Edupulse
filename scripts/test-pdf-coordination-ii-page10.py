#!/usr/bin/env python3
"""Coordination Compounds Exercise II PDF p.10 Q13–23 and printed p.12 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_ii_page10_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex2.json').read_text())['questions']
key='DDBCCACDDABDABBBDBCADCBDCCCDBCD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_II_PAGE10_KEYS==key[12:23]
rows={13: '1b69681c2f6cf13871bcee1b74a23d9e3306b683e91d3a2dab89a913db2ff48d',
 14: '154792b75a5c9c10880a031bbef425688a36f4b312a02ed7d3add286ad8ffe4c',
 15: 'cc06d089d11c239efafa775199905c113cba31c6110317b6f99c5c9ee25d55df',
 16: '320260fa8e8e084fd0d762e8eff0dfda4d4a5d688b1a5aaada4e00b73c4db5b4',
 17: 'c741340a2767fd157e0e529acd7323b2744d467e57bfbf418f806e114950301b',
 18: '1b93dbbb5916e19dc30c1ea60b0f1a5eb773f5e1cea6b7634650a15a45e9a23d',
 19: '019f99bf58e797d8e81d95b8caa10226482d3e8fd52cd10b49e6c1baf043d56d',
 20: '21ea18e59f3682ec9691c116d109ac14daa3c0a000eda56f1f3bc2cca60468d7',
 21: 'd8e5f56eb8f6e751774b057ca8e7f5b73fbce6f7dc0b01d9b4a2db2d980212b8',
 22: 'bf27ddd17b35c96606286436da81014e1217191f677b8590d9980caf08a78e39',
 23: '5d98db7cf6e785cceeed7f3d57f562f8a65a6d44e50708961428104b69fa2bf7'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==10 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Coordination Compounds II p.10: 11 printed rows and complete key grid')
