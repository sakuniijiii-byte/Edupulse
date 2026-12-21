#!/usr/bin/env python3
"""Guard reviewed Dr. Ali Plant Growth Q1–Q54 with individual holds."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda x:hashlib.sha256(x).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-plant-growth-and-development-dr-ali-ex1b.json'
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter='Plant Growth and Development'
bank=json.loads((R/'data'/name).read_text())
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 15 · partial source-reviewed (Q1–Q54; seven holds excluded)'
refs={'386-401':'e802c1eda30030369d2b78710befb40404d5507a','402-417':'0b66acd93ba42c371b2af69fcca1f7a3838486e5'}
batches=[
 ('q1-23',1,23,{1:'d',2:'b',3:'a',4:'a',5:'a',6:'d',7:'d',8:'a',9:'a',10:'d',11:'b',12:'b',13:'d',14:'c',15:'d',16:'d',17:'a',18:'b',19:'b',20:'d',21:'b',22:'c',23:'d'},
  {15,19,23},'1e4d3192d79944e21843508e5997280499af47105a1e16d7d44da1bb45c57b0e','8aa578c1920c959091ab540b117f6c3b15cec6bc8747ed7bc7b9323285e5e8f0',
  {386:'d1c770d1f2b4ba2de9de5c33209084ba59d536f539e9dcfcac9ad37b46a72730',387:'7292d510406f1b449abe92dafb9de9822290825532dcd2070d6b32b79654dd28'},
  {'pdf-figures/biology-plant-growth-dr-ali-v1-q17-arithmetic-graphs.png':'17a278b1e74d57854517f629f9833e24d458c134fbb1bf4a7db68d8c52ebe49b'}),
 ('q24-54',24,54,{24:'c',25:'d',26:'c',27:'d',28:'c',29:'a',30:'d',31:'a',32:'d',33:'c',34:'d',35:'b',36:'d',37:'c',38:'d',39:'a',40:'c',41:'d',42:'d',43:'a',44:'d',45:'c',46:'c',47:'a',48:'c',49:'a',50:'d',51:'a',52:'a',53:'d',54:'b'},
  {27,29,45,48},'81ca32d92fba82f45d31d444895c6488e2bfac099eea49d8afba3d7d8ca34bb1','503334e38c6a0a1ce201596bff884bd49f5707afb36ff2a44d0b4bc0dc67f99d',
  {387:'7292d510406f1b449abe92dafb9de9822290825532dcd2070d6b32b79654dd28',388:'4219fa11fb824484d9fed1760cbed85256c8d6341f778491fb916c60f59798cf',389:'0d25e8fa375c0290e3e87b230aa35818bee13130795143a4195ffc5bd43783bf',390:'3db37eebed5edd5117e2cf9fbd2d221b13bbe231b28b7039b2907a6e1ef69113'},
  {'pdf-figures/biology-plant-growth-dr-ali-v1-q26-leaf-rates.png':'f63abd93ed1d79fe0430255b5a429b7eadc089aa14fefb42b159a734cc5a3c9c'}),
]
all_held=set()
for label,first,last,keymap,held,card_digest,hold_digest,pages,figures in batches:
    a=json.loads((R/f'review-data/biology-plant-growth-dr-ali-v1-{label}.json').read_text())
    assert a['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert a['source_pdf']==source and a['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
    assert a['source_render_manifest_git_blob_shas']==refs and a['chapter']==chapter and a['bank_file']==name
    assert a['source_question_span']==[first,last] and a['source_pdf_pages']==list(pages)
    assert a['source_page_render_sha256']=={str(n):digest for n,digest in pages.items()}
    assert a['printed_key_pdf_page']==403 and a['printed_key_render_sha256']=='dea83d80d79afd74944bda1dc33a89923556d248f46a1442a2b0891d400f4737'
    assert a['verified_printed_keys']=={str(n):keymap[n] for n in range(first,last+1)}
    assert set(map(int,a['numbered_holds']))==held and sha(canon(a['numbered_holds']))==hold_digest
    for n,h in a['numbered_holds'].items():
        assert h['printed_key']==keymap[int(n)] and h['reason'] and set(h['source_pdf_pages']).issubset(pages)
    assert a['figures']==figures
    for ref,digest in figures.items():
        raw=(R/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    cards=[q for q in bank['questions'] if first<=q['no']<=last]
    assert [q['no'] for q in cards]==[n for n in range(first,last+1) if n not in held]
    assert a['batch_questions_sha256']==sha(canon(cards))==card_digest
    assert [row['printed_question'] for row in a['published']]==[q['no'] for q in cards]
    for q,row in zip(cards,a['published']):
        n=q['no'];pp=q['sourcePages']
        assert q['id']==q['qKey']==row['id']==f'plant-growth-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keymap[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page']==pp[0] and pp==row['pdf_pages'] and set(pp).issubset(pages)
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==chapter and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and set(q['img']).issubset(figures)
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for pg,digest in pages.items():
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-386-401/pdf-page-{pg:04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    all_held|=held
image=R/'source-pdfs/dr-ali-review/volume-1-review-402-417/pdf-page-0403.jpg'
if image.exists():assert sha(image.read_bytes())=='dea83d80d79afd74944bda1dc33a89923556d248f46a1442a2b0891d400f4737'
assert len(bank['questions'])==47 and len(all_held)==7
assert sorted({q['no'] for q in bank['questions']}|all_held)==list(range(1,55))
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Plant Growth and Development']==166
print('PASS Volume 1 Plant Growth Q1–Q54: 47 scored, seven numbered holds; Q55–Q168 unreviewed')
