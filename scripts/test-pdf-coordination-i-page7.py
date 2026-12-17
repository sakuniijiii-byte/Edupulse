#!/usr/bin/env python3
"""Coordination Compounds Exercise I PDF p.7 Q74–86 and printed p.8 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_i_page7_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex1.json').read_text())['questions']
key='ADDBDCDABBBDBDBCCBAAAACBBBCDBBCACDBAABAABCCADBBBBBABDABBDBBCBCBABCBBDDCCBCCDABDDBBDCBCDDCDDCD'
assert len(src)==len(bank)==len(key)==93 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_I_PAGE7_KEYS==key[73:86]
rows={74: 'd5144495f0c159ef9101ae2e8caf7e853cfacd5fcb3837c5e00b7b2ccfc5a827',
 75: 'fe6426e15a77c96af1d8a8b17400d57ddad5f091db6530543e4c4e495d958349',
 76: 'b200222bb593d217451151353a1cd20d65a58171595aacd1cfb54aa392b7f1f4',
 77: 'ef83757504740f9da21591bae7b2c60e9f8c81f75d5421e41da26ff55034c67d',
 78: '37390f9a0a820320dce77ecc07ab3f1d900e92646a3f0e4ecad4e2c34c9b1a79',
 79: '70a8780b7ac8584c21d0d413d81a8facc3b3f497632d12e51b9371de2b17a57b',
 80: 'a43da195a4bad6a37c573cb340ff951dafa73777f86e527f1f78ab07a85c700c',
 81: '3193d9f946d5b90e7607f33624dc0b94ede5a20759454a59f2de8f3fa5e412ca',
 82: 'd11d5d5b1129d12c15fda39d7c4bfd6af81bc0c801d492d929f705d1b1d3240b',
 83: 'e2695221c9d4847d8d4594b17aa80b72df8d6bcfd6348e5a82e213d681da7146',
 84: 'be5d00624be1921868e2a7a2637c2434a917563af20dd588f8bcd47f2af07ad2',
 85: '48317f058859909323a6a22f35fdace8f1d249df849883471da7c7175d5f4a27',
 86: '58a280f7b4ab30c2ef7356aae13968996ee23bb5e639cb91683d916724fd1809'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==7 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Coordination Compounds I p.7: 13 printed rows and complete key grid')
