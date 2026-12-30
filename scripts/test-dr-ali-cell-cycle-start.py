#!/usr/bin/env python3
"""Guard Dr. Ali Volume 1 Chapter 10 source-reviewed Q1–Q310; 49 holds remain unscored."""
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
assert bank['exerciseLabel']=='Volume 1 · Chapter 10 · complete chapter-level review Q1–Q310 (forty-nine holds excluded)'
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
assert sorted({q['no'] for q in bank['questions'] if q['no']<=112} | held | {32,56} | held4 | held5)==list(range(1,113))
assert len([q for q in bank['questions'] if q['no']<=112])==96
sixth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q113-131.json').read_text())
keys6=dict(zip(range(113,132),'dcbaaadacccbddddadd'))
assert len(keys6)==19
assert sixth['status']==audit['status'] and sixth['source_pdf']==source
assert sixth['source_sha256']==audit['source_sha256']
assert sixth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert sixth['chapter']==chapter and sixth['bank_file']==name
assert sixth['source_question_span']==[113,131] and sixth['source_pdf_pages']==[260,261,262]
assert sixth['source_page_render_sha256']=={'260':'e50def764fa31c36a9b3ef315a6ef45c4728a6c0bca1af72f934aaa992d96f7f','261':'9248a606aee9bfd982c2ed8b8b8643093d0d7ba7bbea447894c4c59c625ec4c3','262':'b9ecfc50219721789b761b84d5137d3e9c8cefe32b111eefee7ef7776880036e'}
assert sixth['printed_key_pdf_page']==284 and sixth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert sixth['verified_printed_keys']=={str(n):keys6[n] for n in range(113,132)}
held6={114,115,116,118,126}
assert list(sixth['numbered_holds'])==[str(n) for n in sorted(held6)]
assert sha(canon(sixth['numbered_holds']))=='a1504a722f794a8091018c975edce8f23269faa1944e7a14ec2b1bf1913f9544'
for n in held6:
    h=sixth['numbered_holds'][str(n)]
    assert h['printed_key']==keys6[n] and h['reason']
    assert h['source_pdf_pages']==[260 if n<=116 else 261 if n==118 else 262]
refs6={113:'pdf-figures/biology-cell-cycle-dr-ali-v1-q113-mitosis-ploidy.png',117:'pdf-figures/biology-cell-cycle-dr-ali-v1-q117-metaphase-labels.png'}
assert sixth['figures']=={refs6[113]:'0cfa77f60ee9719f6ea6ca992f239b197eb16a3a6c4a16e30b602843788dddd7',refs6[117]:'5067f48080c731bc5bfb889cd0dfd7063f931b373431ebb3949dbfc6213da009'}
for ref,digest in sixth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards6=[q for q in bank['questions'] if 113<=q['no']<=131]
assert [q['no'] for q in cards6]==[n for n in range(113,132) if n not in held6]
assert sixth['batch_questions_sha256']==sha(canon(cards6))=='5b45afb325257ee62e390f6e7694587c6b56443552355416b331a915b24d7a9f'
assert [row['printed_question'] for row in sixth['published']]==[q['no'] for q in cards6]
for q,row in zip(cards6,sixth['published']):
    n=q['no'];page=260 if n<=116 else 261 if n<=124 else 262;imgs=[refs6[n]] if n in refs6 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys6[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in sixth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=131} | held | {32,56} | held4 | held5 | held6)==list(range(1,132))
assert len([q for q in bank['questions'] if q['no']<=131])==110
seventh=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q132-146.json').read_text())
keys7=dict(zip(range(132,147),'bbabdabccabdbdc'))
assert len(keys7)==15
assert seventh['status']==audit['status'] and seventh['source_pdf']==source
assert seventh['source_sha256']==audit['source_sha256']
assert seventh['source_render_manifest_git_blob_shas']=={'249-264':'22887a01639520ccf5ab5997f611e10b379263b5','265-280':'2f74db8257385ff34cfa0caceffd85ba7ff62abd','281-296':'ad0df0ae196db1aee23a92ebb3946f830155401b'}
assert seventh['chapter']==chapter and seventh['bank_file']==name
assert seventh['source_question_span']==[132,146] and seventh['source_pdf_pages']==[263,264,265]
assert seventh['source_page_render_sha256']=={'263':'a8e28f41568de154919507b1b18c5455106355e928d1be66b351aa3573916d48','264':'ad1bb02618fc241856769e1a56214a4b2dcbdee7744ffaaf69940ca8a7dc99de','265':'b14a6a6d3e3c2cfcffeaeb57bc65c980d96cbf34251bbbe57c893b8ab5718fad'}
assert seventh['printed_key_pdf_page']==284 and seventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert seventh['verified_printed_keys']=={str(n):keys7[n] for n in range(132,147)}
held7={143,144,145}
assert list(seventh['numbered_holds'])==[str(n) for n in sorted(held7)]
assert sha(canon(seventh['numbered_holds']))=='277810882e4e66cf838838e9f57188555f9d10b7e5dd07b2af871977923b2a21'
for n in held7:
    h=seventh['numbered_holds'][str(n)]
    assert h['printed_key']==keys7[n] and h['reason'] and h['source_pdf_pages']==[265]
