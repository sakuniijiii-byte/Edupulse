#!/usr/bin/env python3
"""Printed Alcohols I p.4 Q21–28, source/Practice and source-cropped structures."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('page4',ROOT/'scripts/pdf_alcohols_i_page4_overrides.py')
page4=importlib.util.module_from_spec(spec);spec.loader.exec_module(page4)
source=json.loads((ROOT/'data/chemistry-alcohols-phenols-and-ethers-ex1.json').read_text())
bank=json.loads((ROOT/'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex1.json').read_text())
keys=''.join(__import__('runpy').run_path(str(ROOT/'scripts/pdf_alcohols_i_pages2_3_overrides.py'))['ALCOHOLS_I_PRINTED_KEY_ROWS'])
assert keys[20:28]=='BCDBDBAB'
assert set(page4.ALCOHOLS_I_PAGE4)=={21,26,27}
assert set(page4.ALCOHOLS_I_PAGE4_PANELS)=={21,27}
assert source['document_metadata']['total_figures_cropped']==20
for n in range(21,29):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==4
    assert q['correct_answer']==keys[n-1] and b['a']=='ABCD'.index(keys[n-1])+1
    assert b['acceptedCorrect']==[b['a']-1]
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()) and len(q['options'])==4
    if n in page4.ALCOHOLS_I_PAGE4:
        assert (q['question_text'],list(q['options'].values()))==page4.ALCOHOLS_I_PAGE4[n]
    prefix='pdf-figures/chemistry-alcohols-phenols-and-ethers-ex1-'
    refs=q['option_figures'] or {}
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD']
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])]
    if n not in (21,27): assert not q['figures'] and not refs
assert source['questions'][20]['figures']==['Q21_fig1.png'] and not source['questions'][20]['option_figures']
assert source['questions'][26]['figures']==[f'Q27_fig{i}.png' for i in range(1,5)]
assert source['questions'][26]['option_figures']=={label:[f'Q27_fig{i}.png'] for i,label in enumerate('ABCD',1)}
digests={'Q21_fig1.png':'41e6bb0b1e5f4e3b8db629e7596842c369fffd8ce1b84ba6d04e62703d098aa1',
 'Q27_fig1.png':'8219a06086e5788d6780c4137a95c2c463bedbb000a2080b29453ace657dd3b8',
 'Q27_fig2.png':'357d5a74cb9c614ad72d30faf2e8565603c55fb8549433869d0c9089647da467',
 'Q27_fig3.png':'c2b84f98f234722e2bf467dd76aa4695d2b4b5cbb0756be8ab687698dbcd7cdc',
 'Q27_fig4.png':'b0b435c863e59c5822c14f93a70d48b4a32605a13254f095f6122ebb2b7f90ed'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in digests.items():
        assert hashlib.sha256(z.read(name)).hexdigest()==digest,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,509)
print('PASS Alcohols I PDF p.4 Q21–28, p.6 printed key, intact Kolbe reaction and four phenol pairs')
