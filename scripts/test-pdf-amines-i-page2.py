#!/usr/bin/env python3
"""Amines Exercise I PDF p.2 Q1–12, choices and p.5 printed grid."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_i_page2_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key=''.join(r.AMINES_I_PRINTED_KEY_ROWS)
assert key=='DBCCCCCCCCBBBBCCDCDDCDDCAABABCCCBAAA' and len(key)==36
assert set(r.AMINES_I_PAGE2)=={1,2,4,5,10,11,12}
source=json.loads((ROOT/'data/chemistry-amines-ex1.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex1.json').read_text())
assert len(source['questions'])==len(bank['questions'])==36
for n in range(1,13):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==2,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1]
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    assert len(q['options'])==4
    if n in r.AMINES_I_PAGE2:assert (q['question_text'],list(q['options'].values()))==r.AMINES_I_PAGE2[n],n
    refs=q['option_figures'] or {}
    prefix='pdf-figures/chemistry-amines-ex1-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
    if n!=12:assert not q['figures'] and not refs,n
q=source['questions'][11]
assert q['figures']==[f'Q12_fig{i}.png' for i in range(1,4)]
assert q['option_figures']=={'A':['Q12_fig1.png'],'C':['Q12_fig2.png'],'D':['Q12_fig3.png']}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in {'Q12_fig1.png':'34a5608a7e7fa91d8c6da636ebddd761393db8d4190eec95e69de84e2fc32de0',
      'Q12_fig2.png':'8d36715b1cd69c3c9605ba3ea8bfe01afe753015b23276ae77c604ba4962826f',
      'Q12_fig3.png':'6cd75d119782e86a144a3ba454a41cb0c8541fac120051c141bdf53b86fa0b71'}.items():
        assert hashlib.sha256(z.read(name)).hexdigest()==digest,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,717,533)
print('PASS Amines I PDF p.2 Q1–12 and p.5 printed key, Q12 molecular choice mapping')