refs7={137:'pdf-figures/biology-cell-cycle-dr-ali-v1-q137-transition.png',138:'pdf-figures/biology-cell-cycle-dr-ali-v1-q138-meiotic-products.png',139:'pdf-figures/biology-cell-cycle-dr-ali-v1-q139-daughters.png',140:'pdf-figures/biology-cell-cycle-dr-ali-v1-q140-anaphase.png',142:'pdf-figures/biology-cell-cycle-dr-ali-v1-q142-nuclear-contents.png'}
assert seventh['figures']=={refs7[137]:'b60195e3d81d8853a5d033900cde07f1767bf95511945f7639330cfa86c4cf37',refs7[138]:'9aee4e8ee433249b0ac8d64080bb2cfff6b1a50601eb6da81b3015f6e29da928',refs7[139]:'3b5c7983dcc10c76a43fd81e3119cbc9b5f3fd5a357133f66a58b4bf3b8307e3',refs7[140]:'31a1f338aaf2a67e9c9e80d0a965da8566ac63723596f5c6fae9c591aa0a6e85',refs7[142]:'562c7c5d06a124615043b16e32e1b97e08747266cb3a03004e1c4d9000b515a7'}
for ref,digest in seventh['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards7=[q for q in bank['questions'] if 132<=q['no']<=146 and q['no']!=144]
assert [q['no'] for q in cards7]==[n for n in range(132,147) if n not in held7]
assert seventh['batch_questions_sha256']==sha(canon(cards7))=='d63b694cdfc1afa89c359a3bb0482cd251972502b8f3c9c29c9d786f348ba693'
assert [row['printed_question'] for row in seventh['published']]==[q['no'] for q in cards7]
for q,row in zip(cards7,seventh['published']):
    n=q['no'];page=263 if n<=137 else 264 if n<=142 else 265;imgs=[refs7[n]] if n in refs7 else []
    pages=[264,265] if n==142 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys7[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in seventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/{"volume-1-review-249-264" if int(page)<=264 else "volume-1-review-265-280"}/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=146} | held | {32,56} | held4 | held5 | held6 | held7)==list(range(1,147))
assert len([q for q in bank['questions'] if q['no']<=146])==123
# Q144 was independently resolved from the original p.265 diagrams and p.284 printed key;
# preserve the original batch audit and its historical hash unchanged.
resolution=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q144-figure-resolution.json').read_text())
resolved=next(q for q in bank['questions'] if q['no']==144)
ref144='pdf-figures/biology-cell-cycle-dr-ali-v1-q144-next-stage.png'
assert resolution['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
assert resolution['source_pdf']==source and resolution['source_sha256']==audit['source_sha256']
assert resolution['chapter']==chapter and resolution['printed_question']==144
assert resolution['source_pdf_page']==265 and resolution['source_pdf_pages']==[265]
assert resolution['source_page_render_sha256']=={'265':seventh['source_page_render_sha256']['265']}
assert resolution['printed_key_pdf_page']==284 and resolution['printed_key_render_sha256']==seventh['printed_key_render_sha256']
assert resolution['printed_key']==2 and seventh['numbered_holds']['144']['printed_key']=='b'
assert resolution['original_hold_audit']=='biology-cell-cycle-dr-ali-v1-q132-146.json'
assert resolution['bank_file']==name and resolution['id']==resolved['id']==resolved['qKey']=='cell-cycle-dr-ali-v1-q144'
assert resolved['no']==144 and resolved['a']==2 and resolved['acceptedCorrect']==[1]
assert resolved['sourcePage']==265 and resolved['sourcePages']==[265]
assert resolved['source']=='dr-ali' and resolved['section']=='ex1b' and resolved['sourcePdf']==source
assert resolved['c']==resolved['topic']==chapter and resolved['lockOrder'] is True
assert resolved['img']==[ref144] and resolved['optionImages']==[[],[],[],[]]
assert len(resolved['o'])==4 and all(resolved['o']) and resolved['q'] and resolved['s']
assert resolution['stem_sha256']==sha(resolved['q'].encode())
assert resolution['ordered_choices_sha256']==[sha(o.encode()) for o in resolved['o']]
assert resolution['question_sha256']==sha(canon(resolved))
fig144=resolution['figure']
assert fig144['ref']==ref144 and fig144['source_page']==265
assert fig144['source_crop_xyxy']==[140,510,1065,900]
raw144=(R/'images'/ref144).read_bytes()
assert raw144.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw144)==fig144['sha256']=='15903953f7bffaf6012305440d786e36b0ca83deb8ac4cbc5dbfa5d389639939'
# Pixel-exact crop reproducibility is checked if ImageMagick is installed (CI still
# enforces SHA for the committed crop and source render regardless).
import shutil, subprocess
if shutil.which('convert'):
    original=R/'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-0265.jpg'
    if original.exists():
        recomputed=subprocess.check_output(['convert',str(original),'-crop','925x390+140+510','+repage','-depth','8','gray:-'])
        committed_pixels=subprocess.check_output(['convert',str(R/'images'/ref144),'-depth','8','gray:-'])
        assert recomputed==committed_pixels

