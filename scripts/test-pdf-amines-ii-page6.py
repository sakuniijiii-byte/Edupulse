#!/usr/bin/env python3
"""Amines Ex II p.6 Q1–7: printed choices, key, complete reaction art."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_ii_page6_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key=''.join(r.AMINES_II_PRINTED_KEY_ROWS)
assert key=='DBDBBADABBABACBABCDACDACABCC' and len(key)==28
assert set(r.AMINES_II_PAGE6)==set(range(1,8))
source=json.loads((ROOT/'data/chemistry-amines-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex2.json').read_text())
assert len(source['questions'])==len(bank['questions'])==28
for n in range(1,8):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==6,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_II_PAGE6[n],n
    assert (b['q'],b['o'])==(q['question_text'],list(q['options'].values())),n
    refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
    if n in (2,3,5):assert not q['figures'] and not refs,n
assert source['questions'][0]['figures']==[f'Q1_fig{i}.png' for i in range(1,6)]
assert source['questions'][0]['option_figures']=={k:[f'Q1_fig{i}.png'] for i,k in enumerate('ABCD',2)}
assert source['questions'][3]['figures']==['Q4_fig1.png'] and not source['questions'][3]['option_figures']
for n in (6,7):
    q=source['questions'][n-1]
    assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,5)]
    assert q['option_figures']=={k:[f'Q{n}_fig{i}.png'] for i,k in enumerate('ABCD',1)}
# PDF p.6: Q1 azo products are four whole molecule rows; Q4 complete
# benzoyl-chloride/aniline reaction belongs to stem; Q6 all vertical H/CH3
# labels are included. Q7 intact images match Ph-CN, Ph-CONH2, Ph-NH2, Ph-NO2.
checks={'Q1_fig1.png':'fcc31b1db700fdb3040b969037356974d384ec0ffd23d9244bde40a9d2445b1b',
 'Q1_fig2.png':'362917cc1f896e098ef420d425579f9934afcaa96839d4948ed3450051cba9eb',
 'Q1_fig3.png':'3d9ca4101708ddcf0c46633e9808ab3952c691659590febed89c9d8ae81cb28a',
 'Q1_fig4.png':'2447225174ba42b0c601adc55a427cc2d2798bf9b618efdf5de40fe55475f1fb',
 'Q1_fig5.png':'f5057ce715e479bd03b8b2c72601ea4fc247bdfaadc5471d2337111ca6a32792',
 'Q4_fig1.png':'5204e79470cb8a2fad0e79199515415b0b1e6164be7305d90f5906443baba8b8',
 'Q6_fig1.png':'9f4a218950b95d89efed5656c168ca534c30ac5074e52f89c3c0d9531726967c',
 'Q6_fig2.png':'2caff4f46137318f11ebc24fef156cb7338e4461f66d8fc9a4a2fd87d75778a7',
 'Q6_fig3.png':'bd017b51edd3e0483c6db95ecb52b3cbc8a410836188e7e0a4f79ee73a90efb6',
 'Q6_fig4.png':'9480230ef3cad8930578ea45916ce4a708826038e4385f79720a6476d4a95309',
 'Q7_fig1.png':'d981dc13e62b260d851fd1a6d8100556569e59f4c6a773e9ad8cb28822c490b3',
 'Q7_fig2.png':'ea286da0315f81df4327d5641a48cf661fc533152556aa35c890dd78f17d8fdb',
 'Q7_fig3.png':'9ab9fa552b46f9b2244a6d9473fbab4ea29383ddc58fa9174f6786459d51ba12',
 'Q7_fig4.png':'b1f6bd3859c6b8a25aabb6dd88ddb4e50f85510e8e068000915a718a34c3218a'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex2-'+name)).read_bytes()==content,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,509)
print('PASS Amines II PDF p.6 Q1–7, printed key and Q1/Q4/Q6/Q7 complete figure mapping')
