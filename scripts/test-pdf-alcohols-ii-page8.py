#!/usr/bin/env python3
"""Alcohols II PDF p.8 Q8–12, p.10 printed key, complete peroxide choices."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('page8',ROOT/'scripts/pdf_alcohols_ii_page8_overrides.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
spec=importlib.util.spec_from_file_location('keys',ROOT/'scripts/pdf_alcohols_ii_page7_overrides.py')
k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
key=''.join(k.ALCOHOLS_II_PRINTED_KEY_ROWS)
assert key[7:12]=='BCABD'
source=json.loads((ROOT/'data/chemistry-alcohols-phenols-and-ethers-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex2.json').read_text())
assert source['document_metadata']['total_figures_cropped']==29
for n in range(8,13):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==8,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1]
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    if n in p.ALCOHOLS_II_PAGE8:assert (q['question_text'],list(q['options'].values()))==p.ALCOHOLS_II_PAGE8[n],n
    refs=q['option_figures'] or {}
    prefix='pdf-figures/chemistry-alcohols-phenols-and-ethers-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
assert source['questions'][7]['figures']==[f'Q8_fig{i}.png' for i in range(1,6)]
assert source['questions'][7]['option_figures']=={label:[f'Q8_fig{i}.png'] for i,label in enumerate('ABCD',2)}
assert source['questions'][10]['option_figures']=={label:[f'Q11_fig{i}.png'] for i,label in enumerate('ABCD',1)}
assert source['questions'][11]['option_figures']=={'B':['Q12_fig1.png']}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as arc:
    for name,digest in {
        'Q8_fig1.png':'339498f0e08a30030204fef7601b2aa6b1c14c70dc8272ef31528c924ef2c379',
        'Q8_fig2.png':'d9d58a4b155cee1dde8832efa0eacc98eb8d859715c4e6f0548e10b01772a952',
        'Q8_fig3.png':'0a0d5e6446e0f4d8c8f9fffe96c2deccd5675962722d587fa8b85061e0e83ffc',
        'Q8_fig4.png':'b653624c2fb3c031bd18f42dfc7b00df0503eabe9bf437da269a5d026b08bd3b',
        'Q8_fig5.png':'5958536dd3e417d66b85d05d33b9d67cc0527b960cdd0358303b2e3ae02f7221',
    }.items():assert hashlib.sha256(arc.read(name)).hexdigest()==digest,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,733,547)
print('PASS Alcohols II p.8 Q8–12, printed key and five complete peroxide/reaction crops')
