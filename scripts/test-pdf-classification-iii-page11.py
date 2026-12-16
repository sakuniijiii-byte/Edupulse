#!/usr/bin/env python3
"""Classification Exercise III printed p.11 Q11–18 and p.13 key grid."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path

R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_iii_page11_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex3.json').read_text())['questions']
keys='DCBCCBCDBCCBAAADBCCDDDDAAACC'
assert len(src)==len(bank)==28 and ''.join(q['correct_answer'] for q in src)==keys
assert r.CLASSIFICATION_III_PAGE11_KEYS==keys[10:18]=='CBAAADBC'
rows={
 11:'6a85816ed9160bbf97d72e79116700216565c52a3ca23cec81bac2cbf82cbb6c',
 12:'4638cb9f98fe44fc0c1a6eda6e482fb8329ce21ace940357701a6dd04defd112',
 13:'3ed4bdf4acd49ea47b1d8a071aded979749476e9ff9b5195192614fd468167f8',
 14:'dada19a7304af598cdcf11bfb74be0c40484789ad84326cceff86472a9ee13b1',
 15:'95ec1c14ee034f5133dcf76b4013a007d457d9ea04d5c6fa15f416499955b6ef',
 16:'5e22211e4e23abc82bac1449fe262067242fde09c87da872d4ae1c8a0a82f41e',
 17:'70f6e93f72d77e79464b27de0bce001c30f181518be703b4806f71b138850554',
 18:'b9aa83caec917c923f72ba189a6ec3c5498644cf0244066e172b818599030788',
}
figures={
 'Q12_fig1.png':'0e6eccd315f33b4924ebaf709b119ab40b634b35ab452a5bf0a24be960042f3a',
 'Q13_fig1.png':'c4f73be13771bde7fc7c6c6d887ed6e8dc209e4dc3bff5f51d35222c35f70488',
 'Q14_fig1.png':'8d2b0149d1e98a301d668b4a2870b7ce9273964c113c94c93ee041d1ac03fe2f',
 'Q15_fig1.png':'af41bae781610390d7af9757c99b1f09c9a2117270d2be79bec9e69a5e13489c',
 'Q16_fig1.png':'030e02ab4ee092a8c141938d6b4b2b22d3ea6ba0f2c00986fd31f316d395c642',
 'Q17_fig1.png':'e83108103b00b52bbb1ea826a7e6dec781e867eaf203eb35947e285235ea9e31',
 'Q18_fig1.png':'8541329775b4b5808e36c7629ef820823d3ffa2149b93e7b769b1a46269ed708',
 'Q18_fig2.png':'f1aa372842356cea10651c00d2132f78361db798ae96d2d9278ce5db2d0c9319',
 'Q18_fig3.png':'d84f2c2ce602ebd1e81cc6f9dae7172a2a6f513703d43ea5a47c47c40c42fde7',
}
assert r.CLASSIFICATION_III_PAGE11_PANELS=={16:(427,249,462,285),17:(404,384,499,445),18:(346,686,445,741)}
assert set(rows)==set(range(11,19))
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==11 and q['question_number']==b['no']==n
  assert q['correct_answer']==keys[n-1] and b['a']=='ABCD'.index(keys[n-1])+1
  assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text
  expected=([f'Q{n}_fig1.png'] if n in range(12,18) else
            [f'Q18_fig{i}.png' for i in (1,2,3)] if n==18 else None)
  assert q['figures']==expected,n
  mapping=({'B':['Q18_fig1.png'],'C':['Q18_fig2.png'],'D':['Q18_fig3.png']} if n==18 else None)
  assert q['option_figures']==mapping,n
  ref=lambda f:'pdf-figures/chemistry-classification-and-nomenclature-ex3-'+f
  assert b['img']==([ref(f) for f in expected] if expected and n!=18 else []),n
  assert b['optionImages']==([[ref(mapping.get(letter,[''])[0])] if letter in mapping else [] for letter in 'ABCD'] if mapping else [[],[],[],[]]),n
  for image in expected or []:
   raw=z.read(image)
   assert hashlib.sha256(raw).hexdigest()==figures[image],image
   assert (R/'images'/ref(image)).read_bytes()==raw,image
assert src[14]['options']['D']==r.CLASSIFICATION_III_PAGE11_OPTIONS[15]['D']
assert src[15]['options']['D']==r.CLASSIFICATION_III_PAGE11_OPTIONS[16]['D']
assert src[17]['options']=={letter:text.replace('→', '$\\rightarrow$') for letter,text in r.CLASSIFICATION_III_PAGE11_OPTIONS[18].items()}
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,718,521)
print('PASS Classification III p.11 Q11–18: complete molecules, 28-cell printed key and Practice placements')
