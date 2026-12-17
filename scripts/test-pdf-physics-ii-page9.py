#!/usr/bin/env python3
"""Physics Exercise II PDF p.9 Q1–6, diagram and complete printed grid."""
import hashlib,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex2.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex2.json').read_text())['questions']
# All six stems and A–D choices already agree with the source; these fixed
# digests guard the actual reviewed text rather than declaring generic QA.
checks={
 1:'5c8ee89c4042eecf750314f9ce5d36cd948294ee7ed41e81d43bf1ffdc5de1c7',
 2:'bc452d8da62c5d94eb69eb4a107151e535b8a26698cda1a4d7668580220e9d78',
 3:'6d38dd64cc3cd26d7324b7ea056116a68d280f7d72b927821a0d23408d7520c3',
 4:'2886d8424c11fee1b4a48924117f2bae612d6b9c3c82a3857dbad8a5936b1d47',
 5:'0975147b8637201915ac6866714aabc7e362cac99f3f305969d987634f8a88b6',
 6:'0cee254cafdcabbfde7d0f9542b126552df769f3347361e1ae7b2f4a5e649c62',
}
key='DBCADC' # printed cells (4,2,3,1,4,3)
assert len(src)==len(bank)==len(checks)==len(key)==6
for n,digest in checks.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==9,n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 assert (q['figures'] or [])==(['Q3_fig1.png'] if n==3 else []) and not q['option_figures'],n
 assert b['img']==(['pdf-figures/physics-basic-mathematics-and-vectors-ex2-Q3_fig1.png'] if n==3 else []),n
 assert b['optionImages']==[[],[],[],[]],n
with zipfile.ZipFile(R/'images/physics-basic-mathematics-and-vectors-ex2-figures.zip') as z:
 raw=z.read('Q3_fig1.png');assert hashlib.sha256(raw).hexdigest()=='69129ed4bd38f7714f341c2985f01034e03619b6d47eb7ea47fa17ee114d0c41'
 assert (R/'images/pdf-figures/physics-basic-mathematics-and-vectors-ex2-Q3_fig1.png').read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Physics Exercise II p.9 all six reviewed questions, keys and triangle diagram')
