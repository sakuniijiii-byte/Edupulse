#!/usr/bin/env python3
"""Physics Exercise I PDF p.8 Q80–88 and the COMPLETE 88-cell printed grid."""
import hashlib, importlib.util, json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('source',R/'scripts/pdf_physics_i_page8_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
# Numeric answer rows transcribed directly from the printed table on p.8.
printed=('221322231144434','124342233123412','244132314242233',
         '312221432332112','442433144334421','4211312122433')
key=''.join('ABCD'[int(c)-1] for c in ''.join(printed))
assert [len(row) for row in printed]==[15,15,15,15,15,13]
assert len(src)==len(bank)==len(key)==88 and r.PHYSICS_I_PAGE8_KEY==key[79:]
for n,(q,b) in enumerate(zip(src,bank),1):
    assert q['question_number']==b['no']==n and q['correct_answer']==key[n-1],n
    assert b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1],n
# P.8's nine unchanged/corrected rows: static source-checked stem/A–D digests.
checks={
 80:'e90924e1f97b2dc202b98a3c93cb5564009f7152ce1ed514254ef1f55d4c1208',
 81:'12593027ff864272717b8ecb995d8ebaac64498aa8c772f014e704ee9adeffa4',
 82:'fc8f0566f745834c6ef7c8052e3a8e487da98d61489bf843092179e254bdfb40',
 83:'265fd1fe610a61080b230c6f61df3465608f149d9666d233a23f1477290ee0e6',
 84:'504cfb256a47859bd6790d643a1674ba00d3b5c1608122f99333db0db3234a1a',
 85:'85fffa06f68b56b3a704f2358725a233775339186b942b850861adc4a8371437',
 86:'3e67c44cd37bd6c522d82ab16bec86936151f827293c8a830b070513839d07e3',
 87:'ca781083698b6a6bcb96af0e50da01c0b9f099367793d9c8fafea3f8ef224010',
 88:'9a2969f69107529735440ad614c094b3b8a4e7ed6eab41d27c3c87283d75a64f',
}
assert set(checks)==set(range(80,89))
for n,digest in checks.items():
    q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
    assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
    assert q['page']==b['sourcePage']==8 and [b['q'],*b['o']]==text,n
    assert not q['figures'] and not q['option_figures'] and not b['img'],n
    assert b['optionImages']==[[],[],[],[]],n
assert src[86]['question_text']==r.PHYSICS_I_Q87_STEM
assert src[85]['options']['D']==r'$(A^2+B^2+AB)^{1/2}$'
assert src[87]['options']['D']==r'$\vec B\cdot\vec C$'  # publisher's scalar choice
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,707,511)
print('PASS Physics Exercise I p.8 Q80–88 and all 88 printed answer-key cells')
