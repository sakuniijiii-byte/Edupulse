#!/usr/bin/env python3
"""Haloalkanes Exercise I p.4 Q24–27 against the printed p.5 key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_haloalkanes_i_page4a_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
printed='CBBDBBBDCCDDACADCDADACACCDBACDDD'
assert len(src)==len(bank)==32 and ''.join(q['correct_answer'] for q in src)==printed
assert r.HALOALKANES_I_PAGE4_Q24_27_KEYS==printed[23:27]=='CCDB'
rows={24:'27724ede21cb6f90b2d1ce6b876d2c158a1a4dbff9841d9f14aa9b201c588c40',
      25:'6efd290909b3a6ad00c3a0679567d32ff8bc369f0ee720b8778f43cd6cccea37',
      26:'4ea61165833856e1c78ab15d1bf7fabed7e3247f8c24839281bee07ece009f5a',
      27:'31b7102abeb9b2674c2212a0e5488d04be53218a251d4110427ccb315edb0009'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==4 and q['question_number']==b['no']==n
 assert q['correct_answer']==printed[n-1] and b['a']=='ABCD'.index(printed[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and q['figures']==(['Q24_fig1.png'] if n==24 else None) and not q['option_figures']
 assert b['img']==(['pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-Q24_fig1.png'] if n==24 else []) and b['optionImages']==[[],[],[],[]]
assert tuple(src[24]['options'][letter] for letter in 'ABCD')==r.HALOALKANES_I_Q25_CHOICES
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex1-figures.zip') as z:
 raw=z.read('Q24_fig1.png')
 assert hashlib.sha256(raw).hexdigest()=='db4a5bacf83760cc70260736eb702cacc36238a417b01853cb8175fb342aee20'
 assert (R/'images/pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-Q24_fig1.png').read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,718,521)
print('PASS Haloalkanes I p.4 Q24–27: printed key, intact reaction and optical d/ℓ labels')
