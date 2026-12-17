#!/usr/bin/env python3
"""Amines Exercise II p.10 Q24–28, complete printed grid and art."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_ii_page10_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key='DBDBBADABBABACBABCDACDACABCC'
assert len(key)==28 and set(r.AMINES_II_PAGE10)==set(range(24,29))
source=json.loads((ROOT/'data/chemistry-amines-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex2.json').read_text())
assert len(source['questions'])==len(bank['questions'])==28
# All 28 answer cells appear together on this source page. This checks keys,
# not source fidelity of Q1–23 (which their page-specific tests cover).
for n,(q,b) in enumerate(zip(source['questions'],bank['questions']),1):
    assert q['question_number']==b['no']==n,n
    assert q['correct_answer']==key[n-1],n
    assert b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1],n
for n in range(24,29):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['page']==b['sourcePage']==10,n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_II_PAGE10[n],n
    assert (b['q'],b['o'])==(q['question_text'],list(q['options'].values())),n
    imgs=q['figures'] or [];refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in imgs if v not in sum(refs.values(),[])],n
    if n==28:assert not imgs and not refs,n
for n,labels,total,start in [(24,'CD',2,1),(25,'ABCD',5,2),(26,'ABCD',4,1),(27,'ABCD',5,2)]:
    q=source['questions'][n-1]
    assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,total+1)]
    assert q['option_figures']=={label:[f'Q{n}_fig{i}.png'] for i,label in enumerate(labels,start)}
# Each figure byte was compared to the printed p.10 panel; choice diagrams
# exclude all answer-number markers and contain whole rings/arrow reagents.
checks={
 'Q24_fig1.png':'4ec6c15c32526839495f087a411c44739ddb45d01115f68210a29139e858fd7f',
 'Q24_fig2.png':'5fde495791dadff94af51ae54d6a7b0ea925c53515359f9cd0a87f4f37715d7f',
 'Q25_fig1.png':'681ab83cfb41553c8590e42a3e5de2e73169969ba638f20d5adae309aa961a8b',
 'Q25_fig2.png':'0ecf4f8f6fa5c0fcafddaa4871d1a08902860711860b5a21e12f1a7f462c5bd1',
 'Q25_fig3.png':'9644b9fe5b85f460324df33c49251a0d30810e3de3a37b9209f33c1ec6c2067e',
 'Q25_fig4.png':'465ba4af687a204671564a2514aee828541ad07e9c95bb51b5d11aa2f64ebe04',
 'Q25_fig5.png':'403905e27619e96703dfd238a606ba86943c4d05ac9309688185c4fd3cc5dd74',
 'Q26_fig1.png':'c84ce9facbd972ad2a31e94c3f3a48d68e84b8e65a21702e58c10af2439a23ee',
 'Q26_fig2.png':'7da5df1f55ea51a4bf1a6ec729068e76ee3487a4a661e23da04fed8df1532029',
 'Q26_fig3.png':'85e85ff4d5ed8a7dd3eec646c7dbf6d1353c650edb64a297451661a1fce4e446',
 'Q26_fig4.png':'15aa19fce732e41b34d4b2e24e205025cfb911c16a4d2bf374f72fc314387944',
 'Q27_fig1.png':'4cb202ee92eae3d3db92374975d64c87c9a395bcb01d6089d63423b8cb6f7546',
 'Q27_fig2.png':'aad5783d05194f28c594c3117ff81365f15fb4ff9a16d48e970f2e9bfcc222d5',
 'Q27_fig3.png':'d2615fff8ac3cd08eef7a95f1809c8297d72353c247b06f0ed32fc41a72d7676',
 'Q27_fig4.png':'fe0530c9bfa12f8a65bcfa9d1f7f59bc642478aac14ea8f8816b9b8c12d4b5ac',
 'Q27_fig5.png':'686e0ec7961a034350a08288da764aa534bb2b51ffe298d38293f9b0de733304'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex2-'+name)).read_bytes()==content,name
manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (manifest['questions'],manifest['figures'],manifest['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS Amines II PDF p.10 Q24–28, all 28 printed keys, and 16 figure hashes')
