#!/usr/bin/env python3
"""D/F Block II PDF pp.5–8: all 27 question/choice/key cells."""
import importlib.util,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(page):
 name=f'pdf_df_ii_page{page}_overrides';s=importlib.util.spec_from_file_location(name,ROOT/f'scripts/{name}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
p5,p6,p7,p8=[load(i) for i in (5,6,7,8)]
assert p5.DF_II_PRINTED_KEY_ROWS==('DBBDDAABBDAAAAC','CCAABBCCCDBC')
key=''.join(p5.DF_II_PRINTED_KEY_ROWS);assert len(key)==27
repairs={5:p5.DF_II_PAGE5,6:p6.DF_II_PAGE6,7:p7.DF_II_PAGE7,8:p8.DF_II_PAGE8}
assert {p:set(v) for p,v in repairs.items()}=={
 5:{1,2,4,5,6,7,8,10,11},6:{12,14,15,17,18,19},7:{20,23,25},8:{26}}
src=json.loads((ROOT/'data/chemistry-d-and-f-block-ex2.json').read_text())['questions']
bank=json.loads((ROOT/'data/chemistry-d-and-f-block-elements-allen-pdf-d-and-f-block-ex2.json').read_text())['questions']
assert len(src)==len(bank)==27
for n,(q,b) in enumerate(zip(src,bank),1):
 page=5 if n<=11 else 6 if n<=19 else 7 if n<=25 else 8
 assert q['question_number']==b['no']==n
 assert q['page']==b['sourcePage']==page,n
 assert q['correct_answer']==key[n-1],n
 assert b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 text,opts=q['question_text'],list(q['options'].values())
 assert b['q']==text and b['o']==opts and len(opts)==4,n
 if n in repairs[page]:assert (text,opts)==repairs[page][n],n
 assert not q['figures'] and not q['option_figures'] and not b['img'] and not any(b['optionImages']),n
assert src[7]['options']['B']==r'$\mathrm{HgI_4^{2-}}$, $\mathrm{I_3^-}$'
assert src[10]['question_text'].count('\\sqrt')==5
assert src[11]['question_text'].count('\\rightarrow')==3 and r'\xrightarrow{\Delta}' in src[11]['question_text']
assert src[18]['options']['A']==r'$\mathrm{Cu_2\underline{O}}$ is –1'
assert 'underlined atom' in src[18]['question_text']
assert src[19]['question_text'].count(' | ')==5 and src[22]['question_text'].count(' | ')==5
assert r'$\mathrm{Cr^{2+}}$ is oxidising' in src[24]['question_text']
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,516)
print('PASS D/F Block II PDF pp.5–8 Q1–27, key, matching lists and underlined atoms')
