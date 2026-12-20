#!/usr/bin/env python3
"""Guard Dr. Ali Volume 1 Chapter 10 bounded Q1–Q112; remaining questions unreviewed."""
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
assert bank['exerciseLabel']=='Volume 1 · Chapter 10 · partial source-reviewed (Q1–Q112; sixteen holds excluded)'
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
assert sorted({q['no'] for q in bank['questions'] if q['no']<=57} | held | {32,56})==list(range(1,58))
assert len([q for q in bank['questions'] if q['no']<=57])==50
fourth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q58-87.json').read_text())
keys4=dict(zip(range(58,88),'ccabadbcdbadaaacdddddadcdcabdb'))
assert len(keys4)==30
assert fourth['status']==audit['status'] and fourth['source_pdf']==source
assert fourth['source_sha256']==audit['source_sha256']
assert fourth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert fourth['chapter']==chapter and fourth['bank_file']==name
assert fourth['source_question_span']==[58,87] and fourth['source_pdf_pages']==[254,255,256,257]
assert fourth['source_page_render_sha256']=={'254':'73bf0a584ca281cc73cf59d7a1febda3cc3a4f3cbeedb3f7953009e0d3790db0','255':'3f8ce7b2b720262c4a8782d5db0d9c8f7aaafffb716f06cf2c83a68f88b9966b','256':'7ee1437ae91addf81f753075cc7db16c83a17a23e8f144d72ff0c0244d18d7cd','257':'e7ebe02d5eaa945c97b947a58e234498543d3b7ffbcb45a046ec219158a593b0'}
assert fourth['printed_key_pdf_page']==284 and fourth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fourth['verified_printed_keys']=={str(n):keys4[n] for n in range(58,88)}
held4={68,71,72,78}
assert list(fourth['numbered_holds'])==[str(n) for n in sorted(held4)]
assert sha(canon(fourth['numbered_holds']))=='30b6ba008f50bc77543fe68b319359ef7009ce9048b1a825e2a2e9276a36c5be'
for n in held4:
    h=fourth['numbered_holds'][str(n)]
    assert h['printed_key']==keys4[n] and h['reason'] and h['source_pdf_pages']==[256 if n!=78 else 257]
assert fourth['figures']=={}
cards4=[q for q in bank['questions'] if 58<=q['no']<=87]
assert [q['no'] for q in cards4]==[n for n in range(58,88) if n not in held4]
assert fourth['batch_questions_sha256']==sha(canon(cards4))=='cd430d597ce4e112e2597a47485eef3bc7ce7f615efc164b9dd50e7a9d33e06f'
assert [row['printed_question'] for row in fourth['published']]==[q['no'] for q in cards4]
for q,row in zip(cards4,fourth['published']):
    n=q['no'];page=255 if n<=66 else 256 if n<=77 else 257
    pages=[254,255] if n==58 else [255,256] if n==66 else [256,257] if n==77 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pages[0] and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fourth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=87} | held | {32,56} | held4)==list(range(1,88))
assert len([q for q in bank['questions'] if q['no']<=87])==76
fifth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q88-112.json').read_text())
keys5=dict(zip(range(88,113),'caadcbcababcaacdcbacdaaca'))
assert len(keys5)==25
assert fifth['status']==audit['status'] and fifth['source_pdf']==source
assert fifth['source_sha256']==audit['source_sha256']
assert fifth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert fifth['chapter']==chapter and fifth['bank_file']==name
assert fifth['source_question_span']==[88,112] and fifth['source_pdf_pages']==[257,258,259,260]
assert fifth['source_page_render_sha256']=={'257':'e7ebe02d5eaa945c97b947a58e234498543d3b7ffbcb45a046ec219158a593b0','258':'45421f93c5bad05b3e6fd6a24be18093adcf3d98bd4f20a1695738d210c7673f','259':'29b040afbad8d4aa338ae856685b568347ac9188c3877a9b2f878e499b329352','260':'e50def764fa31c36a9b3ef315a6ef45c4728a6c0bca1af72f934aaa992d96f7f'}
assert fifth['printed_key_pdf_page']==284 and fifth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fifth['verified_printed_keys']=={str(n):keys5[n] for n in range(88,113)}
held5={92,95,98,104,109}
assert list(fifth['numbered_holds'])==[str(n) for n in sorted(held5)]
assert sha(canon(fifth['numbered_holds']))=='606ca857463790a41fc9a110dcab50c0e09fcae2fbad39cc3095cdb1e918a1a2'
for n in held5:
    h=fifth['numbered_holds'][str(n)]
    assert h['printed_key']==keys5[n] and h['reason']
    assert h['source_pdf_pages']==([259,260] if n==109 else [258 if n<=95 else 259])
assert fifth['figures']=={}
cards5=[q for q in bank['questions'] if 88<=q['no']<=112]
assert [q['no'] for q in cards5]==[n for n in range(88,113) if n not in held5]
assert fifth['batch_questions_sha256']==sha(canon(cards5))=='f5ee0917fb249824a9449c86b7b76ae2d3733b858ca0e71dd3b3dc4d52cdee7b'
assert [row['printed_question'] for row in fifth['published']]==[q['no'] for q in cards5]
for q,row in zip(cards5,fifth['published']):
    n=q['no'];page=258 if n<=97 else 259 if n<=108 else 260
    pages=[257,258] if n==88 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pages[0] and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fifth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions']} | held | {32,56} | held4 | held5)==list(range(1,113))
assert len(bank['questions'])==96
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['chapterCounts']['Biology|Cell Cycle and Cell Division']==248
assert name in idx['files']
print('PASS Volume 1 Cell Cycle Q1–Q112: 96 cards, sixteen numbered holds; chapter and PDF incomplete')
