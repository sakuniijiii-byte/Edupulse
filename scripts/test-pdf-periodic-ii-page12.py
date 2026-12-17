#!/usr/bin/env python3
"""Periodic Table Exercise II PDF p.12 Q11–19 and printed p.14 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_ii_page12_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex2.json').read_text())['questions']
key=('B',
 'B',
 'A',
 'A',
 'B',
 'A',
 'B',
 'C',
 'B',
 'B,C',
 'A',
 'B',
 'D',
 'D',
 'B',
 'A',
 'D',
 'A',
 'C',
 'B',
 'B',
 'A',
 'A',
 'D',
 'C',
 'A',
 'C',
 'C',
 'B',
 'C',
 'D',
 'C',
 'D')
assert len(src)==len(bank)==len(key)==33 and tuple(q['correct_answer'] for q in src)==key
assert tuple(r.PERIODIC_II_PAGE12_KEYS)==key[10:19]
rows={11: '6de580fae21b241e4d1ba8bab4592f64429e65839093090d9fec0bce1aa8cc20',
 12: '7c4c4d3b78bf33c9e31cc106b2229236584d3b98747b8e3a97adb83953d00092',
 13: '8adf98090caa875c2db338d0e92d06f894a9673bb8dcfeb479312016abbf38fd',
 14: 'd6a2225e27853e158763381d3bb121c86ba964ca5266c5555b8b8b314700e109',
 15: 'ad2149d9c5e940ad341042261a6f8daf35814bba8bba2f463a09ecb5a1392428',
 16: '9e6b5e559f9102e8732c0aaa5d918a8c96d9bc6a7d85bf0f0412336756fd8927',
 17: '6ab6792b995925486cf5be2a40cfe51a4601c7bb14f3d3c7791c240c8d33d71d',
 18: 'eff7bef120129be1094a914970028304b926645b37c978052b550df5db3a1169',
 19: '54c638b1dbf1427e19ef1bd4862b27484d63a90e5f3030f84898e8f241ed5e4a'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==12 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1][0])+1 and b['acceptedCorrect']==['ABCD'.index(c) for c in key[n-1].split(',')]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Periodic Table II p.12: 9 printed rows and dual-key Q10')
