#!/usr/bin/env python3
"""Regression for Amines Exercise II printed PDF p.9 Q19–23 and p.10 key."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_ii_page9_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key='DBDBBADABBABACBABCDACDACABCC'
assert set(r.AMINES_II_PAGE9)==set(range(19,24))
source=json.loads((ROOT/'data/chemistry-amines-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex2.json').read_text())
assert len(source['questions'])==len(bank['questions'])==28
for n in range(19,24):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==9,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_II_PAGE9[n],n
    assert (b['q'],b['o'])==(q['question_text'],list(q['options'].values())),n
    figs=q['figures'] or [];refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in figs if v not in sum(refs.values(),[])],n
    if n in (20,22):assert not figs and not refs,n
q19,q21,q23=(source['questions'][n-1] for n in (19,21,23))
assert q19['figures']==['Q19_fig1.png','Q19_fig2.png']
assert q19['option_figures']=={'B':['Q19_fig1.png'],'C':['Q19_fig2.png']}
assert q21['figures']==[f'Q21_fig{i}.png' for i in range(1,6)]
assert q21['option_figures']=={label:[f'Q21_fig{i}.png'] for i,label in enumerate('ABCD',2)}
assert q23['figures']==[f'Q23_fig{i}.png' for i in range(1,6)]
assert q23['option_figures']=={label:[f'Q23_fig{i}.png'] for i,label in enumerate('ABCD',2)}
# All twelve source-page crops inspected: Q19 complete benzene/aniline reagent
# options, Q21 complete reaction plus four products, Q23 reaction + four products.
checks={
 'Q19_fig1.png':'8c7dce8ec8539061f20a000bcacd6929e434803f52469ec352f08f7e51945a75',
 'Q19_fig2.png':'90aee06edc1f397126dd2d889f23a466a35dfdaa9d9edbca6432b73a9f75e0d4',
 'Q21_fig1.png':'07b65668e909cda8868367f552d050b600fa0afb12d2b7860c54d4d301de191d',
 'Q21_fig2.png':'b53f7da659cc4bd8a36dd433fe24a8bfa58505225b3e515345ab557ebaf3e86d',
 'Q21_fig3.png':'0abbb0da1c2dd6367c4260976a66546d2a202d489b0a0664b0adc92c65d199d2',
 'Q21_fig4.png':'0cefa5f1d82cf8d52be7a1f21ffab12c6cb92c8c29954c550d04c924571ce126',
 'Q21_fig5.png':'78798acc398e8658e4758ae72570f09bca14807d661c6879cafadeeabbec1d95',
 'Q23_fig1.png':'3938009bae797017f42cafbe7b51b436d2be376ba680048bb739739304c835b2',
 'Q23_fig2.png':'398e4318552b53d0d3518ae32ee9de292ab6d10002c191feba77b6b90534e59d',
 'Q23_fig3.png':'f7e17eed0262b4d924e145855db205f79609da6364ee663834fc49326cf844a7',
 'Q23_fig4.png':'caa64f31507a3b857698948fe8fc8d9665267043bec61d51df4b4cb4db04e4c0',
 'Q23_fig5.png':'0f3f0c412b2162b1c2ec11c71d4b63af210d346b65323521149f1ce37b60b4a3'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex2-'+name)).read_bytes()==content,name
manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (manifest['questions'],manifest['figures'],manifest['figures_assigned_to_answer_choices'])==(2642,721,541)
print('PASS Amines II PDF p.9 Q19–23 and key, all Q19/Q21/Q23 crops')
