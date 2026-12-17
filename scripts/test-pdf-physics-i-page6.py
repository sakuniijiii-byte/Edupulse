#!/usr/bin/env python3
"""Printed Physics Exercise I PDF p.6 Q53–66: unchanged source-backed rows."""
import hashlib, json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
assert len(src)==len(bank)==88
# SHA-256 of [stem, A, B, C, D] serialized with UTF-8 / compact JSON. Each
# unchanged row was checked visually against the printed page and pinned here;
# the key comes independently from the p.8 grid. This is p.6 only, not p.7–8.
keys='CBCCBAABDDBDCC'
checks={
 53:'5c033e865b5f685815c01442190c028bf5907712126f64c524ea53481ee73a21',
 54:'60e8c37c60417f9bc631eb1a4294955577f2aceb3a564262deda6ce68b37087e',
 55:'b85a66c4d84879d338ce29f301abc80fee5c661dfb8ec126d4fd3579f598635b',
 56:'6ccb1217377bf401a953858232f80cb350163ef1247dfdcbcf68777932387081',
 57:'bc8a179b41e72d1a9d635f901622e793868e6472780f57b58b696bb3cfd6dd26',
 58:'26e27349557b6772db6b8f2c891b4eb70a7a28504e55694a416ce6ad67bf66f2',
 59:'be2a6396ff8d18b0e1405c6727bc3ef50d56d6ad411ac736b86d57194d97b061',
 60:'95bf0337c9c50c86250e2ce602cc38e6c156526ad6a1e48e405802b8f6bd8785',
 61:'acd07e5a77044d28f029269372fcdd10b224cf0b71f3f423ad54bf689d2988c7',
 62:'5b838d9aa52454cb8351cc4c2f8e1f69e45ad1cf183a63cf9d80d91c3e5d0777',
 63:'998c4f43b06f6784a7cc3221aea6c7c8d0c2da0f363bf622ad4d69ec6bb0efbd',
 64:'41c8398881b933b63fbecb1212dee886db5dde8b5743282303e5c01e7a0eb0ca',
 65:'44fbc2bcea009ab665524c23064ba9da5349600061c8776442b4178b8f100a2e',
 66:'cb0f4683b8fea680551a64c6985de951166409e6af385555dfa031f2d4df66d8',
}
assert set(checks)==set(range(53,67)) and len(keys)==14
for n,digest in checks.items():
    q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
    raw=json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()
    assert hashlib.sha256(raw).hexdigest()==digest,n
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==6,n
    assert q['correct_answer']==keys[n-53] and b['a']=='ABCD'.index(keys[n-53])+1,n
    assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
    assert not q['figures'] and not q['option_figures'] and not b['img'],n
    assert b['optionImages']==[[],[],[],[]],n
# Critical source distinctions: scalar-vs-vector projection and signed sine.
assert src[62]['options']['B']==r'$\hat A\cdot\vec B$'
assert src[59]['options']['B']==r'$\cos^{-1}(-A/B)$'
assert src[65]['options']['C']==r'$\hat i B\sin\theta-\hat j B\cos\theta$'
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Physics Exercise I p.6 Q53–66, PDF grid, 56 choices and Practice rows')
