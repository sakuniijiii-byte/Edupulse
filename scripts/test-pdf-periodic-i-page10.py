#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.10 Q107–110 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page10_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE10_KEYS==key[106:110]
rows={107: 'ad5d2286452cbe10c18730c7224efb913d65515bd4668a2dff36238550e8c138',
 108: '45ef91d3b0a8ae909f70a4da1d7ca375bf49c6eb0ecf032b04a943dd0d03b077',
 109: 'f5b2f4e1e45f380d69854ca5bee8ad5871a27dfddb8de60cfb33e582ef9da877',
 110: '1e60c4b818075e2f22c492ff93712908d9bd8d5e43c31bae19d4032ff63de69c'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==10 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Periodic Table I p.10: 4 printed rows and complete key grid')
