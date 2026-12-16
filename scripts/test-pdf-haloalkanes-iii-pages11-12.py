#!/usr/bin/env python3
"""Haloalkanes Exercise III pp.11–12 Q20–31 and complete printed key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_haloalkanes_iii_pages11_12_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex3.json').read_text())['questions']
key='ABCDCDDCABDDDBDDBABDCCACABBDBBD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.HALOALKANES_III_LAST_KEYS==key[19:]
rows={20: 'de97edc1869baecbbcf06352d797c5073994a468a5df79074626fd391e56bde8',
 21: '0731dfcdb189197caf5f02707cdf2d98f23f282b2072b588012b516e964b34e0',
 22: 'b22e8563f83fafaac6f84e2bdd001486afc8942593ba9da975febf0d01eba43e',
 23: '079e5e14e619fce61f8f997033958fc0f96f29011cb4e622555180d86c03ca43',
 24: '4be5bd9cd8f50157d50863e42b39af017aab35717b2cddd479a47701851960b7',
 25: 'e6be7caf6ad47089ee9b65bd0491edbc9b92059c2e4c42c17bd8d1644edf7d7c',
 26: '779a69a20e3ad0e91486a067fe01da6992e89ede0928d68e0bb52573ef6dc556',
 27: 'af97026d9ad44ce65cf66bc935e13e46a122ae98d140c07346e0cc18d5b42d60',
 28: 'c7887037df1582c46e5963c170a857513824ee3e519ddeca7dcf845ccafab738',
 29: '3a7f460d7c8d9210693bc34396bab87eae01cb9b9606f197e1935bd0683cb764',
 30: 'dd2212e38b73503435b58acc22f815fccbad40115a5ba2279d06ce579e774f68',
 31: 'bfd2b3917372c6c3ffe55ad496dfa21ce0b457b5f7d740f2f3ac397ac79612c3'}
figures={'Q20_fig1.png': '78b4a412817fc093ac5f8186cacd30e9db4d28933a81afa78c564c1719dbc270',
 'Q21_fig1.png': '1435639375bced6b4fc938099ea76ef4de167f351b21844fc0fe94c76a89c967',
 'Q25_fig1.png': '7445f71f8c113c530d9f13a110a5b53da4026f24e5d9beb49daf3a263c9d6c6e',
 'Q25_fig2.png': '18135499823318d065d0c873e96b7f85ba3572ce01c089e63ff28a37c89902fb',
 'Q25_fig3.png': '4f27a1733c068e7e1bc46cc56980c7d3a10449de46d5d5b253783148ec1a243d',
 'Q25_fig4.png': 'd06c1c192c75c3533f2afa80add44bdafea0160c0e041911b16ed13c905b7212',
 'Q29_fig1.png': '9f53a1ac284e2d5fedfca6a8e604b08d5af2c922fe58191807b56c53780d4cce',
 'Q30_fig1.png': '462493081d81d0051923692f6c74ba087c5e2bcdbc4590f3d586766f89d0d168',
 'Q30_fig2.png': '49c4d0391000dd81e3152fa7f1bb5db30eb61f189129b2a30bb61828c623ef4c',
 'Q30_fig3.png': '6ff1ec897d7f8d80c4d914804fb2220540ca48cbbc4b0ae050b944789339eb21',
 'Q30_fig4.png': '87c92247fd38428b17f87d03124fadbf2d000b562b89149b5c2aef6506357bd4',
 'Q31_fig1.png': '7465d5096fc3c0f070ba7d59bd97aedf2d4eb3f833487fd4064341d069141288'}
counts={20:1,21:1,25:4,29:1,30:4,31:1}
ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex3-'+f
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==(11 if n<=28 else 12) and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text
  names=[f'Q{n}_fig{i}.png' for i in range(1,counts.get(n,0)+1)]
  labels='ABCD' if n in (25,30) else ''
  opts={c:[names[i]] for i,c in enumerate(labels)}
  assert (q['figures'] or [])==names and (q['option_figures'] or {})==opts,n
  assert b['img']==[ref(f) for f in names if f not in sum(opts.values(),[])]
  assert b['optionImages']==[[ref(f) for f in opts.get(c,[])] for c in 'ABCD']
  for name in names:
   raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==figures[name],name
   assert (R/'images'/ref(name)).read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,707,511)
print('PASS Haloalkanes III pp.11–12: twelve printed rows and complete reaction/product diagrams')
