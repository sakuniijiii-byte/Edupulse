#!/usr/bin/env python3
"""Haloalkanes III printed p.10 Q10–19 and matching p.12 answer grid."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_haloalkanes_iii_page10_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex3.json').read_text())['questions']
key='ABCDCDDCABDDDBDDBABDCCACABBDBBD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.HALOALKANES_III_PAGE10_KEYS==key[9:19]
rows={10: '4d1607b60ae01ff3a98badb43b12fefa595e5abc69b8e9bee55b19a3dd0a92d8',
 11: '7c0bedb02d80b80082a8a7f023155e7a40cbb873c867ee798504bfa58f19470c',
 12: 'd66201e7ca26f660502b518f8e28308434b0f893ebc5ae7acb35c823c1a1ee24',
 13: 'e093c02a81407c8504d86fdf0deb920c3cb3c23b197f59a26175be32edf07831',
 14: 'f1d81d2fc527365690e9e8a386e5a33ecfd5316f6d63a525931ebe045edc2651',
 15: 'c42436e2d3e128ade2ec210f925c2147503183c36ae5182d035fa86ad081a397',
 16: 'b87eb3bd68ecd74baf54bad880a8b271fc6f3a780539eb852087f2774bd5dc44',
 17: 'ce9634207713d96438e0afccd4c8bbd79335077200ea5e44844a2762fcfbf595',
 18: 'da628e020146192143c69eabeb359d6e18196a6103a0fb2e02070ce96c56680c',
 19: 'abc5a2e6ce0e1102e73f16e87063f08d057b71b78cec7baaaf2f46fbcf56506c'}
figures={'Q10_fig1.png': 'f74dc646a89ea84e80d4c75859e0add925f615e4b71dcd6c8a7131da2a031d70',
 'Q12_fig1.png': '1a380e40138502078264930964fe13ab491f3766974fd534598dd95365ec180b',
 'Q12_fig2.png': '7921d15627dd1dd20f1d587ec6c97c2eb5b9946f65707ad4f82e2dc0a76041a4',
 'Q12_fig3.png': '24da31e3565fff53c630d2b12beb846639fd4fb39b665f9ed80e29f77f2b3694',
 'Q12_fig4.png': 'f16a9934b5011cdfed68202aab8023992388077d2dee579a1759145ef190546a',
 'Q13_fig1.png': '61ad31a56b7ca0aef77636d3f6a7f926818e913f03e01493c1cfcd7dbb9db8d4',
 'Q14_fig1.png': '86ea72025554789ddc2334f1340b462811579d08c3a1c7dd5c39ea60957cb12c',
 'Q14_fig2.png': '8dea54871094ce3705036e7b51dbad8daf444ccba52ff190d7fc8ca89f878ed4',
 'Q14_fig3.png': '13a35c9662a9a699e44b8c45b9590a515354851ca0d773f0333a043f0ea2e235',
 'Q14_fig4.png': '48b1a58162833910ebbd8a347238bf66dc3d711675512b41527b4a15f5d03391',
 'Q17_fig1.png': 'dcb70e60646b30ad31faa5eb04051b59d81e149801433cc6a0206ac9f825b63c',
 'Q17_fig2.png': '13795da805b97258c14fc5bd520cf4e4fe7f39fcfc5d34cff1f241ea9452a842',
 'Q19_fig1.png': 'e074980aaec42b99f1dcb18efcea9aaaecb7630194ab59a36650d00f1ad231f3'}
counts={10:1,12:4,13:1,14:4,17:2,19:1}
ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex3-'+f
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==10 and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text
  names=[f'Q{n}_fig{i}.png' for i in range(1,counts.get(n,0)+1)]
  letters={12:'ABCD',13:'C',14:'ABCD',17:'AD'}.get(n,'')
  opts={letter:[names[i]] for i,letter in enumerate(letters)}
  assert (q['figures'] or [])==names and (q['option_figures'] or {})==opts,n
  assert b['img']==[ref(f) for f in names if f not in sum(opts.values(),[])]
  assert b['optionImages']==[[ref(f) for f in opts.get(c,[])] for c in 'ABCD']
  for name in names:
   raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==figures[name],name
   assert (R/'images'/ref(name)).read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Haloalkanes III p.10: ten printed questions, key and complete SN1 order cards')