eighth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q147-157.json').read_text())
keys8=dict(zip(range(147,158),'ddbacdcdaab'))
assert len(keys8)==11
assert eighth['status']==audit['status'] and eighth['source_pdf']==source
assert eighth['source_sha256']==audit['source_sha256']
assert eighth['source_render_manifest_git_blob_shas']=={'265-280':'2f74db8257385ff34cfa0caceffd85ba7ff62abd','281-296':'ad0df0ae196db1aee23a92ebb3946f830155401b'}
assert eighth['chapter']==chapter and eighth['bank_file']==name
assert eighth['source_question_span']==[147,157] and eighth['source_pdf_pages']==[266,267]
assert eighth['source_page_render_sha256']=={'266':'9549cbd5f3266a8b34eacf2ac9828ae74425a55ef80c54e5357c2085f7809e4d','267':'608be47fc3e55e47f924f50f2121bc9e38f342d7fb15937db230623ac08a9637'}
assert eighth['printed_key_pdf_page']==284 and eighth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eighth['verified_printed_keys']=={str(n):keys8[n] for n in range(147,158)}
held8={151,152}
assert list(eighth['numbered_holds'])==[str(n) for n in sorted(held8)]
assert sha(canon(eighth['numbered_holds']))=='a102c2bcf0d5436dc02f15b95146c5b3a15c211229562c9e1e1f1f34c05eca70'
for n in held8:
    h=eighth['numbered_holds'][str(n)]
    assert h['printed_key']==keys8[n] and h['reason'] and h['source_pdf_pages']==[266]
refs8={153:'pdf-figures/biology-cell-cycle-dr-ali-v1-q153-meiosis-stages.png',154:'pdf-figures/biology-cell-cycle-dr-ali-v1-q154-mitosis-order.png',155:'pdf-figures/biology-cell-cycle-dr-ali-v1-q155-centromere-distances.png',156:'pdf-figures/biology-cell-cycle-dr-ali-v1-q156-cell-cycle.png'}
assert eighth['figures']=={refs8[153]:'00dd59d71f423a83d518fdfa53572f238d45987f96a2d92efea051a5c87dbc20',refs8[154]:'80c6991135cd40c3a41638603dc94a958e8e635567e401e2975582c1db8f9ca8',refs8[155]:'e4592f847e93e22114e7b1bbd7092876c0731381ea8ef9a94061a665bc5b4577',refs8[156]:'c04fc88785e8f0308489fa538ddc9190c6caf6f01880efe9818311c482b6e959'}
for ref,digest in eighth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards8=[q for q in bank['questions'] if 147<=q['no']<=157]
assert [q['no'] for q in cards8]==[n for n in range(147,158) if n not in held8]
assert eighth['batch_questions_sha256']==sha(canon(cards8))=='e2829daca59116dbc20344b67047236ff0e2319ad5d9fdf376ac08d03dffc5bc'
assert [row['printed_question'] for row in eighth['published']]==[q['no'] for q in cards8]
for q,row in zip(cards8,eighth['published']):
    n=q['no'];page=266 if n<=154 else 267;imgs=[refs8[n]] if n in refs8 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys8[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in eighth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=157} | held | {32,56} | held4 | held5 | held6 | held7 | held8)==list(range(1,158))
