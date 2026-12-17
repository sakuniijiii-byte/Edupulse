#!/usr/bin/env python3
"""Printed Alcohols I pp.5–6 Q29–39 and complete p.6 answer key."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/f'scripts/{name}.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
p=module('pdf_alcohols_i_pages5_6_overrides')
keys=''.join(module('pdf_alcohols_i_pages2_3_overrides').ALCOHOLS_I_PRINTED_KEY_ROWS)
assert len(keys)==39 and keys[28:]=='DCDBDBACCAA'
source=json.loads((ROOT/'data/chemistry-alcohols-phenols-and-ethers-ex1.json').read_text())
bank=json.loads((ROOT/'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex1.json').read_text())
assert len(source['questions'])==len(bank['questions'])==39
assert set(p.ALCOHOLS_I_PAGE5)=={29,30,31,34}
assert set(p.ALCOHOLS_I_PAGE6)=={38}
for n in range(29,40):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n
    assert q['page']==b['sourcePage']==(5 if n<=37 else 6),n
    assert q['correct_answer']==keys[n-1] and b['a']=='ABCD'.index(keys[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    assert len(q['options'])==4,n
    repaired=(p.ALCOHOLS_I_PAGE5 if n<=37 else p.ALCOHOLS_I_PAGE6).get(n)
    if repaired: assert (q['question_text'],list(q['options'].values()))==repaired,n
    refs=q['option_figures'] or {}
    prefix='pdf-figures/chemistry-alcohols-phenols-and-ethers-ex1-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
assert source['questions'][28]['option_figures']=={'A':['Q29_fig1.png'],'C':['Q29_fig2.png']}
assert source['questions'][28]['options']['A']==source['questions'][28]['options']['C']==''
assert source['questions'][31]['option_figures']=={label:[f'Q32_fig{i}.png'] for i,label in enumerate('ABCD',1)}
assert source['questions'][33]['figures']==['Q34_fig1.png'] and not source['questions'][33]['option_figures']
assert 'D0208' not in source['questions'][33]['question_text']
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in {'Q29_fig1.png':'3320c71fbd389a826f5d3cb5777bc21952385741c0ef6ae42540f4673edaa96e',
      'Q29_fig2.png':'b84fe47bab0fd1796ccb1bb6f85dc3f7ea7cb1ffa6865fe84d65ff71bc318086',
      'Q34_fig1.png':'d4b16e27f4e1dc2e6bd43fa6f6a1ec95546ebebcfc9e84644603d08757c351df'}.items():
        assert hashlib.sha256(z.read(name)).hexdigest()==digest,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Alcohols I PDF pp.5–6 Q29–39 and complete 39-cell printed key')
