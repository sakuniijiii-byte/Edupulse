#!/usr/bin/env python3
"""Coordination Compounds Exercise I PDF p.4 Q29–45 and printed p.8 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_i_page4_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex1.json').read_text())['questions']
key='ADDBDCDABBBDBDBCCBAAAACBBBCDBBCACDBAABAABCCADBBBBBABDABBDBBCBCBABCBBDDCCBCCDABDDBBDCBCDDCDDCD'
assert len(src)==len(bank)==len(key)==93 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_I_PAGE4_KEYS==key[28:45]
rows={29: 'cdae0844194e4bdadae3f6b2069c336134eb7b6e9c09663bf120d8bde0566f4f',
 30: '358150507cf99889a5cb8cae91d4b43bfae55ab9e384130af728d5dfb700e749',
 31: '3e14b825649e4473442897be58aa42f844e1a2006988eadab3a6e79cd9dcdc00',
 32: '6cf7caff5fd852654dfd7819082cfad1d960c20ffbfaa4697d121386fb7023bf',
 33: 'cec2fe1c0e1f3d2b4998359d3e43aedb4c49b6779296703013cdea77d8a48973',
 34: '936cfe015819fe1597923affcb7cd2e70407f677caa1b3e02dacfd9cb29592e5',
 35: '5b2f346a0b80fa45ee08a186eef94d82360c4a742c0c13fa29833b6c45f40d9e',
 36: '30023ba8af1bebc73bb422d7e6dd8600040c7dd2f239a6a13335cc4f8b69fda9',
 37: '697c0b49b25a03f93141bd4eb56edb7d8a2dee3e4a47158d516541ca84a38216',
 38: '0e88c6510c1c2f381c1f82117ec7c5aa54de2fa3349b636bd5da64cb9e670177',
 39: 'c68281793af2ca6a99c95b1603bf744a391e1644fa3bb2b2353a244d06435628',
 40: '77271010415d371b297ad4c45bdc81d771ab378f3ccf4f6550b6e5cfecb98dff',
 41: '1bd54327c8d5986cd297b7652972c49cf0cc487354241a702b6b050ba65c6edf',
 42: 'e19150f72b581192de78db8bf39ffc6a57a476e3b9bb4e80969f9d1b9d2ff33a',
 43: 'e5b750ea8f39670d105130b55256d5f7d4a3ad49f5f75bac32d12f778ccd4f30',
 44: 'c1fcfed7ccb01e6f71323ba9fe2fbe048333582d821ad2edf6cb42e41ca8b02a',
 45: '4ee659f9d5fdf1270b5a0b3347b710e4cc1e8df9e2daccdaf7e25f18b66f7256'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==4 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Coordination Compounds I p.4: seventeen printed rows and complete key grid')
