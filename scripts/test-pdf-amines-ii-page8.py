#!/usr/bin/env python3
"""Amines Exercise II PDF p.8 Q14–18, printed key and figure placement."""
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reviewed',ROOT/'scripts/pdf_amines_ii_page8_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
key='DBDBBADABBABACBABCDACDACABCC'
assert set(r.AMINES_II_PAGE8)==set(range(14,19))
source=json.loads((ROOT/'data/chemistry-amines-ex2.json').read_text())
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex2.json').read_text())
assert len(source['questions'])==len(bank['questions'])==28
for n in range(14,19):
    q,b=source['questions'][n-1],bank['questions'][n-1]
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==8,n
    assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
    assert b['acceptedCorrect']==[b['a']-1],n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_II_PAGE8[n],n
    assert (b['q'],b['o'])==(q['question_text'],list(q['options'].values())),n
    refs=q['option_figures'] or {};prefix='pdf-figures/chemistry-amines-ex2-'
    assert b['optionImages']==[[prefix+v for v in refs.get(label,[])] for label in 'ABCD'],n
    assert b['img']==[prefix+v for v in q['figures'] or [] if v not in sum(refs.values(),[])],n
    if n==17:assert not q['figures'] and not refs,n
for n in (14,16):
    q=source['questions'][n-1]
    assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,5)]
    assert q['option_figures']=={k:[f'Q{n}_fig{i}.png'] for i,k in enumerate('ABCD',1)}
q15=source['questions'][14];q18=source['questions'][17]
assert q15['figures']==['Q15_fig1.png'] and not q15['option_figures']
assert q18['figures']==[f'Q18_fig{i}.png' for i in range(1,6)]
assert q18['option_figures']=={k:[f'Q18_fig{i}.png'] for i,k in enumerate('ABCD',2)}
# Source-checked: Q14 D's second ethyl terminus; Q15 complete
# tribromoaniline/diazonium/tribromobenzene sequence; Q16 four molecule pairs;
# Q18 benzyl cyanide reaction + four *complete* product structures.
checks={
 'Q14_fig1.png':'926ecf8d0c38beaa82200a8d49bcf515dbac4c32d0ebd948cd07c4d1562ba210',
 'Q14_fig2.png':'728ef2c91355aaaf66519934cdda303956e0a9d951c8c176ac4454867e711014',
 'Q14_fig3.png':'19869615cb4613111a7cdd55aaa198f03e419cea98b78c0a4fb9eda39da15d78',
 'Q14_fig4.png':'49a5842bb39b137f38bfe4d02b96e1f5f5bb32b867e9a58a6e0c10c617497b06',
 'Q15_fig1.png':'eb3c5a11bfbad7de83a2594e7bcdfe8d10eb211a1b6e0795ab30e2c6d8416071',
 'Q16_fig1.png':'36714513379e5a00fbe0d6857e53a63ab184e00b78bfb6f80ebe88431ee00673',
 'Q16_fig2.png':'fa60e5dda86e9d626450429b30e38f7d3e60235a33f4074dadd632131690f8f5',
 'Q16_fig3.png':'5e5b436d92e8b9cec9d054d9b1d7528b7168dd2b672fc87854a60f71122ddf6d',
 'Q16_fig4.png':'581fd80823e2fa3362e9b14dc0bfb82f5ff7b601d38b2c2abb8c3b370271bab8',
 'Q18_fig1.png':'4c46f871eeb541ffcf2c9e26eb0ed3a27d1f31728e981af7c9b3bec12f84f9ad',
 'Q18_fig2.png':'97f3a3a1659fccd345a0362265149570dcb29a3efb78e500ab290af7eff2b979',
 'Q18_fig3.png':'dc56ea6133873793094b0c768d16e794676f1471e9194301964e40dec3efaa2c',
 'Q18_fig4.png':'a49a5f7c908ccea1ac7fa092cc8ee899b6778070dcd20e114fa38fe2e70ea935',
 'Q18_fig5.png':'445699a110fd773ad57ca821a2eb2accab83ca6178d48d44e29052ad1dd4cf03'}
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        content=z.read(name)
        assert hashlib.sha256(content).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex2-'+name)).read_bytes()==content,name
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,716,517)
print('PASS Amines II PDF p.8 Q14–18 and printed key, Q14/Q15/Q16/Q18 figures')
