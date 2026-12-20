#!/usr/bin/env python3
"""Guard reviewed Dr. Ali Photosynthesis Q1–Q129 and explicit numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-photosynthesis-in-plants-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Photosynthesis in Plants'
bank = json.loads((R/'data'/name).read_text())
a = json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q1-19.json').read_text())
assert (bank['sourceId'], bank['sourcePdf'], bank['chapter'], bank['subject']) == ('dr-ali', source, chapter, 'Biology')
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 13 · partial source-reviewed (Q1–Q129; nineteen holds excluded)'
assert a['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_pdf'] == source and a['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert a['source_render_manifest_git_blob_shas'] == {
    '333-348': '518442c5d51fdabcecd8ddaee97631dcd6d1aa26',
    '364-364': 'f715e58da64de6703dba5e4cba8c09b204cf6f75',
}
assert a['chapter'] == chapter and a['bank_file'] == name
assert a['source_question_span'] == [1,19] and a['source_pdf_pages'] == [333,334]
assert a['source_page_render_sha256'] == {
    '333':'e703119c860a27505b45f0c33a6069d820366496e6e9dac206418b6243818b12',
    '334':'693e22d7a6b2c852f8a97d0b90499c41b1f236786b52001f5c0ae1a3c5c7e7c8',
}
assert a['printed_key_pdf_page'] == 364 and a['printed_key_render_sha256'] == 'd7fd078bd82f5b0963764da76ad0f1017016cea9cd4da858a445f95cb5d820f9'
keys = {1:'c',2:'d',3:'b',4:'d',5:'d',6:'a',7:'d',8:'a',9:'d',10:'d',11:'d',12:'d',13:'b',14:'c',15:'a',16:'d',17:'d',18:'a',19:'b'}
assert a['verified_printed_keys'] == {str(n):keys[n] for n in range(1,20)}
held = {2,9,11,19}
assert list(a['numbered_holds']) == [str(n) for n in sorted(held)]
assert sha(canon(a['numbered_holds'])) == '725152d86f7e225086b64ce93d37eec78805c98fd98175c4f86837d3735f0fd0'
page = lambda n: 333 if n<=12 else 334
for n in held:
    h=a['numbered_holds'][str(n)]
    assert h['source_pdf_pages'] == [page(n)] and h['printed_key'] == keys[n] and h['reason']
ref = 'pdf-figures/biology-photosynthesis-dr-ali-v1-q18-spectra.png'
assert a['figures'] == {ref:'c7afd2a9edf27a37ba8979c9080abf75fbd4719c08298001b1eeebe06b7be3d7'}
raw = (R/'images'/ref).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == a['figures'][ref]
cards = [q for q in bank['questions'] if q['no']<=19]
assert len(cards) == 15 and [q['no'] for q in cards] == [n for n in range(1,20) if n not in held]
assert a['batch_questions_sha256'] == sha(canon(cards)) == '0c280c936b478b58b11c89fc788a5efdad8e6a1d0e114c6b941788a3b4975623'
assert [row['printed_question'] for row in a['published']] == [q['no'] for q in cards]
for q,row in zip(cards,a['published']):
    n=q['no'];pg=page(n);imgs=[ref] if n==18 else []
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==[pg]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in a['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-364-364/pdf-page-0364.jpg'
if image.exists():assert sha(image.read_bytes())==a['printed_key_render_sha256']
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Photosynthesis in Plants']==276


second=json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q20-32.json').read_text())
keys2={20:'d',21:'b',22:'a',23:'d',24:'d',25:'b',26:'b',27:'d',28:'a',29:'c',30:'b',31:'a',32:'c'}
assert second['verified_printed_keys']=={str(n):keys2[n] for n in range(20,33)}
assert second['status']==a['status'] and second['source_pdf']==source and second['source_sha256']==a['source_sha256']
assert second['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert second['chapter']==chapter and second['bank_file']==name
assert second['source_question_span']==[20,32] and second['source_pdf_pages']==[335]
assert second['source_page_render_sha256']=={'335':'d0a306e3e0403717539c6ecc0b647564dbc9ca739fab42a73a6dba3906759357'}
assert second['printed_key_pdf_page']==364 and second['printed_key_render_sha256']==a['printed_key_render_sha256']
held2={22,25}
assert list(second['numbered_holds'])==[str(n) for n in sorted(held2)]
assert sha(canon(second['numbered_holds']))=='b5911e3d5dc3bede73f8d5864256ee612583c86e793b11f8f1176b4bf19c3151'
for n in held2:
    h=second['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==[335] and h['printed_key']==keys2[n] and h['reason']
assert second['figures']=={}
cards2=[q for q in bank['questions'] if 20<=q['no']<=32]
assert len(cards2)==11 and [q['no'] for q in cards2]==[n for n in range(20,33) if n not in held2]
assert second['batch_questions_sha256']==sha(canon(cards2))=='3b03cc3d201aea47edbf433816113e057501b0ceeb6faacffe482f5bee3016aa'
assert [row['printed_question'] for row in second['published']]==[q['no'] for q in cards2]
for q,row in zip(cards2,second['published']):
    n=q['no'];pg=335
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==[pg]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
image=R/'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-0335.jpg'
if image.exists():assert sha(image.read_bytes())==second['source_page_render_sha256']['335']
assert len([q for q in bank['questions'] if q['no']<=32])==26
assert sorted({q['no'] for q in bank['questions'] if q['no']<=32} | held | held2)==list(range(1,33))


third=json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q33-46.json').read_text())
keys3={33:'c',34:'c',35:'b',36:'a',37:'d',38:'c',39:'d',40:'d',41:'a',42:'c',43:'d',44:'d',45:'c',46:'a'}
assert third['verified_printed_keys']=={str(n):keys3[n] for n in range(33,47)}
assert third['status']==a['status'] and third['source_pdf']==source and third['source_sha256']==a['source_sha256']
assert third['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert third['chapter']==chapter and third['bank_file']==name
assert third['source_question_span']==[33,46] and third['source_pdf_pages']==[336]
assert third['source_page_render_sha256']=={'336':'ff4844a4b81bce6512d6bcbec7c2dee1d2bee4f079aae9f486c786c0e26d4a69'}
assert third['printed_key_pdf_page']==364 and third['printed_key_render_sha256']==a['printed_key_render_sha256']
held3={34,44,45,46}
assert list(third['numbered_holds'])==[str(n) for n in sorted(held3)]
assert sha(canon(third['numbered_holds']))=='04dd7ea26741d286f5039a7db6d7a3a01ab43bd67a83fcfaaddc53fedb2b656e'
for n in held3:
    h=third['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==[336] and h['printed_key']==keys3[n] and h['reason']
assert third['figures']=={}
cards3=[q for q in bank['questions'] if 33<=q['no']<=46]
assert len(cards3)==10 and [q['no'] for q in cards3]==[n for n in range(33,47) if n not in held3]
assert third['batch_questions_sha256']==sha(canon(cards3))=='0bf7c63c75c29b1120d4003505e18ca73d3011f57a9ac0f3e01fc25bce20dd7f'
assert [row['printed_question'] for row in third['published']]==[q['no'] for q in cards3]
for q,row in zip(cards3,third['published']):
    n=q['no'];pg=336
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==[pg]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
image=R/'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-0336.jpg'
if image.exists():assert sha(image.read_bytes())==third['source_page_render_sha256']['336']
assert len([q for q in bank['questions'] if q['no']<=46])==36
assert sorted({q['no'] for q in bank['questions'] if q['no']<=46} | held | held2 | held3)==list(range(1,47))


fourth=json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q47-62.json').read_text())
keys4={47:'c',48:'d',49:'d',50:'a',51:'c',52:'b',53:'d',54:'a',55:'c',56:'d',57:'d',58:'d',59:'b',60:'c',61:'d',62:'d'}
assert fourth['verified_printed_keys']=={str(n):keys4[n] for n in range(47,63)}
assert fourth['status']==a['status'] and fourth['source_pdf']==source and fourth['source_sha256']==a['source_sha256']
assert fourth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert fourth['chapter']==chapter and fourth['bank_file']==name
assert fourth['source_question_span']==[47,62] and fourth['source_pdf_pages']==[337,338]
assert fourth['source_page_render_sha256']=={'337':'3d01fe3849c7576140a6771cfd02e9cfb14a26d7186c3ceff952f30ef51c9abb','338':'b9c17403181a9ab7a1b8c50042fa72f20957fec2a87f4fc58f4d60d368089ed1'}
assert fourth['printed_key_pdf_page']==364 and fourth['printed_key_render_sha256']==a['printed_key_render_sha256']
held4={54,60}
assert list(fourth['numbered_holds'])==[str(n) for n in sorted(held4)]
assert sha(canon(fourth['numbered_holds']))=='09db8d7cd33553f40c3bf4b1751a417b249a1935b64fdcbe4ffe8ad4c176b94b'
def pages4(n):return [337,338] if n==62 else [337]
for n in held4:
    h=fourth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages4(n) and h['printed_key']==keys4[n] and h['reason']
assert fourth['figures']=={}
cards4=[q for q in bank['questions'] if 47<=q['no']<=62]
assert len(cards4)==14 and [q['no'] for q in cards4]==[n for n in range(47,63) if n not in held4]
assert fourth['batch_questions_sha256']==sha(canon(cards4))=='bb5973eb29746a65c3c6f3755972aa19746ab2f41d556993e12adc8391c957ee'
assert [row['printed_question'] for row in fourth['published']]==[q['no'] for q in cards4]
for q,row in zip(cards4,fourth['published']):
    n=q['no'];pp=pages4(n);pg=pp[0]
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pp
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fourth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert len([q for q in bank['questions'] if q['no']<=62])==50
assert sorted({q['no'] for q in bank['questions'] if q['no']<=62} | held | held2 | held3 | held4)==list(range(1,63))


fifth=json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q63-83.json').read_text())
keys5={63:'d',64:'c',65:'d',66:'d',67:'c',68:'a',69:'a',70:'d',71:'c',72:'b',73:'d',74:'b',75:'b',76:'d',77:'b',78:'a',79:'a',80:'a',81:'a',82:'b',83:'d'}
assert fifth['verified_printed_keys']=={str(n):keys5[n] for n in range(63,84)}
assert fifth['status']==a['status'] and fifth['source_pdf']==source and fifth['source_sha256']==a['source_sha256']
assert fifth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert fifth['chapter']==chapter and fifth['bank_file']==name
assert fifth['source_question_span']==[63,83] and fifth['source_pdf_pages']==[338,339]
assert fifth['source_page_render_sha256']=={'338':'b9c17403181a9ab7a1b8c50042fa72f20957fec2a87f4fc58f4d60d368089ed1','339':'f60bef9f2377963b0e61ff3f263bc3712f7311ce38b2aca4c3e94bfe3d5468e7'}
assert fifth['printed_key_pdf_page']==364 and fifth['printed_key_render_sha256']==a['printed_key_render_sha256']
held5={66,75}
assert list(fifth['numbered_holds'])==[str(n) for n in sorted(held5)]
assert sha(canon(fifth['numbered_holds']))=='7ac78e5521625e5382feab69ef704df1df0918d591972bbbd2bca14922865591'
def pages5(n):return [338] if n<=72 else [338,339] if n==73 else [339]
for n in held5:
    h=fifth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages5(n) and h['printed_key']==keys5[n] and h['reason']
assert fifth['figures']=={}
cards5=[q for q in bank['questions'] if 63<=q['no']<=83]
assert len(cards5)==19 and [q['no'] for q in cards5]==[n for n in range(63,84) if n not in held5]
assert fifth['batch_questions_sha256']==sha(canon(cards5))=='e1ecc6568412d0547d9fc221595222f557c17bf836732305999e7bb8f28d4291'
assert [row['printed_question'] for row in fifth['published']]==[q['no'] for q in cards5]
for q,row in zip(cards5,fifth['published']):
    n=q['no'];pp=pages5(n);pg=pp[0]
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pp
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fifth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert len([q for q in bank['questions'] if q['no']<=83])==69
assert sorted({q['no'] for q in bank['questions'] if q['no']<=83} | held | held2 | held3 | held4 | held5)==list(range(1,84))


sixth=json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q84-104.json').read_text())
keys6={84:'d',85:'d',86:'b',87:'d',88:'d',89:'d',90:'d',91:'b',92:'a',93:'a',94:'a',95:'d',96:'a',97:'a',98:'c',99:'a',100:'a',101:'a',102:'b',103:'d',104:'d'}
assert sixth['verified_printed_keys']=={str(n):keys6[n] for n in range(84,105)}
assert sixth['status']==a['status'] and sixth['source_pdf']==source and sixth['source_sha256']==a['source_sha256']
assert sixth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert sixth['chapter']==chapter and sixth['bank_file']==name
assert sixth['source_question_span']==[84,104] and sixth['source_pdf_pages']==[339,340,341]
assert sixth['source_page_render_sha256']=={'339':'f60bef9f2377963b0e61ff3f263bc3712f7311ce38b2aca4c3e94bfe3d5468e7','340':'b3710805cd05ef8b016f6c2b0584840355745bd4a5002eef2bc0e25305bde330','341':'94d80f8791a5cd61e5665ea561395ad272e6da74273f470ad91c0fd783e46ed7'}
assert sixth['printed_key_pdf_page']==364 and sixth['printed_key_render_sha256']==a['printed_key_render_sha256']
held6={84,91,93,99}
assert list(sixth['numbered_holds'])==[str(n) for n in sorted(held6)]
assert sha(canon(sixth['numbered_holds']))=='d2f52804e5f31592ae9337955a80f69dca42df2092a5fcdf761bd4675dda33f0'
def pages6(n):return [339,340] if n==84 else [340,341] if n==92 else [340] if n<=91 else [341]
for n in held6:
    h=sixth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages6(n) and h['printed_key']==keys6[n] and h['reason']
assert sixth['figures']=={}
cards6=[q for q in bank['questions'] if 84<=q['no']<=104]
assert len(cards6)==17 and [q['no'] for q in cards6]==[n for n in range(84,105) if n not in held6]
assert sixth['batch_questions_sha256']==sha(canon(cards6))=='08332661b93c4f0f6f7d9d295acd686db7f1b8dc1d342bb117d0838a3f91bbbe'
assert [row['printed_question'] for row in sixth['published']]==[q['no'] for q in cards6]
for q,row in zip(cards6,sixth['published']):
    n=q['no'];pp=pages6(n);pg=pp[0]
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys6[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pp
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in sixth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert len([q for q in bank['questions'] if q['no']<=104])==86
assert sorted({q['no'] for q in bank['questions'] if q['no']<=104} | held | held2 | held3 | held4 | held5 | held6)==list(range(1,105))


seventh=json.loads((R/'review-data/biology-photosynthesis-dr-ali-v1-q105-129.json').read_text())
keys7={105:'c',106:'d',107:'d',108:'d',109:'b',110:'b',111:'b',112:'c',113:'b',114:'b',115:'a',116:'d',117:'c',118:'b',119:'d',120:'c',121:'b',122:'b',123:'d',124:'b',125:'b',126:'c',127:'c',128:'d',129:'d'}
assert seventh['verified_printed_keys']=={str(n):keys7[n] for n in range(105,130)}
assert seventh['status']==a['status'] and seventh['source_pdf']==source and seventh['source_sha256']==a['source_sha256']
assert seventh['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert seventh['chapter']==chapter and seventh['bank_file']==name
assert seventh['source_question_span']==[105,129] and seventh['source_pdf_pages']==[341,342,343]
assert seventh['source_page_render_sha256']=={'341':'94d80f8791a5cd61e5665ea561395ad272e6da74273f470ad91c0fd783e46ed7','342':'4e4325cced57d146698827c04b7cc8a54d7410ab05e9a6efd8ae431e8f5e1719','343':'e8277d1cafa243b87b77a56e841cc457391a9f80816e17f015f49e5444d23022'}
assert seventh['printed_key_pdf_page']==364 and seventh['printed_key_render_sha256']==a['printed_key_render_sha256']
held7={112}
assert list(seventh['numbered_holds'])==['112']
assert sha(canon(seventh['numbered_holds']))=='89e154287c4c3dd65a155c0d2f146bfac0a6a465e4fe7db34b349f72a9e2745b'
assert seventh['numbered_holds']['112']['source_pdf_pages']==[342] and seventh['numbered_holds']['112']['printed_key']=='c' and seventh['numbered_holds']['112']['reason']
def pages7(n):return [341,342] if n==105 else [342,343] if n==117 else [342] if n<=116 else [343]
assert seventh['figures']=={}
cards7=[q for q in bank['questions'] if 105<=q['no']<=129]
assert len(cards7)==24 and [q['no'] for q in cards7]==[n for n in range(105,130) if n not in held7]
assert seventh['batch_questions_sha256']==sha(canon(cards7))=='4c3e3f06cbce2626691a7f4276af7b41bf1cc0641c70fd0c5936af63d36a8f54'
assert [row['printed_question'] for row in seventh['published']]==[q['no'] for q in cards7]
for q,row in zip(cards7,seventh['published']):
    n=q['no'];pp=pages7(n);pg=pp[0]
    assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys7[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pp
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in seventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-333-348/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert len(bank['questions'])==110
assert sorted({q['no'] for q in bank['questions']} | held | held2 | held3 | held4 | held5 | held6 | held7)==list(range(1,130))
print('PASS Volume 1 Photosynthesis Q1–Q129: 110 scored, nineteen numbered holds; Q130–Q296 unreviewed')
