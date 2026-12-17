#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.9 Q93–106 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page9_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE9_KEYS==key[92:106]
rows={93: '9088d6b98cf8f7db9875906950859258283b7b52b4dcbce3152e2d6adfffe076',
 94: '0d477fd7bdb8d940e5976ae452aa2a7a99205b26c3b7e5908374521bd799d990',
 95: 'fb9534fb4b80b8ccf48b61ae9a53628784ee2f8a8b5e6be0b4ffb286767e46cc',
 96: '6af7a78bd87df87571d0f7451a8c660a7e10b790e9180455dd390e4e3c49808a',
 97: '4dde303cf3adf5a9ca05859e72b91f15b155929a0a4c77a51043fc04b764c64f',
 98: '323fbe052ad1fb6b0d0f59b1f2fe990d62d189dd08905eb9651bae6c8a81ae9d',
 99: '44b9870d0f68c89be926d3ac3aa28de5e6e4abcf0f127ea032e608c7d1aa8b12',
 100: 'bdef2daf13fd0b85adb694c5ec508130d21b3deb77604c08784007cb036b51bb',
 101: 'e28f28b6886901c9527545ce5bea5bdde79be75a93576994cf62e0aa73a5a791',
 102: 'cefad41a71e106c2dd4d288994b98f3f106ab2cdaffc2481cd9077867fe2144b',
 103: '516d6f2c82cc6f9bf1dd13837ba1bdf04b24bc61bcc2e0d721edd78323559454',
 104: 'd4ed554b6cbe9c24980a5b5663688f39b52c8c5e67b3fa5ff7fa6db662ea472b',
 105: '9919f8edf3e0d997380de6bf3bc16249a9fbcedcc1b2a2c714bfdba2ecda5336',
 106: '69ab0f6e44c7ab0daae4a4e0461c2d1fb8fbd1be59316e68b7dc3b88c327e71a'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==9 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Periodic Table I p.9: 14 printed rows and complete key grid')
