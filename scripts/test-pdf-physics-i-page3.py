#!/usr/bin/env python3
"""Printed Physics Exercise I PDF p.3 Q12–22, key, machines and vectors."""
import hashlib, importlib.util, json, zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('source',R/'scripts/pdf_physics_i_page3_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
assert len(src)==len(bank)==88
assert set(r.PHYSICS_I_PAGE3)==set(range(12,23)) and r.PHYSICS_I_PAGE3_KEY=='DDCDABDCDBB'
for n in range(12,23):
    q,b=src[n-1],bank[n-1];figs=q['figures'] or [];refs=q['option_figures'] or {}
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==3,n
    assert q['correct_answer']==r.PHYSICS_I_PAGE3_KEY[n-12],n
    assert b['a']=='ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.PHYSICS_I_PAGE3[n],n
    assert (b['q'],b['o'])==r.PHYSICS_I_PAGE3[n],n
    expected=[f'Q{n}_fig1.png'] if n in (14,22) else []
    assert figs==expected and not refs,n
    assert b['img']==['pdf-figures/physics-basic-mathematics-and-vectors-ex1-'+f for f in figs],n
    assert b['optionImages']==[[],[],[],[]],n
hashes={'Q14_fig1.png':'31db169bb835526db096046658d0a518bba0eb6fb1fcb1327159e688432318bb',
        'Q22_fig1.png':'e06a3fbb06c250b7b2d18df5c1fe1807b9601914ed6f69588eec5b6b6b627b54'}
with zipfile.ZipFile(R/'images/physics-basic-mathematics-and-vectors-ex1-figures.zip') as z:
    for name,digest in hashes.items():
        raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==digest,name
        assert (R/'images/pdf-figures'/('physics-basic-mathematics-and-vectors-ex1-'+name)).read_bytes()==raw,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,715,517)
print('PASS Physics Exercise I p.3 Q12–22, printed answers, function machine and vector image bytes')
