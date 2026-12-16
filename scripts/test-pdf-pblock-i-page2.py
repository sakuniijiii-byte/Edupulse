#!/usr/bin/env python3
"""p-Block Exercise I printed p.2 Q1–15 and p.6 answer grid."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_i_page2_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex1.json').read_text())['questions']
key='BBACDDDDACCADBBCBBCABCCCBACDDCCBCADBABDCDCCCDDAABACADAAACBCABBCACACDBCAD'
assert len(src)==len(bank)==len(key)==72 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_I_PAGE2_KEYS==key[:15]
rows={1: 'e81bb3718a14a9f065ce94075a1eb940144ae88d1fbfe59c2bbcd614fea6f5af',
 2: '8ed207311ecb334393fbd3100c8b9ff1adfc94481659a832f12d1893207a27a4',
 3: '26a22a75ea726c581b1bc041f6c1097141aedfed831389823868e9b62cb9fc0a',
 4: 'f2205cd474a0f74fb9b657dcb555873011515d78525ac8e3cceecc82973b59b9',
 5: '322622cfd7ebb5af19cb2d9847bb4458df35b65550400e68bfaf8d6eac620cc6',
 6: '31c477a875b16b2b068fafc1fafb5df52c0d06f89a99cd72fd48ecc829cac058',
 7: 'cf00347512a3b20aad001ce38f6d56d4e60465a8f2ab98a6b29a1a4eb5d91281',
 8: '566ecc55cd1138188cc08ce6ad8e54202dac8423e39f1b221298df4f77532725',
 9: 'abd5f902e101ef2784552ed75d0ba0651babb5baad263ce9125f7276dc934331',
 10: '7a2720095f28384c408c25db480150203be62391fdf0e654a8bcd431f055fca5',
 11: 'e47e58f224f87df3c5189db6dca43938c9fca400971b178d317c599d23492e14',
 12: '555fdf9e0b844ded90fab0236cff4eee949b22b32bf997164e7f19ad3e4725dd',
 13: 'd71cba7544de9892fdac578652b39d32eb0c134bd909cfb0ef9838c6c391275f',
 14: 'a1069393475c484cdaddb40842666059607e0836810498a4c08d90b6feb92936',
 15: '7ed0c71fe912fb9ef3f80c7b106f1bc754ff7c3f1f3c7b8ea58b2c05b5db07c5'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==2 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,710,511)
print('PASS p-Block I p.2: fifteen printed rows, full answer grid and chemical subscripts')
