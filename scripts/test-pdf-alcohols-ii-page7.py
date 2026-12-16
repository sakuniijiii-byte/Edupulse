#!/usr/bin/env python3
"""Alcohols II PDF p.7 Q1–7: full printed options/key and source-image crops."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('checked',ROOT/'scripts/pdf_alcohols_ii_page7_overrides.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
key=''.join(c.ALCOHOLS_II_PRINTED_KEY_ROWS)
assert key=='BBCABDDBCABDBBBDBAC' and len(key)==19
assert set(c.ALCOHOLS_II_PAGE7)=={1,3,4,7}
src=json.loads((ROOT/'data/chemistry-alcohols-phenols-and-ethers-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex2.json').read_text())
assert len(src['questions'])==len(bank['questions'])==19
assert src['document_metadata']['total_figures_cropped']==29
for n in range(1,8):
    q,b=src['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==7,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1]
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    assert len(q['options'])==4
    if n in c.ALCOHOLS_II_PAGE7: assert (q['question_text'],list(q['options'].values()))==c.ALCOHOLS_II_PAGE7[n]
    refs=q['option_figures'] or {}
    prefix='pdf-figures/chemistry-alcohols-phenols-and-ethers-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
assert src['questions'][3]['figures']==['Q4_fig1.png'] and not src['questions'][3]['option_figures']
assert src['questions'][6]['figures']==[f'Q7_fig{i}.png' for i in range(1,5)]
assert src['questions'][6]['option_figures']=={label:[f'Q7_fig{i}.png'] for i,label in enumerate('ABCD',1)}
assert all(not value for value in src['questions'][6]['options'].values())
hashes={'Q4_fig1.png':'16b807dbcbf6b4e55225c62fca172ee6e1a36256bf23e417a431ff4447bfe8bf',
  'Q7_fig1.png':'9ce51840dc9da9a2f8a72dc316959947ad5262af2b4586e570a2ba7afbc10735',
  'Q7_fig2.png':'f86cca53c985485527dd89e48e5c261bcc865da5b147a54c8e13ccc835ff96f8',
  'Q7_fig3.png':'810355149c4a7e14564f17ab22bc954c75ee65959a9cdd134b5f60102bec3c31',
  'Q7_fig4.png':'8d8984e3dfd0b42ccd7c9c617f67a4a90c6368de2503340cfd60a969fcd0d745'}
with zipfile.ZipFile(ROOT/'images'/src['document_metadata']['figure_archive']) as arc:
    for name,digest in hashes.items():assert hashlib.sha256(arc.read(name)).hexdigest()==digest,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,717,532)
print('PASS Alcohols II p.7 Q1–7 and printed key, complete Q4 reaction and Q7 P/Q/R diagram rows')
