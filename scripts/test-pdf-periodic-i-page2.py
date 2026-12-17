#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.2 Q1–14 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page2_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE2_KEYS==key[:14]
rows={1: 'c8daf9168d34e87ba2f8e0207e877190baa9a4233505048447a8dfe843859d29',
 2: '4759e4edbd146b6ede878e9ae66e15c360cc66c46441e316b4322b57ec75271f',
 3: '9728c02d82596580ac94ea61282e820e16e9b19db833275fda0b2326fb4cb95a',
 4: '40b9957625b330f4127c8b38e45ca8e68e64855e6b9eb4bc1c597c2e0e1b9e5b',
 5: '56fa4e21684bf6fa3498522ec9b1e6a62c126a12792332bd498f87dbef400411',
 6: '483d817c4915c731f6ce91c4d921d55cbc4e54328e3570263b932f140598c804',
 7: 'a1b1321dff5549fdd4b13e94049885bdb3b8fc96f584a984ccc4d9c554b888fa',
 8: 'e3efe9a2aa7106818aaaaa91c29c2971a1dba6103865d96e12596bc2db554ddd',
 9: '9d5a41248104da8594ca532fcc788a0d045bd075d2dab596165f47dc50048d42',
 10: 'c72dee0141254c77795d37b03c3ea6387cf77622e7b163853676db3ae21f3a49',
 11: '9bcfa9fdc8ab9dae6321a47ed07855cc5eaf350589718ca65e65920264c4b24f',
 12: 'cb5b1008d1d5fd91db68344a7537c94c6b57da7dc093e0ac6f8275909ed12cff',
 13: 'aa82a15c3d45b5a0ed3c2f4623eb932af8018d7fb4077a983f7de6d1b7ccf5b1',
 14: '76bedff124b8be86e9b43f083cc862436c174056fd2ccb276826111ab4bae1d7'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==2 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS Periodic Table I p.2: fourteen printed rows and complete key grid')
