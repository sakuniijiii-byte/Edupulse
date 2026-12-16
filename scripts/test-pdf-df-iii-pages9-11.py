#!/usr/bin/env python3
"""D/F Block III PDF pp.9–11: all 33 rows/choices/printed key."""
import importlib.util,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(page):
 name=f'pdf_df_iii_page{page}_overrides';s=importlib.util.spec_from_file_location(name,ROOT/f'scripts/{name}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
p9,p10,p11=[load(i) for i in (9,10,11)]
assert p9.DF_III_PRINTED_KEY_ROWS==('DDCCACCDDCADCBA','CABBBCDBCDCDACA','DAA')
key=''.join(p9.DF_III_PRINTED_KEY_ROWS);assert len(key)==33
repairs={9:p9.DF_III_PAGE9,10:p10.DF_III_PAGE10,11:p11.DF_III_PAGE11}
assert {p:set(v) for p,v in repairs.items()}=={
 9:{1,2,4,5,6,8,9,10,12,13,14},
 10:{16,17,18,19,20,22,24,25},
 11:{27,28,29,30,32}}
src=json.loads((ROOT/'data/chemistry-d-and-f-block-ex3.json').read_text())['questions']
bank=json.loads((ROOT/'data/chemistry-d-and-f-block-elements-allen-pdf-d-and-f-block-ex3.json').read_text())['questions']
assert len(src)==len(bank)==33
for n,(q,b) in enumerate(zip(src,bank),1):
 page=9 if n<=14 else 10 if n<=25 else 11
 assert q['question_number']==b['no']==n
 assert q['page']==b['sourcePage']==page,n
 assert q['correct_answer']==key[n-1],n
 assert b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 text,opts=q['question_text'],list(q['options'].values())
 assert b['q']==text and b['o']==opts and len(opts)==4,n
 if n in repairs[page]:assert (text,opts)==repairs[page][n],n
 assert not q['figures'] and not q['option_figures'] and not b['img'] and not any(b['optionImages']),n
assert src[0]['options']['D']==r'$\mathrm{Y^{3+}<Lu^{3+}<Eu^{3+}<La^{3+}}$'
assert src[11]['options']['D']==r'$\mathrm{Cr_2O_7^{2-}}$'
assert src[17]['options']['B']==r'$\mathrm{VO_2^+<Cr_2O_7^{2-}<MnO_4^-}$'
assert r'\longrightarrow' in src[18]['options']['D']
assert '(At. nos. Cr = 24' in src[29]['question_text'] and 'At. nos.' not in src[29]['options']['D']
assert r'\mathrm{Ti^{3+}<V^{3+}<Cr^{3+}<Mn^{3+}}' in src[31]['options']['D']
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,522)
print('PASS D/F Block III PDF pp.9–11 Q1–33, ion orders, equations and printed keys')