assert len([q for q in bank['questions'] if q['no']<=157])==132
ninth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q158-167.json').read_text())
keys9=dict(zip(range(158,168),'ccacbcdddb'))
assert len(keys9)==10
assert ninth['status']==audit['status'] and ninth['source_pdf']==source
assert ninth['source_sha256']==audit['source_sha256']
assert ninth['source_render_manifest_git_blob_shas']==eighth['source_render_manifest_git_blob_shas']
assert ninth['chapter']==chapter and ninth['bank_file']==name
assert ninth['source_question_span']==[158,167] and ninth['source_pdf_pages']==[267,268]
assert ninth['source_page_render_sha256']=={'267':'608be47fc3e55e47f924f50f2121bc9e38f342d7fb15937db230623ac08a9637','268':'9e9b29185bfa96c8e4c248e67f9e0c50f1a990c245266b20867c32e7c4df0b0e'}
assert ninth['printed_key_pdf_page']==284 and ninth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert ninth['verified_printed_keys']=={str(n):keys9[n] for n in range(158,168)}
held9={158,165}
assert list(ninth['numbered_holds'])==[str(n) for n in sorted(held9)]
assert sha(canon(ninth['numbered_holds']))=='6565e1c7058157160cd2082f5653b627a93556884fbe5d02b468da38724eda70'
for n in held9:
    h=ninth['numbered_holds'][str(n)]
    assert h['printed_key']==keys9[n] and h['reason'] and h['source_pdf_pages']==[267 if n==158 else 268]
ref9='pdf-figures/biology-cell-cycle-dr-ali-v1-q166-division-stages.png'
assert ninth['figures']=={ref9:'0392dc324ccd4b89874ce80f5cd28b48c301720c8baa3245973a01ed20e81663'}
raw=(R/'images'/ref9).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==ninth['figures'][ref9]
cards9=[q for q in bank['questions'] if 158<=q['no']<=167]
assert [q['no'] for q in cards9]==[n for n in range(158,168) if n not in held9]
assert ninth['batch_questions_sha256']==sha(canon(cards9))=='f730f70558ca179e28d0f3a50ff369cbe6c2385c143882d3b7b4a497cccfa185'
assert [row['printed_question'] for row in ninth['published']]==[q['no'] for q in cards9]
for q,row in zip(cards9,ninth['published']):
    n=q['no'];page=268;imgs=[ref9] if n==166 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys9[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in ninth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=167} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9)==list(range(1,168))
assert len([q for q in bank['questions'] if q['no']<=167])==140
tenth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q168-177.json').read_text())
keys10=dict(zip(range(168,178),'bcbcaddaaa'))
assert len(keys10)==10
assert tenth['status']==audit['status'] and tenth['source_pdf']==source
assert tenth['source_sha256']==audit['source_sha256']
assert tenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert tenth['chapter']==chapter and tenth['bank_file']==name
assert tenth['source_question_span']==[168,177] and tenth['source_pdf_pages']==[269]
assert tenth['source_page_render_sha256']=={'269':'843cdb2408cb903f3858e7cae4cdcffc2760f2b3281533b622a23624e744c4ef'}
assert tenth['printed_key_pdf_page']==284 and tenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert tenth['verified_printed_keys']=={str(n):keys10[n] for n in range(168,178)}
held10={172,173,177}
assert list(tenth['numbered_holds'])==[str(n) for n in sorted(held10)]
assert sha(canon(tenth['numbered_holds']))=='5b1eaa2aa72dc162f14aeb7d768d38c12d2a12c4836ef68e3a1f0e6202335e4b'
for n in held10:
    h=tenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys10[n] and h['reason'] and h['source_pdf_pages']==[269]
ref10='pdf-figures/biology-cell-cycle-dr-ali-v1-q168-missing-stage.png'
assert tenth['figures']=={ref10:'429df8eb636c6e5e0c2cf04c9d22b42f008bc6dad68bedf1b90e5c49d30b4fd7'}
raw=(R/'images'/ref10).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==tenth['figures'][ref10]
cards10=[q for q in bank['questions'] if 168<=q['no']<=177]
assert [q['no'] for q in cards10]==[n for n in range(168,178) if n not in held10]
assert tenth['batch_questions_sha256']==sha(canon(cards10))=='9f6a755997db5c8b44bee3e872278d4d12e881ed6c0248409931b8258e320473'
assert [row['printed_question'] for row in tenth['published']]==[q['no'] for q in cards10]
for q,row in zip(cards10,tenth['published']):
    n=q['no'];page=269;imgs=[ref10] if n==168 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys10[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in tenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=177} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10)==list(range(1,178))
