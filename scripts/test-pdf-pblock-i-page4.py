#!/usr/bin/env python3
"""p-Block Exercise I printed p.4 Q31–45 and p.6 answer grid."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_i_page4_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex1.json').read_text())['questions']
key='BBACDDDDACCADBBCBBCABCCCBACDDCCBCADBABDCDCCCDDAABACADAAACBCABBCACACDBCAD'
assert len(src)==len(bank)==len(key)==72 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_I_PAGE4_KEYS==key[30:45]
rows={31: '2a299caf5ab825b5079dc08d32edf3326f20a328df8835dea609323c27bba40e',
 32: '68f626274c2f379d1cf4d3b216580fa687959412e364a767a9f520ae4a609dfe',
 33: '36479e4ebad6841d7dd32792463c80d38563d23fdf05d49664a369b028c7ab3a',
 34: '9b475d9a58e1c26f48256405eab3cb4360b072da1ecc2236a161148cb7875ed0',
 35: '1d366b0f66a47695905da50edbc0e333d5b199b76eac76808702dbf58173120a',
 36: '0feef7b9117c061d7ec62f4f72905ad353b2bf345c91eb4f47c10dc823da657e',
 37: 'e04577321aa19011d767999b13d5b075f1001d08b5cf508aeb4928416ce5f3c6',
 38: '80242adc7418b30a2e8e135be41a04db1c2943f119ebe7bd64ddf52af3393a33',
 39: 'f360e14aef04047443871a4d16325d2405b11f5981af5ac597958ac7f04905d4',
 40: '903696d9a2d5994aa6a7541d742850d860e996082db1492c1ce2d1b5300bfcbd',
 41: 'e6cf4ad23a6b0affb5420f0e5d04bda9f77212c269395906a64d102ae35ffd56',
 42: '976afbd56c137d6005f274f0f079067659c9f581b4f71c719a9f2317cc671ca0',
 43: '71f6c7b14e0e610ea443ebaaeaa97c75adbcc4c3e0a8f16d06fa519f2613eeea',
 44: 'dcbdf2c91dd521d768835c4c6d176b1d13e6e28086e78a57661b35b238ec0304',
 45: 'ee5747161f4a8d29bce2aa0328e176a9dac86de230e2342ea0b477fde7158423'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==4 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,710,511)
print('PASS p-Block I p.4: fifteen printed rows, full key and phosphorus/sulfur formulae')
