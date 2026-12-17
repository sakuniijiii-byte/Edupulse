#!/usr/bin/env python3
"""Periodic Table Exercise II PDF p.14 Q28–33 and printed p.14 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_ii_page14_overrides.py')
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
assert tuple(r.PERIODIC_II_PAGE14_KEYS)==key[27:33]
rows={28: '4ad6aaff39ba6a153ede919634d5441d57de2537078829c73077d695de42b015',
 29: '0606eb3a0f4e12acb54f8b03be6c47319e52f4dd3f1bc397f45eed0ef865e2a5',
 30: '704eafd60769990e043d44b4f893664bd4e6e690595f2406477293ddd489646d',
 31: '81dee7c3485d3cc0f1b0eb330c90682b626776de09fdf53fb2200265665b44cf',
 32: '2e9ea88b8c6d16c5dde45873a1dc3c12f4044516c36dc56c5215afa0339b12bb',
 33: 'bb2ba8b5c2436e53fc2cb81e0ac7eb547fb176393118efa978bc3a937141d4fd'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==14 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1][0])+1 and b['acceptedCorrect']==['ABCD'.index(c) for c in key[n-1].split(',')]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,711,511)
print('PASS Periodic Table II p.14: 6 printed rows and dual-key Q10')
