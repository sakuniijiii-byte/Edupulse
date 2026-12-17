#!/usr/bin/env python3
"""Physics Exercise I PDF p.5 Q39–52, printed key and vector formulas."""
import importlib.util, json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('source',R/'scripts/pdf_physics_i_page5_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
assert len(src)==len(bank)==88
assert set(r.PHYSICS_I_PAGE5)==set(range(39,53)) and r.PHYSICS_I_PAGE5_KEY=='DBDBBCCCABBBAD'
for n in range(39,53):
    q,b=src[n-1],bank[n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==5,n
    assert q['correct_answer']==r.PHYSICS_I_PAGE5_KEY[n-39],n
    assert b['a']=='ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.PHYSICS_I_PAGE5[n],n
    assert (b['q'],b['o'])==r.PHYSICS_I_PAGE5[n],n
    assert not q['figures'] and not q['option_figures'] and not b['img'],n
    assert b['optionImages']==[[],[],[],[]],n
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Physics Exercise I p.5 Q39–52, printed keys, formulas and Practice rows')
