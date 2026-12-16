#!/usr/bin/env python3
"""Amines Exercise III PDF p.12 Q9–16, p.16 key and figure bytes."""
import hashlib, importlib.util, json, zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,R/f'scripts/{name}.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
page=load('pdf_amines_iii_page12_overrides')
key=''.join(load('pdf_amines_iii_page11_overrides').AMINES_III_PRINTED_KEY_ROWS)
src=json.loads((R/'data/chemistry-amines-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex3.json').read_text())['questions']
assert set(page.AMINES_III_PAGE12)==set(range(9,17))
for n in range(9,17):
    q,b=src[n-1],bank[n-1];refs=q['option_figures'] or {};figs=q['figures'] or []
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==12,n
    assert q['correct_answer']==key[n-1] and b['acceptedCorrect']==['ABCD'.index(key[n-1])],n
    assert (q['question_text'],list(q['options'].values()))==page.AMINES_III_PAGE12[n],n
    assert (b['q'],b['o'])==page.AMINES_III_PAGE12[n],n
    pre='pdf-figures/chemistry-amines-ex3-'
    assert b['optionImages']==[[pre+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[pre+v for v in figs if v not in sum(refs.values(),[])],n
    if n not in (12,14,15): assert not figs and not refs,n
for n in (12,14,15):
    q=src[n-1]
    assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,5)]
    assert q['option_figures']=={c:[f'Q{n}_fig{i}.png'] for i,c in enumerate('ABCD',1)}
# Q12 four complete source-labelled reactions; Q14 three sulfonamides +
# printed 'All of these'; Q15 four full arylsulfonyl structures and substituents.
checks={
'Q12_fig1.png':'0a9dfbdb77c9d627a34c4ea2681aeebd09714692774fad858431f353ed438bad',
'Q12_fig2.png':'e8f024ea1bff8d2b18bcdc72beba6978ce8e6c3bdcead88c696b9b4ff8db01f5',
'Q12_fig3.png':'b05ddf750f0d256b648b8aa46a7af0139efd2f7a26b259afae73aae014b6d396',
'Q12_fig4.png':'f5f2b831151ff84b89685a3e35eb67623f42fb8cabb1b667bc96ac9d3a0c89b9',
'Q14_fig1.png':'97412fc74371ecb11be1a3b3cf5839955ee03b0211e936d9bce110e74f1612f6',
'Q14_fig2.png':'55e7639500ad0b8dbe456700d1b4635a6339451b0375fad71ec7306c9952ca04',
'Q14_fig3.png':'0ae74dc4c9b5d15083fc9c16bfa98961bd03330f67f857ad7f4f43a199293944',
'Q14_fig4.png':'15ecefff00a7392104eaeca1d824a0751ccc9c74fbb654a46811319f83673c38',
'Q15_fig1.png':'117f8a5417715c4099956d7d398610d91f1425067c4561c7991a4b8dca0cab84',
'Q15_fig2.png':'781672069e3f9077f643e33d9afdf4582b415103718c444fc2d12f3806595804',
'Q15_fig3.png':'211434cd64a1b62304dce4512a1d7827ec0f1fad486c250b7d0b5c7dc95e07ff',
'Q15_fig4.png':'ce5f63d27a0baba3f6361a602172cad8a20f72d503bd8f9be2f591f11b235260'}
with zipfile.ZipFile(R/'images/chemistry-amines-ex3-figures.zip') as z:
 for name,digest in checks.items():
    content=z.read(name);assert hashlib.sha256(content).hexdigest()==digest,name
    assert (R/'images/pdf-figures'/('chemistry-amines-ex3-'+name)).read_bytes()==content,name
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,717,532)
print('PASS Amines III p.12 Q9–16 printed key, texts, option placements and 12 figure hashes')
