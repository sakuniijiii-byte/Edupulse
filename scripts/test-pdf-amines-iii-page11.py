#!/usr/bin/env python3
"""Amines Exercise III PDF p.11 Q1–8; p.16 printed answer grid."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_iii_page11_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key=''.join(r.AMINES_III_PRINTED_KEY_ROWS)
assert [len(row) for row in r.AMINES_III_PRINTED_KEY_ROWS]==[15,15,9]
assert set(r.AMINES_III_PAGE11)==set(range(1,9))
source=json.loads((ROOT/'data/chemistry-amines-ex3.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex3.json').read_text())
assert len(source['questions'])==len(bank['questions'])==len(key)==39
# The printed grid on PDF p.16 includes all 39 keys; this does not certify
# source text or figures of p.12–16 (future separate page reviews).
for n,(q,b) in enumerate(zip(source['questions'],bank['questions']),1):
    assert q['question_number']==b['no']==n,n
    assert q['correct_answer']==key[n-1],n
    assert b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1],n
for n in range(1,9):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['page']==b['sourcePage']==11,n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_III_PAGE11[n],n
    assert (b['q'],b['o'])==(q['question_text'],list(q['options'].values())),n
    figs=q['figures'] or [];refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex3-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in figs if v not in sum(refs.values(),[])],n
    if n in (6,7):assert not figs and not refs,n
assert source['questions'][0]['figures']==['Q1_fig1.png','Q1_fig2.png']
assert source['questions'][0]['option_figures']=={'C':['Q1_fig2.png']}
assert source['questions'][1]['figures']==[f'Q2_fig{i}.png' for i in range(1,6)]
assert source['questions'][1]['option_figures']=={l:[f'Q2_fig{i}.png'] for i,l in enumerate('ABCD',2)}
for n in (3,4,5):
    q=source['questions'][n-1]
    assert q['figures']==[f'Q{n}_fig1.png'] and not q['option_figures'],n
assert source['questions'][7]['figures']==[f'Q8_fig{i}.png' for i in range(1,5)]
assert source['questions'][7]['option_figures']=={l:[f'Q8_fig{i}.png'] for i,l in enumerate('ABCD',1)}
# Visually checked whole source panels: Q1 amide/Hofmann stem; Q2 all
# four substituted-ring answers; Q3 two reaction rows; Q4 Gabriel reaction;
# Q5 reagent series; Q8 all four complete reaction options, including D's
# lower phthalimide carbonyl and excluding its printed option marker.
checks={
 'Q1_fig1.png':'5fd28425952a08821d3025ee103564217bd53d043edf3ba992dd405f1f6ebb3c',
 'Q1_fig2.png':'5fffa8971d30a95e8b0a91163a1216bcbdcd11f8d5b9606cd64b40dcac663351',
 'Q2_fig1.png':'278b99ec19606bd2b7bba63e88d102fba0c90cdd2037af2fd1b2863c420f0dad',
 'Q2_fig2.png':'5a3fa2d47d2654551ea9944f3b15a88fb72afe73f41dba73c77e0c0abb1072b0',
 'Q2_fig3.png':'1b4fc176d7ad60c8d12efc63b021f80a42a3958e63f3627c0233da3655cb783a',
 'Q2_fig4.png':'4e4b916f034caa129c0ae5a77be09a212aac2ecbf12d05583bbce24259fd26fd',
 'Q2_fig5.png':'a58276ae978fefd93e676dca527f6da5d569a04980f330875e653a01a2bf0544',
 'Q3_fig1.png':'906d7e483f1d4335ffff63782715dbec3ea10fddb52f686a36a75d8f37d8328b',
 'Q4_fig1.png':'d6037955ca902c2fde60f2f31a80e7ac291e1013346ceea9148b9c391e604740',
 'Q5_fig1.png':'b91556cdb821933af578bc3e761c73ff2c4351dba8339636c93a9e5012cee847',
 'Q8_fig1.png':'24c41667d120c9667725667e968048dd6478d4b8f271a89273a682e6dcd99322',
 'Q8_fig2.png':'54089cc9ab3471852bc86f5c2bc5742c0f389f5f67e3206ee8554c89300028ed',
 'Q8_fig3.png':'361748414be33e43b94b7b0ba416fef27627082c0fa8e055f740ef9dd7d208ca',
 'Q8_fig4.png':'ba1598898161a155ddedcd6a33e532e135219a3f47ba4620fc15dffd613b8493'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex3-'+name)).read_bytes()==content,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,706,503)
print('PASS Amines III PDF p.11 Q1–8, all 39 printed keys, and 14 source figure hashes')
