#!/usr/bin/env python3
"""Printed Haloalkanes Exercise I p.4 Q28–30, p.5 Q31–32 and answer grid."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_haloalkanes_i_page4b_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
key='CBBDBBBDCCDDACADCDADACACCDBACDDD'
assert len(src)==len(bank)==32 and ''.join(q['correct_answer'] for q in src)==key
assert r.HALOALKANES_I_LAST_KEYS==key[27:]=='ACDDD'
rows={28:'e13510381867e9f182b3e1ffd7f4625e3147b411d228e964d81860dca7ad6c2f',
29:'f147ac885eccef08d77830b0432bdad4f12eadf2b72dbb8e194dd4f2dad5f534',
30:'a0ffc7cfc12ca9d457f2f8844e625dd990312c18741e662f9f5f58e5f122b1c3',
31:'a3cb5917d97b4d8029bda2f9b7dd9976641cb7b6a4b50fc5ebffa6989dc5082a',
32:'a7abbe096a32436243420b53f1cba4956b771a4588db931f8bcbda30bd3b34eb'}
figures={
28:['9323981305b96ed3ad1c61d03fe9108c868970d5ac68d0ec91474bffd1faad92','ff36192c6c87f65b8b5a58b09a4ed28f336942d9531f180d84d760e8f00ddaed','c694b1d952ed5df7ae0f248b05d4a0aa40d8efbb50d351a997590b1b87fedc01','27c45e67939148f5f8c8551d18e2e10f501e9f6ad33179283075231cdae9eb9a'],
29:['f50110f1b68ee72b4046952984d3446f0a36ebabc670b68f199288b1bc0dafb6','f88beb30ddff1aafae873d93598b557ed0ba0849d30123676a7380ec4ff55a6c','cac6e91bce0d5d369e197dcf90cc0e9d9d5306fba4ba00bb226f60e75110f654','b6e522e7872a4c7c2ca903f3034e393925741321567c45083d241cd04f407fc4'],
30:['c5a2c11e2f12692bc45a6b8cadcdae813b1b46d1e1a0fb3df51c14fa63bf717e','010665e54a0db0f6ef7819a6e21f9205e26f35bb724d6e8627a5fb492d03c33e','558e6fb2f0069f44da9260602c92ed4f1a0842e81879cae2d1068560730695ce'],
31:['7aae3a8b9804a0a89361983238653face80c1367a63f880e305971ac1c53f239','0593d18e88976cfc18ab95d81331ead5745d7ee80e5718554bfc80e2297dd1bc']}
ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-'+f
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex1-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==(4 if n<=30 else 5) and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text
  names=[f'Q{n}_fig{i}.png' for i in range(1,len(figures.get(n,[]))+1)]
  expected={letter:[names[i]] for i,letter in enumerate({28:'ABCD',29:'ABCD',30:'ABC',31:'BC'}.get(n,''))}
  assert (q['figures'] or [])==names and (q['option_figures'] or {})==expected and b['img']==[]
  assert b['optionImages']==[[ref(f) for f in expected.get(c,[])] for c in 'ABCD']
  for name,expected_hash in zip(names,figures.get(n,[])):
   raw=z.read(name)
   assert hashlib.sha256(raw).hexdigest()==expected_hash,name
   assert (R/'images'/ref(name)).read_bytes()==raw
 assert r.HALOALKANES_I_Q28_PANELS[2]==(347,72,540,138)
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,711,511)
print('PASS Haloalkanes I Q28–32: printed key and complete reaction panels on correct answer cards')
