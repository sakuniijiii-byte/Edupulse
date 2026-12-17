#!/usr/bin/env python3
"""Classification Exercise III p.12 Q19–26, source figures and printed key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_iii_page12_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex3.json').read_text())['questions']
key='DCBCCBCDBCCBAAADBCCDDDDAAACC'
assert len(src)==len(bank)==28 and ''.join(q['correct_answer'] for q in src)==key
assert r.CLASSIFICATION_III_PAGE12_KEYS==key[18:26]=='CDDDDAAA'
rows={
 19:'f09e9c6b7e400d39ba45b98ecfe474ac15fd48a3c77dd86701520ad0e62e3e75',
 20:'02cd4c256c89028497e90467f9918eaf782b7314000bdd4dc63cdf5d91fe0e28',
 21:'4543d1f34eabd94e8f926258d2f0635e9a9383a0e6e83866940101241909e85e',
 22:'c632ef6f3e2e8d170ec141057b7da8434aa36e5cb18c44622ae5dfa1a66ca302',
 23:'48913c199b9deac9a832e2c9a9398a39a4e1eb21f59443c842155a2f71e0b768',
 24:'7652b07fe97015f79caab7b593e8c1f1324bb5c0a5e47fc554f5e46c392ecddf',
 25:'e4dd808131c1b4d8653f71b20c4fe5ed60710a58228f94fa3e206750593e9329',
 26:'6d5f8b3bd11560f094ece97b279203914eec3f0845cebe43389d78302fdc524b',
}
figures={20:'21ad39da29202d828b2f06b407f1b27970ea4d61f5a8446d07203b40a0d19bca',
         22:'0fa294405fad7d325ef5dcf0b1fc421430dd07949a1c33a937bd917dd061fa9f',
         26:'7b841a5f0a9a175026e3459d95c3b69bcb3c97b7206b9d2113add0f5e706e9a2'}
assert r.CLASSIFICATION_III_PAGE12_PANELS=={20:(50,270,287,423),22:(168,623,236,662),26:(332,586,416,645)}
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
  assert q['page']==b['sourcePage']==12 and q['question_number']==b['no']==n
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text and b['optionImages']==[[],[],[],[]]
  name=f'Q{n}_fig1.png'; ref='pdf-figures/chemistry-classification-and-nomenclature-ex3-'+name
  assert q['figures']==([name] if n in figures else None) and not q['option_figures'],n
  assert b['img']==([ref] if n in figures else []),n
  if n in figures:
   raw=z.read(name)
   assert hashlib.sha256(raw).hexdigest()==figures[n]
   assert (R/'images'/ref).read_bytes()==raw
 assert 'Q20_fig2.png' not in z.namelist() and 'Q20_fig3.png' not in z.namelist()
assert all('^' in src[20]['options'][letter] or '2n' in src[20]['options'][letter] for letter in 'ABCD')
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,509)
print('PASS Classification III p.12 Q19–26: printed key, matching table and intact molecules')