assert len([q for q in bank['questions'] if q['no']<=177])==147
eleventh=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q178-196.json').read_text())
keys11=dict(zip(range(178,197),'ccddbdaacdaabbbcbac'))
assert len(keys11)==19
assert eleventh['status']==audit['status'] and eleventh['source_pdf']==source
assert eleventh['source_sha256']==audit['source_sha256']
assert eleventh['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert eleventh['chapter']==chapter and eleventh['bank_file']==name
assert eleventh['source_question_span']==[178,196] and eleventh['source_pdf_pages']==[270,271]
assert eleventh['source_page_render_sha256']=={'270':'2f7a71930d8194105fd7a666b5ec21547343de89086ffb68413cffa423ace5b7','271':'ef490414b4dcf6fc6e57b8bccc2ce5275f9de1dc4344c69022a0c58446f61b66'}
assert eleventh['printed_key_pdf_page']==284 and eleventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eleventh['verified_printed_keys']=={str(n):keys11[n] for n in range(178,197)}
assert list(eleventh['numbered_holds'])==['184']
assert sha(canon(eleventh['numbered_holds']))=='f17f955b41c230ec0645d34dd794fccb52c730a3e0d90847e522bdba426494a4'
assert eleventh['numbered_holds']['184']['printed_key']=='a' and eleventh['numbered_holds']['184']['reason']
assert eleventh['numbered_holds']['184']['source_pdf_pages']==[270]
refs11={185:'pdf-figures/biology-cell-cycle-dr-ali-v1-q185-spindle.png',193:'pdf-figures/biology-cell-cycle-dr-ali-v1-q193-metaphase.png'}
assert eleventh['figures']=={refs11[185]:'d2c3dbb7c7e5e39f8504071f575e4d7fa4f372efe8301e6b5380570d6d9db08c',refs11[193]:'d49701ab758b98337b6395ce18c1e7ebbb517af09c20296651fbcc163305c725'}
for ref,digest in eleventh['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards11=[q for q in bank['questions'] if 178<=q['no']<=196]
assert [q['no'] for q in cards11]==[n for n in range(178,197) if n!=184]
assert eleventh['batch_questions_sha256']==sha(canon(cards11))=='afc3e450626098401b597b3ab94b7b841d3bbbea848e640b2b7200ea2c2a270d'
assert [row['printed_question'] for row in eleventh['published']]==[q['no'] for q in cards11]
for q,row in zip(cards11,eleventh['published']):
    n=q['no'];page=270 if n<=185 else 271;imgs=[refs11[n]] if n in refs11 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys11[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in eleventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=196} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10 | {184})==list(range(1,197))
assert len([q for q in bank['questions'] if q['no']<=196])==165
twelfth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q197-213.json').read_text())
keys12=dict(zip(range(197,214),'dbddcabbadabdaccb'))
assert len(keys12)==17
assert twelfth['status']==audit['status'] and twelfth['source_pdf']==source
assert twelfth['source_sha256']==audit['source_sha256']
assert twelfth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert twelfth['chapter']==chapter and twelfth['bank_file']==name
assert twelfth['source_question_span']==[197,213] and twelfth['source_pdf_pages']==[272,273]
assert twelfth['source_page_render_sha256']=={'272':'f73645c98741c014480c67e1b4e619d9d8437c465aae63f2f85d85a485e68b46','273':'4a7f19cc3e87e59d9bf507218ce8e2c9eb87e0779e2db573ddc8d3def2a5d10a'}
assert twelfth['printed_key_pdf_page']==284 and twelfth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert twelfth['verified_printed_keys']=={str(n):keys12[n] for n in range(197,214)}
held12={201,211}
assert list(twelfth['numbered_holds'])==[str(n) for n in sorted(held12)]
assert sha(canon(twelfth['numbered_holds']))=='5188aacf074307e13d41ec72d955a6f0a977a64e8610757cb7d0b235cd5cf0c0'
for n in held12:
    h=twelfth['numbered_holds'][str(n)]
    assert h['printed_key']==keys12[n] and h['reason'] and h['source_pdf_pages']==[272 if n==201 else 273]
ref12='pdf-figures/biology-cell-cycle-dr-ali-v1-q213-meiosis-sequence.png'
assert twelfth['figures']=={ref12:'924fcaec3427bfd05ba0df60bfff02641d7f2279dd9ddd584de27137a440afc6'}
raw=(R/'images'/ref12).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==twelfth['figures'][ref12]
cards12=[q for q in bank['questions'] if 197<=q['no']<=213]
assert [q['no'] for q in cards12]==[n for n in range(197,214) if n not in held12]
assert twelfth['batch_questions_sha256']==sha(canon(cards12))=='f9bfaada35487f582871bc83a60b9ddb8ceeb584e4886915a5000b2ce5353d38'
assert [row['printed_question'] for row in twelfth['published']]==[q['no'] for q in cards12]
for q,row in zip(cards12,twelfth['published']):
    n=q['no'];page=272 if n<=205 else 273;imgs=[ref12] if n==213 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys12[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in twelfth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=213} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10 | {184} | held12)==list(range(1,214))
