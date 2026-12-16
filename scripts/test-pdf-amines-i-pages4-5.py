#!/usr/bin/env python3
"""Amines Exercise I PDF pp.4–5, complete choice cards and printed grid."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_i_page4_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key='DBCCCCCCCCBBBBCCDCDDCDDCAABABCCCBAAA'
assert set(r.AMINES_I_PAGE4)==set(range(24,36))
source=json.loads((ROOT/'data/chemistry-amines-ex1.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex1.json').read_text())
assert len(source['questions'])==len(bank['questions'])==36
for n in range(24,37):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==(4 if n<36 else 5),n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    if n<36:assert (q['question_text'],list(q['options'].values()))==r.AMINES_I_PAGE4[n],n
    assert b['q']==q['question_text'] and b['o']==list(q['options'].values()),n
    refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex1-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
    if n not in (26,29):assert not q['figures'] and not refs,n
q26=source['questions'][25];q29=source['questions'][28]
assert q26['figures']==['Q26_fig1.png'] and q26['option_figures'] is None
assert q29['figures']==[f'Q29_fig{i}.png' for i in range(1,4)]
assert q29['option_figures']=={k:[f'Q29_fig{i}.png'] for i,k in enumerate('ABC',1)}
assert q29['options']['D']=='None'
# Crops checked against p.4: Q26 retains both complete reaction rows;
# Q29 A/B/C each retains BOTH vertical methyl groups, including C's old cut-off.
checks={'Q26_fig1.png':'502f3de747148afa82d9064288bb3c85768f4efc392ff6b9c3b62bf0ab34c66a',
        'Q29_fig1.png':'bd1053cab45a9298947f544c46345f435c63711d83f35ca8a3fa2f5eeb75df4c',
        'Q29_fig2.png':'c7adaec9d409c8d95e7fc3bc7526ece1d448323cde0c9215ae8391dc3b3773b7',
        'Q29_fig3.png':'f7a4b2d32437c4ec02b017af3bafd1b08cab27e7299f7c9c386ddf3c3d5510dc'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex1-'+name)).read_bytes()==content,name
assert 'Phenyl isocyanide' in source['questions'][35]['options']['A']
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,733,547)
print('PASS Amines I PDF pp.4–5 Q24–36 and all 36 printed grid cells')
