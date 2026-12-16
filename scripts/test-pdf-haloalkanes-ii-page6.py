#!/usr/bin/env python3
"""Haloalkanes Exercise II p.6 Q1–7, printed key p.8 and figure placement."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_haloalkanes_ii_page6_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex2.json').read_text())['questions']
printed='DABDABADACBDBCCDA'
assert len(src)==len(bank)==17 and ''.join(q['correct_answer'] for q in src)==printed
assert r.HALOALKANES_II_PAGE6_KEYS==printed[:7]
rows=['8adce72c1afc5cb536dcacb0b1719457e4b4a7e34ef815c9e8be0dfafecad248','2528023eff862b69a34200d9616abe8490023b7991d3289ed10a998a0def53a7','d80861852aeb6e5298ad9ec544c572a5c4c2f0ee1dbddb85e2501a5372096901','0a0c94ca3bb007ac46cab56b6e7423511a69f688c02777cdfa2d8c4546ce7136','6e426bb931e3e2d2475f47246366cc194b95a17b372b66ab66b82c6019fa7ee9','70bfef63b11b7ea03c0bec785303c2d3b2d6c5f3f4b06a632b6f3db41af90ec4','b605975b8ba6a3d3f35675b0405c8b6f2a7812a90d07dc8464145e1c367400b8']
figs={1:['b17ff084afc6bad38c9c0c9546b3ac316d8f39eff43d77e2533b6eaa5ddf9a00','aa548543ed9672ec646e784a8e3bbfe353df8abeb0d105aed8251f746f20a9e9','2e5a9cdc598d45bc293eb7c5b49440c56b9713fcdfc3002b2771856f23c548b5'],2:['134eefd10deca2f0ac8e7e1deb9df53d1adf8e1bf2e1f47248ed628ea8c9e228'],3:['4ee0cbe84747824b870348a88ac4fbce6715765e0c24e0ede2f49e0895b46168','9cade6c4189bcd91831c2769c23bd1777b3303d01b629eb1e5edd592e47a0bdc','e6b3d9ff54e79074a24151b731aec99c58beaab47b14d85b552c213a0cb6f49b','5b9c150152fb2477a53466978daa1b8ddb3d6d454d5e952dfc785cfe21f18710'],6:['962e967664a2d0d243af10e860d04e2e4bb3791c99b22a1dab00bfc327921b14']}
ref=lambda name:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex2-'+name
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex2-figures.zip') as z:
 for i,digest in enumerate(rows):
  n=i+1;q,b=src[i],bank[i];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==6 and q['question_number']==b['no']==n
  assert q['correct_answer']==printed[i] and b['a']=='ABCD'.index(printed[i])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text
  names=[f'Q{n}_fig{j}.png' for j in range(1,len(figs.get(n,[]))+1)]
  options={letter:[names[j]] for j,letter in enumerate(r.HALOALKANES_II_PAGE6_IMAGE_CHOICES.get(n,''))}
  assert (q['figures'] or [])==names and (q['option_figures'] or {})==options
  assert b['img']==[ref(f) for f in names if f not in sum(options.values(),[])]
  assert b['optionImages']==[[ref(f) for f in options.get(c,[])] for c in 'ABCD']
  for name,sha in zip(names,figs.get(n,[])):
   raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha,name
   assert (R/'images'/ref(name)).read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,710,511)
print('PASS Haloalkanes II p.6: seven printed questions, keys and complete diagram assignments')
