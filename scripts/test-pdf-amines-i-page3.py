#!/usr/bin/env python3
"""PDF Amines Ex I p.3 Q13–23: printed key, text and complete answer art."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed', ROOT/'scripts/pdf_amines_i_page3_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key='DBCCCCCCCCBBBBCCDCDDCDDCAABABCCCBAAA'
source=json.loads((ROOT/'data/chemistry-amines-ex1.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex1.json').read_text())
assert len(source['questions'])==len(bank['questions'])==36
assert set(r.AMINES_I_PAGE3)==set(range(13,24))
for n in range(13,24):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==3,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_I_PAGE3[n],n
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    refs=q['option_figures'] or {}
    prefix='pdf-figures/chemistry-amines-ex1-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
    if n not in (17,18):assert not q['figures'] and not refs,n
q17=source['questions'][16];q18=source['questions'][17]
assert q17['figures']==[f'Q17_fig{i}.png' for i in range(1,5)]
assert q17['option_figures']=={k:[f'Q17_fig{i}.png'] for i,k in enumerate('ABCD',1)}
assert q18['figures']==[f'Q18_fig{i}.png' for i in range(1,4)]
assert q18['option_figures']=={k:[f'Q18_fig{i}.png'] for i,k in enumerate('BCD',1)}
# Source-reviewed molecules: Q17 aniline / p-toluidine / p-nitroaniline /
# benzylamine; Q18 ethylamine (text) / aniline / secondary N-phenylamine /
# cyclohexadienylamine. Fixes contamination of adjacent answer rows in Q17.
checks={
 'Q17_fig1.png':'e22b2e76f40eaedd88d505f09a8461387426088ec04dc0e87c8006be28ae67f2',
 'Q17_fig2.png':'fd62087dab559df9b15422861661a4d2a7afb1c18d84c00891ae91003728a3b9',
 'Q17_fig3.png':'de9695070d00025cff74b6cbf2a5fd053c5a49f440d01920c5adbc726bd65159',
 'Q17_fig4.png':'6bed53c60375d6205d20f0ce029a27e7d9cc32237e8b0bad140ec199ee6d2b84',
 'Q18_fig1.png':'426200b359dc25c0efd561acad9d15147c00809f17d29a43376d6498a2f25e58',
 'Q18_fig2.png':'f431b54f84464823661428796dc4d5139490341b46cbb887de4a1abfeee7108c',
 'Q18_fig3.png':'75a6922cfdb9af7e94a87e6deaf22d259efba3b788031b7d1c358562cfb19094',
}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex1-'+name)).read_bytes()==content,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,707,511)
print('PASS Amines I PDF p.3 Q13–23 and p.5 printed grid; Q17/Q18 complete choice diagrams')
