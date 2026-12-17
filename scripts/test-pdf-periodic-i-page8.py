#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.8 Q82–92 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page8_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE8_KEYS==key[81:92]
rows={82: 'c560348013875ddd81026d7889e7cdca468a2b82d613543e82850e945dd11f38',
 83: 'c42d179c7ae5ba18cde94c83a23561b9087f5e481fdc2f2e2d2ed0f2f9e5da0f',
 84: '672b86835d63eb5a2ad20ff13021a874b7e70f561208ad395b66a7c7ab603079',
 85: '6938871981c320c35a37903fc2bd5839a7b422ac148306bc8f5a9243dbf2f493',
 86: '25bb97422b678f0605076f63e1abd57b0160ff5a1d13e1c51d43199e028e71e9',
 87: 'fb0eb3c5a607515d7ce53ddc4fb0d23d4fccd64e48be6ca2c8a1fcea8afb8913',
 88: '2b3cd60828825189954bf65da455f9ca11fdf798bcc89804b02665c1287e010d',
 89: '05c62e578cb471c88df69b720d230980f3cbe2c6de30821c0af85e45f248c5d4',
 90: '54d8723bbfdf19402b3cbfadd41ba3d0d425a7077871a484391982bf01c32abf',
 91: 'accd10a15747c45d303478139fc9ad053d95fa79fb18238b59d05f963d7128c3',
 92: 'dcaf8c8e8a66a852290fc85519b89c059b1fe11c33d4a8a44186d264997aa575'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==8 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS Periodic Table I p.8: eleven printed rows and complete key grid')
