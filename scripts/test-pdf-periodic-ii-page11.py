#!/usr/bin/env python3
"""Periodic Table Exercise II PDF p.11 Q1–10 and printed p.14 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_ii_page11_overrides.py')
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
assert tuple(r.PERIODIC_II_PAGE11_KEYS)==key[0:10]
rows={1: '1c8ea5feac1bc6fc2b82ce01bfc5799b3fe9ae48ce2565a7bd6c17181bdfeb10',
 2: '2c9a25eb1f3d648dc90651f9f4ed13a9269ec0a17fabe4bfc9cf708291e826b4',
 3: '711521ef8b46f71cd5b90c5012c6cdcf1b4b8f8a8db908854f6f8f028d05eb84',
 4: '0cde9947e07d7053be75f05607657b5b17aaa0ca890b48282cb9d96a4ce5364f',
 5: '687e504504c178601d0c0431a0fedd3150207f5c40d081e7473d938c4b2c38e0',
 6: '2a0676c3604207402d8e40603251579344312868f1cfc5eed2efe3aedf098f49',
 7: '43028dfb3e579ee1be48894dd92481e3ba9ae5cebcba613eaed6f9c483c9ad4d',
 8: 'f5e1b5fe46df9593e3012b3f7a19f5f461f13ce3553447492639394a1ec1ce70',
 9: '968b9fbf1e06ddbc3922954b070276a48b804b3d3da781c48000f3d1bcf3d0d2',
 10: 'a3b172bfc26c1499e1564602f031f6778d94504f85e9dbc7bfb0491d2e8e7d0e'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==11 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1][0])+1 and b['acceptedCorrect']==['ABCD'.index(c) for c in key[n-1].split(',')]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,711,511)
print('PASS Periodic Table II p.11: 10 printed rows and dual-key Q10')
