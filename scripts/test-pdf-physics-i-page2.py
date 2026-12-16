#!/usr/bin/env python3
"""PDF source/Practice/printed key review: Physics Exercise I p.2 Q1–11."""
import hashlib, importlib.util, json, zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('source',R/'scripts/pdf_physics_i_page2_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
assert len(src)==len(bank)==88
assert set(r.PHYSICS_I_PAGE2)==set(range(1,12)) and r.PHYSICS_I_PAGE2_KEY=='BBACBBBCAAD'
for n in range(1,12):
    q,b=src[n-1],bank[n-1];figs=q['figures'] or [];refs=q['option_figures'] or {}
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==2,n
    assert q['correct_answer']==r.PHYSICS_I_PAGE2_KEY[n-1],n
    assert b['a']=='ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.PHYSICS_I_PAGE2[n],n
    assert (b['q'],b['o'])==r.PHYSICS_I_PAGE2[n],n
    expected=[f'Q{n}_fig1.png'] if n in (5,7) else []
    assert figs==expected and not refs,n
    assert b['img']==['pdf-figures/physics-basic-mathematics-and-vectors-ex1-'+f for f in figs],n
    assert b['optionImages']==[[],[],[],[]],n
hashes={'Q5_fig1.png':'557058d8e8d4ddedf88a97e96ae35ab5b35209241cb27f07045a7d9506bd61e3',
        'Q7_fig1.png':'9bdea4998879512e7b3c8a84b644226caa00dc5b7eb1ca8f34fb5b91c44e3f47'}
with zipfile.ZipFile(R/'images/physics-basic-mathematics-and-vectors-ex1-figures.zip') as z:
    for name,digest in hashes.items():
        raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==digest,name
        assert (R/'images/pdf-figures'/('physics-basic-mathematics-and-vectors-ex1-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,715,520)
print('PASS Physics Exercise I p.2 Q1–11, printed keys, complete graph axes and Practice placements')
