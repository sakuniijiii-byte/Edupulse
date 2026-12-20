#!/usr/bin/env python3
"""Guard Dr. Ali Volume 1 Chapter 10 bounded Q1–Q57; remaining questions unreviewed."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-cell-cycle-and-cell-division-dr-ali-ex1b.json'
bank=json.loads((R/'data'/name).read_text())
audit=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q1-25.json').read_text())
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter='Cell Cycle and Cell Division'
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 10 · partial source-reviewed (Q1–Q57; seven holds excluded)'
assert audit['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert audit['source_pdf']==source and audit['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert audit['source_render_manifest_git_blob_shas']=={'249-264':'22887a01639520ccf5ab5997f611e10b379263b5','281-296':'ad0df0ae196db1aee23a92ebb3946f830155401b'}
assert audit['chapter']==chapter and audit['bank_file']==name
assert audit['source_question_span']==[1,25] and audit['source_pdf_pages']==[250,251,252]
assert audit['source_page_render_sha256']=={'250':'927d53a4f4366db0f939a23369c387caed3f444b171aa5fa2b876d4477239791','251':'ac643c6a9fb384080286c641f71ab8d967011295685c74c6eb6371c9a0a2def2','252':'e7a0412d49ec570285eb97918fb22cc024e695adf86b56f100d0afb10dc7a9f5'}
assert audit['printed_key_pdf_page']==284 and audit['printed_key_render_sha256']=='fdc8b9802184758650b675ba875ed92420cdce2412cf3c9a6f875788c1177f33'
keys='dcbcbdaadcdbabaccdbbdaacb'
assert len(keys)==25
assert audit['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,26)}
held={5,7,12,13,20}
assert list(audit['numbered_holds'])==[str(n) for n in sorted(held)]
assert sha(canon(audit['numbered_holds']))=='4efebf6b3aa7a478af9c321e109e472a201c6d39ae7dbc628b31f301a8a3b2c3'
for n in held:
    h=audit['numbered_holds'][str(n)]
    assert h['printed_key']==keys[n-1] and h['reason']
    assert h['source_pdf_pages']==([250,251] if n==13 else [250 if n<=13 else 251])
assert audit['figures']=={}
cards=[q for q in bank['questions'] if q['no']<=25]
assert [q['no'] for q in cards]==[n for n in range(1,26) if n not in held]
assert audit['batch_questions_sha256']==sha(canon(cards))=='cff26814e6f4771cd760d08091ede710b7bd413ff57783a74bde5222ac5a17b2'
assert [row['printed_question'] for row in audit['published']]==[q['no'] for q in cards]
for q,row in zip(cards,audit['published']):
    n=q['no'];page=250 if n<=13 else 251;pages=[251,252] if n==25 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
key=R/'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-0284.jpg'
if key.exists():assert sha(key.read_bytes())==audit['printed_key_render_sha256']
next_batch=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q26-47.json').read_text())
keys2=dict(zip(range(26,48),'daadadbcdddccacddadbdd'))
assert len(keys2)==22
assert next_batch['status']==audit['status'] and next_batch['source_pdf']==source
assert next_batch['source_sha256']==audit['source_sha256']
assert next_batch['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert next_batch['chapter']==chapter and next_batch['bank_file']==name
assert next_batch['source_question_span']==[26,47] and next_batch['source_pdf_pages']==[252,253]
assert next_batch['source_page_render_sha256']=={'252':'e7a0412d49ec570285eb97918fb22cc024e695adf86b56f100d0afb10dc7a9f5','253':'c34192491aae75e18eb00a7abd03c4df2d6508bebc099a397dc7815d7458d968'}
assert next_batch['printed_key_pdf_page']==284 and next_batch['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert next_batch['verified_printed_keys']=={str(n):keys2[n] for n in range(26,48)}
assert list(next_batch['numbered_holds'])==['32']
assert sha(canon(next_batch['numbered_holds']))=='60df2e1e465219d6af510c840017508c13744771f41d4b2e640b46c87a2b58f1'
assert next_batch['numbered_holds']['32']['printed_key']=='b' and next_batch['numbered_holds']['32']['reason']
assert next_batch['numbered_holds']['32']['source_pdf_pages']==[252]
assert next_batch['figures']=={}
cards2=[q for q in bank['questions'] if 26<=q['no']<=47]
assert [q['no'] for q in cards2]==[n for n in range(26,48) if n!=32]
assert next_batch['batch_questions_sha256']==sha(canon(cards2))=='6699a89b75b83a8518fbfdad0efa08011f19e9be0774ca69ebe6c9f8972c26d6'
assert [row['printed_question'] for row in next_batch['published']]==[q['no'] for q in cards2]
for q,row in zip(cards2,next_batch['published']):
    n=q['no'];page=252 if n<=35 else 253;pages=[252,253] if n==35 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in next_batch['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=47} | held | {32})==list(range(1,48))
assert len([q for q in bank['questions'] if q['no']<=47])==41
third=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q48-57.json').read_text())
keys3=dict(zip(range(48,58),'bbccdcbaca'))
assert len(keys3)==10
assert third['status']==audit['status'] and third['source_pdf']==source
assert third['source_sha256']==audit['source_sha256']
assert third['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert third['chapter']==chapter and third['bank_file']==name
assert third['source_question_span']==[48,57] and third['source_pdf_pages']==[253,254]
assert third['source_page_render_sha256']=={'253':'c34192491aae75e18eb00a7abd03c4df2d6508bebc099a397dc7815d7458d968','254':'73bf0a584ca281cc73cf59d7a1febda3cc3a4f3cbeedb3f7953009e0d3790db0'}
assert third['printed_key_pdf_page']==284 and third['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert third['verified_printed_keys']=={str(n):keys3[n] for n in range(48,58)}
assert list(third['numbered_holds'])==['56']
assert sha(canon(third['numbered_holds']))=='b3a3ab903104fad4aa734ee4d685540800f761ef8060c5342d86decbcb4220c1'
assert third['numbered_holds']['56']['printed_key']=='c' and third['numbered_holds']['56']['reason']
assert third['numbered_holds']['56']['source_pdf_pages']==[254]
assert third['figures']=={}
cards3=[q for q in bank['questions'] if 48<=q['no']<=57]
assert [q['no'] for q in cards3]==[n for n in range(48,58) if n!=56]
assert third['batch_questions_sha256']==sha(canon(cards3))=='ecd560ccdf268837d0a5aaf1321e53d6aa4c53462437e861d34646407bc61c8c'
assert [row['printed_question'] for row in third['published']]==[q['no'] for q in cards3]
for q,row in zip(cards3,third['published']):
    n=q['no'];page=253 if n==48 else 254;pages=[253,254] if n==48 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in third['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions']} | held | {32,56})==list(range(1,58))
assert len(bank['questions'])==50
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['chapterCounts']['Biology|Cell Cycle and Cell Division']==202
assert name in idx['files']
print('PASS Volume 1 Cell Cycle Q1–Q57: 50 cards, seven numbered holds; chapter and PDF incomplete')
