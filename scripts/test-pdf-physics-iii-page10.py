#!/usr/bin/env python3
"""Physics Exercise III PDF p.10 Q1–11 and complete 11-cell answer grid."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('source',R/'scripts/pdf_physics_iii_page10_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex3.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex3.json').read_text())['questions']
# Source-checked compact UTF-8 JSON of each stem and four numbered answers.
checks={
 1:'06479b09a5c79b174ff3101d5716e783382ca4bdcec093a89beab53d55c1a690',
 2:'f98056480bafd5dc07a1455da18c3ca30f87bb6aaad4a795633f56c757df98f7',
 3:'9564af68614a0ba8717414fb2880fe151bc0f6cdbc771f829f8143c2d60836a6',
 4:'d9936082c9c40b83c1c3315db600008aad126acff20cfdd732b646499142e523',
 5:'83ae9c2596d96df510d193ba8eab9d280140018162cdd92ab65ebe932df7c84b',
 6:'394e6258039bdffe6121535d20519ada37e715996f1413cc5a9c0b0667f85020',
 7:'f8ca42317a8fda54a61bd7ca79a33c497b0aa2d8e9ce332e4ebe796ebdcaa638',
 8:'75145c06d88950656b820287ea18c41cc37c529d3290f96d1fcb771d286306f1',
 9:'f80ceb21ab161f174c4f07888b55f0dedfd309e5cc9a2553b98cac2454f20e5d',
 10:'2868683ff62793735fd7499300169657fde073f54dbba9c038a0ed093ebea72c',
 11:'46d9ae5237c00020d31200a9c7899c4f20d17897126f8572b24f77f8f490921c',
}
assert len(src)==len(bank)==len(checks)==11 and r.PHYSICS_III_PRINTED_KEY=='ACDAABDBBCB'
for n,digest in checks.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==10,n
 assert q['correct_answer']==r.PHYSICS_III_PRINTED_KEY[n-1] and b['a']=='ABCD'.index(q['correct_answer'])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 assert (q['figures'] or [])==(['Q3_fig1.png'] if n==3 else []) and not q['option_figures'],n
 assert b['img']==(['pdf-figures/physics-basic-mathematics-and-vectors-ex3-Q3_fig1.png'] if n==3 else []),n
 assert b['optionImages']==[[],[],[],[]],n
assert src[1]['question_text']==r.PHYSICS_III_Q2_STEM
assert src[9]['question_text']==r.PHYSICS_III_Q10_STEM
assert "42'" in src[0]['question_text']  # arcminutes, not 42 degrees
with zipfile.ZipFile(R/'images/physics-basic-mathematics-and-vectors-ex3-figures.zip') as z:
 raw=z.read('Q3_fig1.png');assert hashlib.sha256(raw).hexdigest()=='a6c3b7f6d222d322325b5a021ff3f401c7ae97242d86c31d0cde560aba1f2def'
 assert (R/'images/pdf-figures/physics-basic-mathematics-and-vectors-ex3-Q3_fig1.png').read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,712,511)
print('PASS Physics Exercise III p.10 Q1–11, printed key, 44 choices and six-vector stem image')