assert len([q for q in bank['questions'] if q['no']<=213])==180
thirteenth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q214-226.json').read_text())
keys13=dict(zip(range(214,227),'cdbdcdccdadbd'))
assert len(keys13)==13
assert thirteenth['status']==audit['status'] and thirteenth['source_pdf']==source
assert thirteenth['source_sha256']==audit['source_sha256']
assert thirteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert thirteenth['chapter']==chapter and thirteenth['bank_file']==name
assert thirteenth['source_question_span']==[214,226] and thirteenth['source_pdf_pages']==[274,275]
assert thirteenth['source_page_render_sha256']=={'274':'0dfddeb2b52b061cd11720b134dc0d41b830cbe69b3f1930b3e4a0d2747489ac','275':'fbc6cf21d4f8bf8fe084400bffa281e167dd471a47ea5d960d3b0c999dd8ac14'}
assert thirteenth['printed_key_pdf_page']==284 and thirteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert thirteenth['verified_printed_keys']=={str(n):keys13[n] for n in range(214,227)}
assert thirteenth['numbered_holds']=={}
refs13={217:'pdf-figures/biology-cell-cycle-dr-ali-v1-q217-dna-content.png',225:'pdf-figures/biology-cell-cycle-dr-ali-v1-q225-meiosis-stages.png'}
assert thirteenth['figures']=={refs13[217]:'b5b526c772b506bdec9c1e1b1eeb3b5493c81eb467312e95d4e52dcff8057d6b',refs13[225]:'4c08cbd3625ff7b95081de2d407ef27a907bd34383315f9b3c64eba9418a0126'}
for ref,digest in thirteenth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards13=[q for q in bank['questions'] if 214<=q['no']<=226]
assert [q['no'] for q in cards13]==list(range(214,227))
assert thirteenth['batch_questions_sha256']==sha(canon(cards13))=='e8f31a61f72cd951233140f998c3eb85be5ccb72fcc41fed945369c2f9c6d3c8'
assert [row['printed_question'] for row in thirteenth['published']]==[q['no'] for q in cards13]
for q,row in zip(cards13,thirteenth['published']):
    n=q['no'];page=274 if n<=220 else 275;imgs=[refs13[n]] if n in refs13 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys13[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in thirteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=226} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10 | {184} | held12)==list(range(1,227))
assert len([q for q in bank['questions'] if q['no']<=226])==193
fourteenth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q227-251.json').read_text())
keys14={227:'b',228:'b',229:'a',230:'d',231:'c',232:'c',233:'c',234:'b',235:'d',236:'c',237:'a',238:'d',239:'d',240:'a',241:'b',242:'b',243:'b',244:'a',245:'c',246:'d',247:'d',248:'a',249:'d',250:'a',251:'b'}
assert fourteenth['status']==audit['status'] and fourteenth['source_pdf']==source
assert fourteenth['source_sha256']==audit['source_sha256']
assert fourteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert fourteenth['chapter']==chapter and fourteenth['bank_file']==name
assert fourteenth['source_question_span']==[227,251] and fourteenth['source_pdf_pages']==[276,277]
assert fourteenth['source_page_render_sha256']=={'276':'93a13fbac02edcfec821a09bab5789175b20dff307d83e74ffb7c83c3d355383','277':'69e9265098401909c8e3e9064747ec2582c2b31503d7a296f39d451a0f051045'}
assert fourteenth['printed_key_pdf_page']==284 and fourteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fourteenth['verified_printed_keys']=={str(n):keys14[n] for n in range(227,252)}
held14={232,241}
assert list(fourteenth['numbered_holds'])==[str(n) for n in sorted(held14)]
assert sha(canon(fourteenth['numbered_holds']))=='3a6f37611476ed24328948e1297757d09b4a6767dcf30311963bd1528ba3d1d7'
for n in held14:
    h=fourteenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys14[n] and h['reason'] and h['source_pdf_pages']==[276 if n<=239 else 277]
