#!/usr/bin/env python3
"""p-Block Exercise III printed pp.11–12 Q1–25, transformation and key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_iii_pages11_12_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex3.json').read_text())['questions']
key='ADDCCACDDDABCCCDDADDDADBD'
assert len(src)==len(bank)==len(key)==25 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_III_PAGE11_KEYS==key[:14] and r.PBLOCK_III_PAGE12_KEYS==key[14:]
rows={1: 'dd123317bd60967669390dbec502d0196cd36926084c28558a4a10bbd244a797',
 2: 'a9c5139f5237755f17203be441b37c02e613b6ed55e28fb1db7676b37b45f58e',
 3: 'ede478b53d4547188d06353e4cc4f1ab45f7261d6a81e90513b90a2eba339b70',
 4: '9897397883f7aec1c89eaf6ce01552c3a17b28ff15857c0994816301778782d1',
 5: '7a18921336e70013324ba8efe320ac5e689c8f11be64cfa4d656a9d0fd6e5c04',
 6: 'bd77fbd6ef87a481d7b74c16175fffe7eb378a2c38b8d1d8e531fa9db7ac06db',
 7: '6fb2b7abfe22f540fd3bcf77181d1438b16a1e80546c80880421b3719d3f5b7d',
 8: '295340f68fecf2a052eba02179d767455075c0dfbf8694999b7f72ac3f41ec69',
 9: '8812d2fc49325891d4e79e4d35f10773f80f4a684e9cbc7002aee3449dcbb4b0',
 10: '333ee56f0b0be62cae9a18be7093df09c2ef230a92f0dd948d570b54dd219033',
 11: '02f65e8fe8ae5652301b567f3cc271e3112ead64fc98c8784c5a5dae4d6bbb7c',
 12: '0de009dee09cfbf02dc6733969827c8207d738e0b5dad022eda35fde46d59ff0',
 13: 'c1ff9d3481b85c5a124716c8d7ed44232302ad2048c4af585fe788920972bc53',
 14: '8b1a0072d4933a6028949424fcf9ac76c8cac57ed7279b2b3e8fe61558f3f83f',
 15: '34f77b44f56aecff79df31a6673bf2fbca5e24cf2824cf495d155c85c765ab75',
 16: '2bcff73b0d9a4b0b1c976ebab527bf6802ac6eabf9de4fde7ee361ab20ab0d80',
 17: 'b179ec72ce3da93c264ecf81ce6bf5c9a216a8f4047a03ccab643786e2898894',
 18: '9a33f1dad3d9dba4b5654e942201468a345a36046412e04aed140e111719fb2b',
 19: 'f5f67c615796b927cf668e53640d013f05cd61072d7637b39ccbb49fc3f4ce00',
 20: 'f3011a02b242a179fce12b7dc0ddef64bbcca17887f42fbf158ac24cd55136b7',
 21: '35b55c49953171a8f4e45f82d8812277ce18f253b1c1ca70a4676a4524f3cd15',
 22: '5b43b6533159c697f920e1c534b35c13b0b61886932cfbca00e73b0623686ede',
 23: '3a261797b2933fd2f80b3a5c2fd4cfd5eb048c809d5c5daa15a5ef23dfd38778',
 24: 'a60ac7937682df2d24fedbabb53efe50ed725c2534644662ac0eb576e03afdd4',
 25: '2f0067e5d78f864040a388c9d0430736cde857203c5fdb6b26e09fdcd9aefa29'}
with zipfile.ZipFile(R/'images/chemistry-p-block-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==(11 if n<=14 else 12) and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text and not q['option_figures'] and b['optionImages']==[[],[],[],[]]
  if n==15:
   name='Q15_fig1.png';raw=z.read(name)
   assert q['figures']==[name] and b['img']==['pdf-figures/chemistry-p-block-ex3-'+name]
   assert hashlib.sha256(raw).hexdigest()=='417046c0d17ae9dc583cbb5cf39589585185353f46087fb2d9cad23f25a4160e'
   assert (R/'images/pdf-figures/chemistry-p-block-ex3-Q15_fig1.png').read_bytes()==raw
  else:assert not q['figures'] and b['img']==[]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,511)
print('PASS p-Block III pp.11–12: twenty-five rows, printed key and phosphorus transformations')
