#!/usr/bin/env python3
"""Coordination Compounds Exercise II PDF p.12 Q31–31 and printed p.12 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_ii_page12_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex2.json').read_text())['questions']
key='DDBCCACDDABDABBBDBCADCBDCCCDBCD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_II_PAGE12_KEYS==key[30:31]
rows={31: 'dee0becb439ce728a9aa6e6ee0152e3660f4caa3b9ce3cb62b82424eb1075eb9'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==12 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Coordination Compounds II p.12: 1 printed rows and complete key grid')