ref14='pdf-figures/biology-cell-cycle-dr-ali-v1-q242-anaphase-options.png'
assert fourteenth['figures']=={ref14:'22f416cf426cf4916779ec108f4dd7e2ebdfab138dc44958e0db2942a1fc42c4'}
raw=(R/'images'/ref14).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fourteenth['figures'][ref14]
cards14=[q for q in bank['questions'] if 227<=q['no']<=251]
assert [q['no'] for q in cards14]==[n for n in range(227,252) if n not in held14]
assert fourteenth['batch_questions_sha256']==sha(canon(cards14))=='9fb1d7a903f39a5471c77ec52a3c49807a1b924064ffce64f2a42a84087c5b4f'
assert [row['printed_question'] for row in fourteenth['published']]==[q['no'] for q in cards14]
for q,row in zip(cards14,fourteenth['published']):
    n=q['no'];page=276 if n<=239 else 277;imgs=[ref14] if n==242 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys14[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fourteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=251} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10 | {184} | held12 | held14)==list(range(1,252))
assert len([q for q in bank['questions'] if q['no']<=251])==216
fifteenth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q252-275.json').read_text())
keys15={252:'b',253:'a',254:'d',255:'d',256:'d',257:'c',258:'b',259:'a',260:'c',261:'c',262:'a',263:'a',264:'d',265:'d',266:'c',267:'a',268:'b',269:'c',270:'a',271:'b',272:'a',273:'c',274:'a',275:'b'}
assert fifteenth['status']==audit['status'] and fifteenth['source_pdf']==source
assert fifteenth['source_sha256']==audit['source_sha256']
assert fifteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert fifteenth['chapter']==chapter and fifteenth['bank_file']==name
assert fifteenth['source_question_span']==[252,275] and fifteenth['source_pdf_pages']==[278,279]
assert fifteenth['source_page_render_sha256']=={'278':'2880ef6544a454b500c618393b3d0ce18dc16140436d96062363ab7acaa05d4e','279':'081e773e0aa8d5b4fc7cc2524463b31d0cd4c46243da41c74ca34f51f99aa2ca'}
assert fifteenth['printed_key_pdf_page']==284 and fifteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fifteenth['verified_printed_keys']=={str(n):keys15[n] for n in range(252,276)}
held15={259,266,267,271,274,275}
assert list(fifteenth['numbered_holds'])==[str(n) for n in sorted(held15)]
assert sha(canon(fifteenth['numbered_holds']))=='60d4e60a89a51bb4a630c61432f6699c0951e3f9996238d6a73f5ff302522ae7'
for n in held15:
    h=fifteenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys15[n] and h['reason'] and h['source_pdf_pages']==[278 if n<=264 else 279]
ref15='pdf-figures/biology-cell-cycle-dr-ali-v1-q255-dna-cycle.png'
assert fifteenth['figures']=={ref15:'ea58afd08667153d5a5a9bb2e5575f0f1cd045a51cbc283fc12959b9381cff8b'}
raw=(R/'images'/ref15).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fifteenth['figures'][ref15]
cards15=[q for q in bank['questions'] if 252<=q['no']<=275]
assert [q['no'] for q in cards15]==[n for n in range(252,276) if n not in held15]
assert fifteenth['batch_questions_sha256']==sha(canon(cards15))=='2f941ab6433b6d52f1675d6478879cfeb6c1127ba7e1eaf3974efc8b03fa3594'
assert [row['printed_question'] for row in fifteenth['published']]==[q['no'] for q in cards15]
for q,row in zip(cards15,fifteenth['published']):
    n=q['no'];page=278 if n<=264 else 279;imgs=[ref15] if n==255 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys15[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fifteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-265-280/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=275} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10 | {184} | held12 | held14 | held15)==list(range(1,276))
