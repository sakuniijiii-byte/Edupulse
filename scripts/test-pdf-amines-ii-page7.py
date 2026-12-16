#!/usr/bin/env python3
"""Amines II p.7 Q8–13, complete printed molecules and reaction choices."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_ii_page7_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key='DBDBBADABBABACBABCDACDACABCC'
assert set(r.AMINES_II_PAGE7)==set(range(8,14))
source=json.loads((ROOT/'data/chemistry-amines-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex2.json').read_text())
assert len(source['questions'])==len(bank['questions'])==28
for n in range(8,14):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==7,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_II_PAGE7[n],n
    assert (b['q'],b['o'])==(q['question_text'],list(q['options'].values())),n
    refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
    if n in (8,13):assert not q['figures'] and not refs,n
for n in (9,10,11,12):
    q=source['questions'][n-1];first=1 if n==9 else 0
    assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,first+5)],n
    assert q['option_figures']=={k:[f'Q{n}_fig{i+first}.png'] for i,k in enumerate('ABCD',1)},n
# Q9: phthalic acid + NH3 is the stem, followed by phthalamic acid,
# phthalimide (both C=O shown), anthranilic acid, o-phenylenediamine.
# Q10: four independent complete electrophilic/substitution reaction rows.
# Q11: upper ethyl on tertiary amine is preserved; Q12 four complete rings.
checks={
 'Q9_fig1.png':'5cdee229c83a9800145bb6b5f361a710e23ee17907af62597e41c50aa8f1a982',
 'Q9_fig2.png':'15b97888de4fb0434861d4df523b4d48abc8ee17ea71ce10d5f274e50307789e',
 'Q9_fig3.png':'e2ade83473334fa4b5c3fe32573beeae53201ff71934e4f7a8ff80b02e9e49a5',
 'Q9_fig4.png':'ab195a76007a9a475b5e166f98463f4d6cec073413ec3f27f968d4dbe1f998ba',
 'Q9_fig5.png':'86d917968f7ec0927ff84073d885228ba60cb7850b7f2f42fafee83ab0416ddb',
 'Q10_fig1.png':'d72b37ae8ff584d6c580cc95c2e4e7ee4ae5ebb233de9f21a69427dc36be7e8d',
 'Q10_fig2.png':'931922105cbb5b0e2f89b7897d7eedbdbb38580a12ece2ebe34bcddf6feab187',
 'Q10_fig3.png':'14f7fc2f1b425671fb7853ca071e62fff6dbc988ab27a0db636e476853e15ded',
 'Q10_fig4.png':'48d57816bf44356beeaef0b086705e327bce860cbce409e1b0724351b0d26081',
 'Q11_fig1.png':'bcab6fa7737676c673abf589305ded8b2b21b7dd60804c9189d45ac444c02f40',
 'Q11_fig2.png':'eb5af75a518308dac7b23b05c20d3e7b9cde6b5c196ba083d34b6da2cdb6cdb3',
 'Q11_fig3.png':'1ebaf4fe361a5c0a3a37f89afad89c5844a9ccfb164da2cb8e7eeaaae49c991e',
 'Q11_fig4.png':'62fa9ccfd1de9e64326d32663fcbe6ceb2bba1a6fd18106878a250f99726e139',
 'Q12_fig1.png':'b7f94777ee8938c16e13a5c62199c7a5e965e6000455ea4723ed456cece57c4d',
 'Q12_fig2.png':'01b66849807415ee6d4cab65358255fe362fccf0f43a9e2d42133c7cb4b1cbc2',
 'Q12_fig3.png':'7324fd5d81a310cd775b931548bd4ac224b5db9203d569600887cf1d891eb07f',
 'Q12_fig4.png':'aceb59b7d6d50d192d01492c0a0929bfa56db6181f55ba5978e4dafc433aa666'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex2-'+name)).read_bytes()==content,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,720,520)
print('PASS Amines II PDF p.7 Q8–13, p.10 printed key and Q9–12 complete figures')
