#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.3 Q15–25 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page3_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE3_KEYS==key[14:25]
rows={15: 'a48519d122eff9dd54801dddfe626cdeda6b9ef0cf33e6b8ce436a584185cfbd',
 16: 'e49bfc2143b2d18e869618ce028940b71ee2fb7a57a3f66c12cd065984c00c2f',
 17: '5f96f050384bd7fc6cb3592bd8b727509b287341863c2ed2488e42267cce72d2',
 18: 'bb8431f2ca2b38677b94a8474224a72a025c84c4d86eac461c85513b890743fc',
 19: 'ed912fa367658247bfee35a189c52c79e30051f5da6db831550c158b090f74fd',
 20: '3990cdef79b0dc1b9b46475b2d091810098207d42c5d4a25bbea94844cc63584',
 21: '3811ff9f757b428db8c7e2e1d1166eef701ddd38d11c53229067f500f7784c98',
 22: '43aeacc040ade5d7a83b143665071bca28df2da64e6e45271867b86142fc5fdb',
 23: 'c0109ecfc285967c819db96f5fe2710d93d41a891bf6802194502e74898f5ce0',
 24: '96f7ef6928d92f33205f6465d28b92c9a28f261119d1dae6d2f9d64054d5d89f',
 25: 'c477abf0cb2552c372a80e05eeee7cf174f4bba4f2198fca737f4943f17b1752'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==3 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,511)
print('PASS Periodic Table I p.3: eleven printed rows and complete key grid')