assert len([q for q in bank['questions'] if q['no']<=275])==234
sixteenth=json.loads((R/'review-data/biology-cell-cycle-dr-ali-v1-q276-310.json').read_text())
keys16={276:'b',277:'d',278:'c',279:'c',280:'d',281:'b',282:'a',283:'b',284:'c',285:'b',286:'a',287:'b',288:'c',289:'d',290:'a',291:'c',292:'c',293:'d',294:'b',295:'b',296:'b',297:'b',298:'b',299:'d',300:'b',301:'d',302:'a',303:'c',304:'a',305:'a',306:'b',307:'d',308:'a',309:'c',310:'c'}
assert sixteenth['status']=='CHAPTER-LEVEL SOURCE-VERIFIED REVIEW / PRODUCTION UNVERIFIED'
assert sixteenth['source_pdf']==source and sixteenth['source_sha256']==audit['source_sha256']
assert sixteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert sixteenth['chapter']==chapter and sixteenth['bank_file']==name
assert sixteenth['source_question_span']==[276,310] and sixteenth['source_pdf_pages']==[280,281,282,283]
assert sixteenth['source_page_render_sha256']=={'280':'7189a6dc5128d242eb722405f4938b55fd2d8a1ba561726a11f6832815bd5ad1','281':'b8c6af53c348d77862f445c74788dfcc8f10ab0f481665c7b02c824ffde2b275','282':'142bd4f2a59c773370a3b5e7cc2815353cec285ad3f5d0fc3fa7cbc175d3778e','283':'0e4dfda320898120c23136045c41487635f1c1016b0968a132e24bc5b56139f9'}
assert sixteenth['printed_key_pdf_page']==284 and sixteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert sixteenth['verified_printed_keys']=={str(n):keys16[n] for n in range(276,311)}
held16={278,282,299,300,302,304,306,308}
assert list(sixteenth['numbered_holds'])==[str(n) for n in sorted(held16)]
assert sha(canon(sixteenth['numbered_holds']))=='fa7ab43be37f0d27d47730c1e301c366beaa419de9b2836af90ee07eb528c806'
def page16(n):return 280 if n<=286 else 281 if n<=296 else 282 if n<=309 else 283
for n in held16:
    h=sixteenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys16[n] and h['reason'] and h['source_pdf_pages']==[page16(n)]
refs16={276:'pdf-figures/biology-cell-cycle-dr-ali-v1-q276-anaphase.png',293:'pdf-figures/biology-cell-cycle-dr-ali-v1-q293-294-dna-content.png',294:'pdf-figures/biology-cell-cycle-dr-ali-v1-q293-294-dna-content.png',296:'pdf-figures/biology-cell-cycle-dr-ali-v1-q296-dna-bars.png',298:'pdf-figures/biology-cell-cycle-dr-ali-v1-q298-plant-division.png'}
assert sixteenth['figures']=={'pdf-figures/biology-cell-cycle-dr-ali-v1-q276-anaphase.png':'c601f7fb8195fbb7ec0994bbb6467d0bbe3a93b5a8680486fab8387d075278db','pdf-figures/biology-cell-cycle-dr-ali-v1-q293-294-dna-content.png':'f596f14f46d9fc3d56e57279bdfe16ebf64bc9200198b6dd44c482e884677115','pdf-figures/biology-cell-cycle-dr-ali-v1-q296-dna-bars.png':'bab02b1fc22dbfda7df8aaaf7714732e23c2064a67507047f279390c766aea96','pdf-figures/biology-cell-cycle-dr-ali-v1-q298-plant-division.png':'22292492cd0c2ec5dc6dfac8871f3b213fb0178ab033d5e6c4498a8acd302e21'}
for ref,digest in sixteenth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards16=[q for q in bank['questions'] if 276<=q['no']<=310]
assert [q['no'] for q in cards16]==[n for n in range(276,311) if n not in held16]
assert sixteenth['batch_questions_sha256']==sha(canon(cards16))=='6671817022eaa292dcc699360093e8df7c2e7560cf869e65eea235bcad237c38'
assert [row['printed_question'] for row in sixteenth['published']]==[q['no'] for q in cards16]
for q,row in zip(cards16,sixteenth['published']):
    n=q['no'];pg=page16(n);imgs=[refs16[n]] if n in refs16 else []
    assert q['id']==q['qKey']==row['id']==f'cell-cycle-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys16[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==[pg]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in sixteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-{"265-280" if int(page)==280 else "281-296"}/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions']} | held | {32,56} | held4 | held5 | held6 | held7 | held8 | held9 | held10 | {184} | held12 | held14 | held15 | held16)==list(range(1,311))
assert len(bank['questions'])==261
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['chapterCounts']['Biology|Cell Cycle and Cell Division']==1236
assert name in idx['files']
print('PASS Volume 1 Cell Cycle Q1–Q310: 261 cards, forty-nine numbered holds; chapter reviewed, whole PDF incomplete')
