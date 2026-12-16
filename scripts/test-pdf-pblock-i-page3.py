#!/usr/bin/env python3
"""p-Block Exercise I printed p.3 Q16–30 and p.6 answer grid."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_i_page3_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex1.json').read_text())['questions']
key='BBACDDDDACCADBBCBBCABCCCBACDDCCBCADBABDCDCCCDDAABACADAAACBCABBCACACDBCAD'
assert len(src)==len(bank)==len(key)==72 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_I_PAGE3_KEYS==key[15:30]
rows={16: '86d81b50cf94e73c1af65d1b6a097f9b8ee35c0114866f926a74ed9ee55c6187',
 17: '3f3b19fe8a3032bef387b9c3c80881fa40f20372e16901e979411bdac402ccbb',
 18: 'd5b57931d2c82c9fb0c42d76152481e70c654dfca2f4649669abb2253753bb0f',
 19: 'b597959b41f6b90aa35f1e077fead6a2862e2ac3aef02b2b62dde8713b3c657b',
 20: '437efbd16a9fbe9928b48db0f774f015824bbdef75ed44668fd9705b5d2c8b8b',
 21: 'ab4d91a7ba9a518d9d5e0323f8db73d55d55a51f83b13a5a091823475ef65f52',
 22: '4183d2940163a62a117a9fbd5b3fd0a8e802a96d545f57702c0385907f05031e',
 23: 'cb0736220e3e8e3398616df92c8dbccc9ad9b4ac64da39a585ab6b71d310c085',
 24: '9c91e36f5dc35af1556676d15e4a67add23ddc92850342f0f606b002b07f136f',
 25: '4b394ba4b899078f0d75e4f6036e7bd41b91a56de666dcd5eec829435505dd30',
 26: '09ccb2e0b347476f45742e9092887d9e78417077be12421cd6f410bcf38aa8ed',
 27: '52b52f42120f3cf4a147439d40bec9197d91d5859c4b521936ad19e35ba813be',
 28: '8e904e20969649dcf4e8b1099d5d710e1374b25c6abdbc9b6cdc2208ac129bdf',
 29: 'dc019ccdd42bebb2b20aaffbc5fd4aa8e03de51a8da8d2812a0b036e586e071a',
 30: 'd8598fe00369b0d6510bf6d8f52a06f56e22775e90bbcb8ca19d0fb95a3074b6'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==3 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,707,511)
print('PASS p-Block I p.3: fifteen printed rows, full answer grid, alum and graphite notation')
