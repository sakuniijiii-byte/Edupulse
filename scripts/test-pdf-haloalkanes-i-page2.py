#!/usr/bin/env python3
"""Haloalkanes & Haloarenes Exercise I p.2 Q1–13 against p.5 keys."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_haloalkanes_i_page2_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
assert len(src)==len(bank)==32
printed='CBBDBBBDCCDDACADCDADACACCDBACDDD'
assert ''.join(q['correct_answer'] for q in src)==printed
assert r.HALOALKANES_I_PAGE2_KEYS==printed[:13]
rows={
 1:'773d87446140ad1ff4e713f6029ba5cda8dc8eba2071ef60ec8c01cc999c67a5',
 2:'20b49f9df597015e30f403a03f5719268d4ec7f79beb286a7e4899bff4925c2a',
 3:'1cb4d9e3ef79276d7956b00c8fa2949289a187e360243da5394e89f0324a6176',
 4:'002daf31c39cb57e9643e29ab5193d8aebe24264badfef4df51460e0067d3c4f',
 5:'3c8e529557e5fb6d59bcae6d6eea1012aba76fb1cb6eb84241204b5d1901a565',
 6:'631f4aa41e1d67bf72d440b8f11f6f9fad281162008aa1c92a8dc86e924d0806',
 7:'adad9c4ed2f5492d601bd40b69ca0eebab501702c9111b8739ef25cece267fe0',
 8:'b3c211ff47d879c84760aa6d69916a0c8ca2b8b96a7ff3f9dbaa4129008bf471',
 9:'c85476bca2c85b91e5aeae5113131564681bab61389455c6bd16b622ef7c3c5a',
 10:'61927b5813ce22aecb8e1beda3aee2e065714e2aefb8eed8d2cfdf99a3cc1e3b',
 11:'ef25ef4b23560dad16c167b1438454e411da19d887b13c8334a0fe1574ae5467',
 12:'1b19bfff1fe6f79629d031aa568fea1e35952e1957682e954df4292835a9609d',
 13:'e725c5633ef64a173194647b1285583bd8cb630858ca3163c24d6c6b90ae5794',
}
assert r.HALOALKANES_I_Q13_PANEL==(330,619,542,689)
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==2 and q['question_number']==b['no']==n
 assert q['correct_answer']==printed[n-1] and b['a']=='ABCD'.index(printed[n-1])+1
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text
 assert q['figures']==(['Q13_fig1.png'] if n==13 else None) and not q['option_figures'],n
 assert b['img']==(['pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-Q13_fig1.png'] if n==13 else []) and b['optionImages']==[[],[],[],[]]
assert src[11]['options']['D']==r.HALOALKANES_I_Q12_D
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex1-figures.zip') as z:
 raw=z.read('Q13_fig1.png')
 assert hashlib.sha256(raw).hexdigest()=='dba94f282c98a400ae5e2df962e44882bd2e721793e66803b7b7595e96ddcd38'
 assert (R/'images/pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-Q13_fig1.png').read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,711,511)
print('PASS Haloalkanes I p.2 Q1–13: source text/keys and complete labelled SN2 structure')
