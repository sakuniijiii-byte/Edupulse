#!/usr/bin/env python3
"""Alcohols II PDF pp.9–10 Q13–19 and complete printed p.10 grid."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/f'scripts/{name}.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
p=load('pdf_alcohols_ii_pages9_10_overrides')
key=''.join(load('pdf_alcohols_ii_page7_overrides').ALCOHOLS_II_PRINTED_KEY_ROWS)
assert key=='BBCABDDBCABDBBBDBAC' and key[12:]=='BBBDBAC'
assert set(p.ALCOHOLS_II_PAGE9)=={14,16} and set(p.ALCOHOLS_II_PAGE10)=={17,18,19}
source=json.loads((ROOT/'data/chemistry-alcohols-phenols-and-ethers-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex2.json').read_text())
assert source['document_metadata']['total_figures_cropped']==29
for n in range(13,20):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==(9 if n<=16 else 10),n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1]
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    assert len(q['options'])==4
    repair=(p.ALCOHOLS_II_PAGE9 if n<=16 else p.ALCOHOLS_II_PAGE10).get(n)
    if repair: assert (q['question_text'],list(q['options'].values()))==repair,n
    refs=q['option_figures'] or {}
    prefix='pdf-figures/chemistry-alcohols-phenols-and-ethers-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
assert source['questions'][14]['figures']==[f'Q15_fig{i}.png' for i in range(1,6)]
assert not source['questions'][15]['figures'] and not source['questions'][15]['option_figures']
for n,first in ((17,2),(18,1)):
    q=source['questions'][n-1]
    assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,first+4)]
    assert q['option_figures']=={label:[f'Q{n}_fig{i}.png'] for i,label in enumerate('ABCD',first)}
    assert all(not value for value in q['options'].values())
assert r'\mathrm{CHCl_3}' in source['questions'][13]['question_text']
assert r'\mathrm{KMnO_4+KOH/H_3O^+}' in source['questions'][18]['question_text']
hashes={
 'Q17_fig1.png':'263b9b7017c876e1bc55c61d51efb2c992d6f5ddd7710ba0d96f80bc6c51fd5e',
 'Q17_fig2.png':'25fb4c2ab7e0cccd63afb99f5a64bb9da1854a5ea824e471e485907c8bb6628d',
 'Q17_fig3.png':'3462fa676469a57d50c417ebbcdda89f16bef67e9941a6948f2b3b83b2a79e05',
 'Q17_fig4.png':'e0bfea0a7eb039b7cf7ac940cf573a4d4b05243939d70def88fb66520ed14d5e',
 'Q17_fig5.png':'d9b7cb3812dbc1b1974740c9690ca46a87601cb326277b9f6e6cef0d66ab6f1b',
 'Q18_fig1.png':'24b6ba19cf7f2851d55d492fc9f155486969b374479f4ce80bddaff1d4dca632',
 'Q18_fig2.png':'f7e42795cf3588fdcb0fe412e754d5f7d8a9f059cce7dfab652d5311297a36d6',
 'Q18_fig3.png':'e7275ba2a556da8039153a767c8d60b0a9ed1f769c31541612f5fc2524e5accb',
 'Q18_fig4.png':'27826ce5bcf9c22149f25e26122efcdd713a2d52438f5dae1fa91f8140e1d915',
}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as archive:
    for name,digest in hashes.items():assert hashlib.sha256(archive.read(name)).hexdigest()==digest,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,717,533)
print('PASS Alcohols II pp.9–10 Q13–19 and complete 19-cell printed key, Q17/Q18 source crops')
