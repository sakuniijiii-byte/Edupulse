#!/usr/bin/env python3
"""Coordination Compounds Exercise I PDF p.6 Q60–73 and printed p.8 key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_i_page6_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex1.json').read_text())['questions']
key='ADDBDCDABBBDBDBCCBAAAACBBBCDBBCACDBAABAABCCADBBBBBABDABBDBBCBCBABCBBDDCCBCCDABDDBBDCBCDDCDDCD'
assert len(src)==len(bank)==len(key)==93 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_I_PAGE6_KEYS==key[59:73]
rows={60: 'cd6b25f9a0dd8b6f7100e07ec7564833149dddf5eb34c3396d89a189f999c079',
 61: '325fe9c4c281c9e22d8970e2e1d7b5a8f1ac8c5720e72b0cb60ec63988d26591',
 62: 'd6909cb454a241d91cd7eeb2c3d2c8981f43b0c6f1a3f5ac5f3cee4207ee63ca',
 63: '43b1d680e0be5123c8a214e2f6865e875ae5b19298c7736f7ff530dece33a248',
 64: '069ced829737b83886ec771090391edc6e9f863dd8a0fab655b61cae6efd5e60',
 65: '6e959c40778d8f27348009e3c819427ad90d415da6f4c0060f00a84364ce9ac6',
 66: '67f6ded18138ed885ba25395065909a963849730a8c958bbeb163cdbbe5d6e68',
 67: '6c9d71d5335c8d509b62c200e1b2cf3a13b0184fa7b20d8334d2ab40dff19b3c',
 68: 'ad857f32baa397a791bfee9e232763352b9b06cf12a10e0b4cd30c3e0e25db8f',
 69: '667645d61f683dfd2d131da48b7de608a85fffc169bf6fe896746ef9888488d2',
 70: 'ef7b9cfde0cb30d60327e1d5a65af73ae77e0279ae9694c10bc23a04215a2d18',
 71: '76f9a9337a5829cadfa8afc09399b703be4a9372d32b609ed12b0a83d2a496dc',
 72: '0253fddbf5d5960a51cfcac064077d385be77180cca0a02510c37a736f11bf41',
 73: 'c3144b82c6b5fa3cc7950fa5acb8ce1d7de86822b59a78c46f3724935d3f606f'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==6 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['option_figures']
 if n==69:
  name='Q69_fig1.png';assert q['figures']==[name] and b['img']==['pdf-figures/chemistry-coordination-compounds-ex1-'+name]
  with zipfile.ZipFile(R/'images/chemistry-coordination-compounds-ex1-figures.zip') as z:raw=z.read(name)
  assert hashlib.sha256(raw).hexdigest()=='4f6841bb5b87325ebc2e71201f989c4628507b86aad0d4360e2cc315c57ae590'
  assert (R/'images/pdf-figures/chemistry-coordination-compounds-ex1-Q69_fig1.png').read_bytes()==raw
 else:assert not q['figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,511)
print('PASS Coordination Compounds I p.6: fourteen printed rows and octahedral diagram and complete key grid')
