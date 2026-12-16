#!/usr/bin/env python3
"""Purification PDF pp.2–5: all 33 question, choice, figure and key cells."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',ROOT/'scripts/pdf_purification_source_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
assert r.PURIFICATION_PRINTED_KEYS == {1:'BCABDBDBCDBCBDAAAABABB',2:'ABCCABCA',3:'CBA'}
assert {sec:{p:set(rows) for p,rows in pages.items()} for sec,pages in r.PURIFICATION_REPAIRS.items()} == {
    1:{2:{2,3,4,11},3:{13,15,17,19,20,22}},
    2:{4:{1,3,4,7,8}},3:{5:{1,3}}}
for sec,total in [(1,22),(2,8),(3,3)]:
    src=json.loads((ROOT/f'data/chemistry-purification-and-analysis-ex{sec}.json').read_text())
    live=json.loads((ROOT/f'data/chemistry-purification-and-characterisation-allen-pdf-purification-and-analysis-ex{sec}.json').read_text())
    assert len(src['questions']) == len(live['questions']) == len(r.PURIFICATION_PRINTED_KEYS[sec]) == total
    for n,(q,b) in enumerate(zip(src['questions'],live['questions']),1):
        assert q['question_number']==b['no']==n
        page=2 if sec==1 and n<=11 else 3 if sec==1 else 4 if sec==2 else 5
        assert q['page']==b['sourcePage']==page
        assert q['correct_answer']==r.PURIFICATION_PRINTED_KEYS[sec][n-1]
        assert b['a']=='ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect']==[b['a']-1]
        text,options=q['question_text'],list(q['options'].values())
        assert text==b['q'] and options==b['o'] and len(options)==4,(sec,n)
        if n in r.PURIFICATION_REPAIRS.get(sec,{}).get(page,{}):
            assert (text,options)==r.PURIFICATION_REPAIRS[sec][page][n],(sec,n)
        if (sec,n)!=(2,6):
            assert not q['figures'] and not q['option_figures'] and not b['img'] and not any(b['optionImages']), (sec,n)
        assert not any(x in text for x in ['( )','|  |','compuounds'])
    if sec!=2: assert src['document_metadata']['total_figures_cropped']==0
q=json.loads((ROOT/'data/chemistry-purification-and-analysis-ex2.json').read_text())['questions'][5]
b=json.loads((ROOT/'data/chemistry-purification-and-characterisation-allen-pdf-purification-and-analysis-ex2.json').read_text())['questions'][5]
assert q['figures']==[f'Q6_fig{i}.png' for i in range(1,5)]
assert q['option_figures']=={'A':['Q6_fig2.png'],'B':['Q6_fig1.png'],'C':['Q6_fig4.png'],'D':['Q6_fig3.png']}
assert not b['img'] and all(len(images)==1 for images in b['optionImages'])
assert b['optionImages'][2]==['pdf-figures/chemistry-purification-and-analysis-ex2-Q6_fig4.png']
with zipfile.ZipFile(ROOT/'images/chemistry-purification-and-analysis-ex2-figures.zip') as z:
    assert set(z.namelist())==set(q['figures'])
    data=z.read('Q6_fig4.png')
    assert data==(ROOT/'images/pdf-figures/chemistry-purification-and-analysis-ex2-Q6_fig4.png').read_bytes()
    assert hashlib.sha256(data).hexdigest()=='95af3445167b36ced85957d43028336d092fc7b70afe64e0385b0af7970dc5ee'
    with Image.open(ROOT/'images/pdf-figures/chemistry-purification-and-analysis-ex2-Q6_fig4.png') as image:assert image.size==(407,170)
manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (manifest['questions'],manifest['figures'],manifest['figures_assigned_to_answer_choices'])==(2642,715,524)
print('PASS Purification I–III PDF pp.2–5 all 33 keys/choices and complete azobenzene crop')
