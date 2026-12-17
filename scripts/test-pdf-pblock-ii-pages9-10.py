#!/usr/bin/env python3
"""p-Block Exercise II printed pp.9–10 Q21–33 and matching answer key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_ii_pages9_10_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex2.json').read_text())['questions']
key='CBDBBADAACADCBBACCADBCCABABBCBABD'
assert len(src)==len(bank)==len(key)==33 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_II_PAGE9_KEYS==key[20:28] and r.PBLOCK_II_PAGE10_KEYS==key[28:]
rows={21: '3cf0bcada8bb173c4f576de85fdfbc96e920cad11a379684d7168ba351c647e9',
 22: 'fd2ad532dc164cdaa76d2d2a37bf3a2682e654e01205ef1ebbca7614c0b373e1',
 23: '848a01f54d9ba3edffe7395e01bc258c8fbf2598d8faa35c2c2172b1eb289e73',
 24: '10b9d974e13a7c5287ef5e10a69e95885c960dedf7bf08d71d7720b6b5d0dfe0',
 25: '94a0a6e57d9a516fd5049acf37ea4bc78a28ebdf5004d423e2de081c3021f4df',
 26: 'b41665fbe7b35b4e758957b00b4965dd52df9a71f3131991f03742e3cdbd59a5',
 27: '0e7dcc1cdf650660fba7237ef52d34eda8aa04fd73e8ee30db9f31e7f526219e',
 28: 'a7a99ac5ed9810acd23251339ea6acc944b3f282b416c8ae124ca55671660efd',
 29: '7d72830331896bffa76658e9acb940c543c5b67e5c14305383fa59671b1e60a5',
 30: 'ee02b617fbffa342999bcf91ddeaed99fed5c9b42da429ec04bd778adaa321e8',
 31: 'f8a9f72501de10b3ebc2f7119dccc87826ad54e3df6c17dcceb109de012bcda9',
 32: '0d4ad1b316c35380f04cd188dfa58be3571fd0d8553583f92042a02680ac0dd3',
 33: '5740ef45438f7978489ba26351e1f89841b1a406bb1896d61524c927f0909608'}
figures={24: 'a4069fa372695c95fb21132e9fafaf748ece9d22e21db979765df45f9f59abdd',
 28: '38c3667b0c0e56629e1be4d2e1a6d7bc43d0bcccfd8020de8ef78cebe8a27796',
 31: '1b72352ed26298d27208048edfca186c7ef6aed73cea76bd8364e1580da71704'}
with zipfile.ZipFile(R/'images/chemistry-p-block-ex2-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==(9 if n<=28 else 10) and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text and not q['option_figures'] and b['optionImages']==[[],[],[],[]]
  name=f'Q{n}_fig1.png'
  if n in figures:
   assert q['figures']==[name] and b['img']==[f'pdf-figures/chemistry-p-block-ex2-{name}']
   raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==figures[n],n
   assert (R/f'images/pdf-figures/chemistry-p-block-ex2-{name}').read_bytes()==raw
  else:assert not q['figures'] and b['img']==[]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS p-Block II pp.9–10: thirteen rows, printed key and complete matching tables')
