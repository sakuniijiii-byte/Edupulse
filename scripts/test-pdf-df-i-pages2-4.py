#!/usr/bin/env python3
"""D/F Block I PDF pp.2–4: every Q1–40 and all 40 printed answer cells."""
import importlib.util
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(page):
    name=f'pdf_df_i_page{page}_overrides'
    spec=importlib.util.spec_from_file_location(name,ROOT/f'scripts/{name}.py')
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
p2,p3,p4=[load(i) for i in (2,3,4)]
assert p2.DF_I_PRINTED_KEY_ROWS==('BBACAAACABCAADC','BDCDDCCCDDBDDDD','CBADCBBBAA')
key=''.join(p2.DF_I_PRINTED_KEY_ROWS)
assert len(key)==40
repairs={2:p2.DF_I_PAGE2,3:p3.DF_I_PAGE3,4:p4.DF_I_PAGE4}
assert {p:set(v) for p,v in repairs.items()}=={
 2:{3,4,5,6,8,9,11,13,14,15,16},
 3:{18,21,22,23,24,26,27,29,30,31,33},
 4:{35,36,37,38,39}}
src=json.loads((ROOT/'data/chemistry-d-and-f-block-ex1.json').read_text())['questions']
bank=json.loads((ROOT/'data/chemistry-d-and-f-block-elements-allen-pdf-d-and-f-block-ex1.json').read_text())['questions']
assert len(src)==len(bank)==40
for n,(q,b) in enumerate(zip(src,bank),1):
    assert q['question_number']==b['no']==n
    page=2 if n<=16 else 3 if n<=34 else 4
    assert q['page']==b['sourcePage']==page,n
    assert q['correct_answer']==key[n-1],n
    assert b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
    text,opts=q['question_text'],list(q['options'].values())
    assert b['q']==text and b['o']==opts and len(opts)==4,n
    if n in repairs[page]:assert (text,opts)==repairs[page][n],n
    assert not q['figures'] and not q['option_figures'] and not b['img'] and not any(b['optionImages']),n
    assert 'f-BLOCK ELEMENTS' not in text and all('f-BLOCK ELEMENTS' not in x for x in opts)
assert r'\overset{X}{\underset{Y}{\rightleftharpoons}}' in src[5]['question_text']
assert r'$\mathrm{VO_2^+<Cr_2O_7^{2-}}$'==src[20]['options']['C']
assert src[25]['options']['D']=='Cr'
assert r'4f^7\,5d^1\,6s^2' in src[32]['options']['A']
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,717,532)
print('PASS D/F Block Exercise I PDF pp.2–4 Q1–40 and 40-cell printed key')
