#!/usr/bin/env python3
"""Haloalkanes Exercise II pp.7–8 against printed Q8–17 and p.8 key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_haloalkanes_ii_pages7_8_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex2.json').read_text())['questions']
key='DABDABADACBDBCCDA'
assert len(src)==len(bank)==17 and ''.join(q['correct_answer'] for q in src)==key
assert r.HALOALKANES_II_LAST_KEYS==key[7:]
rows={8: 'b7b6afcf367052dd9db0d4267c4101ede944b34bd72f3121f07c4dc12ff9099c',
 9: '6c11487ccc6fb0aa81e299efbd1e0ceb16f444b0475929d979fcdfd4b64e244f',
 10: '9fbf54986b74859b0fb94fa1aa0ac8b4a15b9bcdf3e8906d2831c844ec10c7f0',
 11: '3be045430ce0f5b3fcdba04285ca74b731b74d9dde6994f14fe9d1c6b97fb5d0',
 12: 'e685d4191b71f4d99e0e3d9d68c1b9c45da45c6b966501c188af8891cec11685',
 13: '3ad238276d524f8150793405bc01cf047d5a3c206a6b54d94ede33344d9b98f9',
 14: '73729cdb9804a7688a4c3496f8967cf86321f3944dea024211a40f55a8498f49',
 15: '4112b78fea15ab8db93ce30f18ec3490e49e3bfcf8db3df24fdb28a9ddbef6f8',
 16: 'c534de2f45240da38850d44e5551182caeaa8ed4eb057fed70c70be29505a5fc',
 17: '8e8e58b54dc0251f06a995e0c33cd9098efefa74df46e2c5bc2dfac2bf9395f8'}
figures={'Q10_fig1.png': '96004454b5fea282fc09727540c6ef29b8959c8f771e2b72cfff37d264138250',
 'Q10_fig2.png': '9f4f012eec5832721bfac7c98ba12030d05513867e39c8d31bbcd3dc301d30d4',
 'Q12_fig1.png': '989ea0b94325a415dcc3c05c16c45573fc1d1473d19d0c348e00fe711b0275ef',
 'Q12_fig2.png': 'f06268b297d27402f5dd8dfdb629c2001f99a8437b83b43ef08ae70f2ac3ce06',
 'Q12_fig3.png': '2d6038ca4a129e32d86b20248b7271e9ab2557fbe043bbcae9ff3cd394bb7672',
 'Q15_fig1.png': '76bcc80e70db5265191154ade44154a156cd99fb92430bba54a739a9c709b7e2',
 'Q16_fig1.png': '7471c1d47040c4dec2288dd8b64599e22fe5be7ac66985dde5ad553251885b50',
 'Q17_fig1.png': 'fa253ba78fcea0d0af1f85c0bb533da9b4527836642635f349a0965f3da1792c',
 'Q17_fig2.png': 'f8c88262572713bdbd7a1ef79790d96ad74f7d11530ae76c07bddbe48cec54a9',
 'Q17_fig3.png': '96e8125b6a88ee5891d1bee82ffb9166e91402abb2a985eccd27b3acb1c30727',
 'Q17_fig4.png': '53c48dd1b855f20e8da296b9ba25749912a9971b3874c8e44ce5c09c385e5f8b',
 'Q17_fig5.png': '9949f4dcf60ce71b54d6a3c7cdfd4a7e45be131a7e2ffa23d9fcf95b396d452e',
 'Q8_fig1.png': '9b9cb420e0238e738912b2c08e69f00db17cd34ed848a6b2acc8bcfa68512d8e',
 'Q8_fig2.png': 'd327e87302699aaf8b3eb94f78a153969ec17dfafc441582cadf811ff8218192',
 'Q8_fig3.png': '975ced52c6e65c8f696527e215b778bfed9e76233359872b1b331430fc109b72',
 'Q8_fig4.png': '191e81177ca308fc86a4bfc30edfa6f346ecdc5b5a5d1eeb0fba211047b9ba19',
 'Q8_fig5.png': '90772a658ed392859f544c3ec9a4e4d96c041acc384364b918d5e1054a069255',
 'Q9_fig1.png': '8252f7e6eef15a0dad79a70aeffb6a65c56d43902f61625d6906ff30a68533a4',
 'Q9_fig2.png': '584d3991e586ba8806645d3a3036b55b7fd3a10c8aa85a013c90b2cef5cc8c99',
 'Q9_fig3.png': 'e98b9975ff8d0170f4449d8b9f1cf15eca99447bf3330299954335785714ec9b',
 'Q9_fig4.png': 'b29d882f84c6cd0a6c0d896c5e5ee78e6610f1069bb523e9f7facadae3cf05b7'}
counts={8:5,9:4,10:2,12:3,15:1,16:1,17:5}
ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex2-'+f
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex2-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==(7 if n<=14 else 8) and q['question_number']==b['no']==n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text
  names=[f'Q{n}_fig{i}.png' for i in range(1,counts.get(n,0)+1)]
  labels={8:'ABCD',9:'ABCD',10:'CD',12:'BCD',17:'ABCD'}.get(n,'')
  offset=int(n in (8,17))
  options={c:[names[i+offset]] for i,c in enumerate(labels)}
  assert (q['figures'] or [])==names and (q['option_figures'] or {})==options,n
  assert b['img']==[ref(f) for f in names if f not in sum(options.values(),[])]
  assert b['optionImages']==[[ref(f) for f in options.get(c,[])] for c in 'ABCD']
  for name in names:
   raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==figures[name],name
   assert (R/'images'/ref(name)).read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,706,503)
print('PASS Haloalkanes II pp.7–8: all ten printed rows, answer grid and complete diagrams')
