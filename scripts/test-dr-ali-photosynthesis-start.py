#!/usr/bin/env python3
"""Guard reviewed Dr. Ali Photosynthesis Q1–Q296 and explicit numbered holds."""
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
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 13 · complete chapter-numbering review (Q1–Q296; sixty-one holds excluded)'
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
assert name in index['files'] and index['chapterCounts']['Biology|Photosynthesis in Plants']==1389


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
assert len([q for q in bank['questions'] if q['no']<=129])==110
assert sorted({q['no'] for q in bank['questions'] if q['no']<=129} | held | held2 | held3 | held4 | held5 | held6 | held7)==list(range(1,130))


# Later bounded batches share a uniform guard rather than duplicating the
# card/key/figure/source assertions; each digest below is independently pinned.
def check_batch(filename, lo, hi, keys, held_numbers, pages, page_digests, hold_digest, card_digest, figure_digests):
    ledger=json.loads((R/'review-data'/filename).read_text())
    assert ledger['status']==('COMPLETE CHAPTER-NUMBERING SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED' if lo==286 else a['status']) and ledger['source_pdf']==source and ledger['source_sha256']==a['source_sha256']
    assert ledger['source_render_manifest_git_blob_shas']==({**a['source_render_manifest_git_blob_shas'], '349-363':'f609416e20fcc03154b031451851e0dc4e6ab923'} if lo>=175 else a['source_render_manifest_git_blob_shas'])
    assert ledger['chapter']==chapter and ledger['bank_file']==name
    assert ledger['source_question_span']==[lo,hi] and ledger['source_pdf_pages']==sorted(page_digests)
    assert ledger['source_page_render_sha256']=={str(n):digest for n,digest in page_digests.items()}
    assert ledger['printed_key_pdf_page']==364 and ledger['printed_key_render_sha256']==a['printed_key_render_sha256']
    assert ledger['verified_printed_keys']=={str(n):keys[n] for n in range(lo,hi+1)}
    assert list(ledger['numbered_holds'])==[str(n) for n in sorted(held_numbers)]
    assert sha(canon(ledger['numbered_holds']))==hold_digest
    for n in held_numbers:
        h=ledger['numbered_holds'][str(n)]
        assert h['source_pdf_pages']==pages(n) and h['printed_key']==keys[n] and h['reason']
    assert ledger['figures']==figure_digests
    for ref,digest in figure_digests.items():
        raw=(R/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    cards=[q for q in bank['questions'] if lo<=q['no']<=hi]
    assert len(cards)==hi-lo+1-len(held_numbers)
    assert [q['no'] for q in cards]==[n for n in range(lo,hi+1) if n not in held_numbers]
    assert ledger['batch_questions_sha256']==sha(canon(cards))==card_digest
    assert [row['printed_question'] for row in ledger['published']]==[q['no'] for q in cards]
    for q,row in zip(cards,ledger['published']):
        n=q['no'];pp=pages(n);pg=pp[0]
        assert q['id']==q['qKey']==row['id']==f'photosynthesis-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pp
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==chapter and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and all(img in figure_digests for img in q['img'])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for pg,digest in page_digests.items():
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-{"349-363" if pg>=349 else "333-348"}/pdf-page-{pg:04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    return held_numbers

held8=check_batch('biology-photosynthesis-dr-ali-v1-q130-141.json',130,141,
    {130:'b',131:'d',132:'d',133:'b',134:'c',135:'c',136:'d',137:'a',138:'d',139:'b',140:'b',141:'d'},
    {131,141},lambda n:[343,344] if n==130 else [344],
    {343:'e8277d1cafa243b87b77a56e841cc457391a9f80816e17f015f49e5444d23022',344:'61ebb9782e62dc86de7a4307cca4441c1af2703eb4937ae714970cde136f3496'},
    '7738e4e586a647382dad01360738eb3ad011b51603be9b8b8067d9616b0a376c',
    '090be8581a2219cdf2ff139f8b514844de9c3a768185ec1db03a62abee5d33a3',{})
held9=check_batch('biology-photosynthesis-dr-ali-v1-q142-159.json',142,159,
    {142:'c',143:'b',144:'b',145:'c',146:'d',147:'d',148:'a',149:'b',150:'d',151:'d',152:'a',153:'d',154:'b',155:'a',156:'a',157:'c',158:'a',159:'a'},
    {143,146,147,158},lambda n:[345] if n<=154 else [346],
    {345:'dd04161b3943d7de50d503697abdeab977ae75c9f1ede07f3fd5fbd2e01ed653',346:'4f4f80d12b73525b63bdd0dd4caefa4f760788f1ae05cbfc846b2e81db8ae097'},
    '78b791e7e4426d2930530bc3d23d97d266e0f7765d29515d39110ed16cca590c',
    '9bfb7d0dfc3c8e88c3d455c273ba0563e3c869ccd9ef6d1a70d3e84391110083',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q155-c4-match.png':'759363999ed15640a1ec555b5acf46bfb4dffcbc5dba3eb7ee07b6578a887444',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q156-chloroplast.png':'81be805280ef64fc8b33d7ad734be0f33b96fe5e6c75a2e73ef9704bb138f6bf',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q157-chloroplast.png':'97fa76c49389b7a5143c3e35eb5bbfdaea409a7a27bb45f68d179ab9eb9bd70b',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q159-calvin-cycle.png':'0dc73bf9e3a6efb357e96b5f0d235386a5e7a182756917cb3bb9ab5b87cbc772'})
held10=check_batch('biology-photosynthesis-dr-ali-v1-q160-174.json',160,174,
    {160:'c',161:'d',162:'d',163:'c',164:'a',165:'a',166:'a',167:'a',168:'d',169:'b',170:'c',171:'d',172:'d',173:'d',174:'c'},
    {162,164,165,166,172,174},lambda n:[347,348] if n==165 else [347] if n<=165 else [348],
    {347:'f7499293e169ff155e1ddb77ff2f2659e58dcb28d53c45f194e13e78a3f1814e',348:'5be56d873c5d6e6acbce2679715d78a18b2353ca1b97726617f44c4ae7fd769a'},
    'c0760c43b38bb1824a097273dbe68bd61fb9b3449ed013b648d295113129f0cf',
    '64e203b07f0f00709b06c0f880af7209959b1ff77d6ef42199a0557e40771978',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q160-chloroplast-inputs.png':'3878002c72330692c8b7d4fd8f730cd0674c233a8fde5306cd4b27197b771e0c'})
assert len([q for q in bank['questions'] if q['no']<=174])==143
assert sorted({q['no'] for q in bank['questions'] if q['no']<=174} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10)==list(range(1,175))
held11=check_batch('biology-photosynthesis-dr-ali-v1-q175-189.json',175,189,
    {175:'b',176:'a',177:'b',178:'b',179:'a',180:'b',181:'a',182:'c',183:'b',184:'d',185:'c',186:'d',187:'a',188:'a',189:'d'},
    {176,177,178,182},lambda n:[349,350] if n==182 else [350,351] if n==188 else [349] if n<=182 else [350] if n<=188 else [351],
    {349:'2aaf1e5238c9a682ea45236e6187427349e1fdd097be75528a6b7ddfe498b837',350:'a5b929aaf273ec176408ae5bda8c2cc6488a59babbf5d05794ed59cc23ec207f',351:'a64b963d97d20ced09fddce23ed30d664f033a061498230443d5b92235e9a08f'},
    'a0e0c7fc4dd35ce5c56f408c5a3876bb2bfd78460edec1be080b70aff5a28f24',
    '9ca72a734812e2f0d1d6c610a40a0216e2fd4340382b0eaeb925ce678d68e329',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q175-light-curve.png':'8a200aaec2ab7629f2aa9ed0550a44f0741d4b9911b8dda6c8ef94eb1e078a9b',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q185-calvin-cycle.png':'468abfd06329425e35651b131640bd0fe1b4e0d4092eb997e8a66429393c11ff',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q188-ph-gradient.png':'e45abe2166d8fcae7bb894991e4f9e6f4ed055242911fa9461a4a21f7e2c53d7',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q189-chemiosmosis.png':'4e3c21a2fafb4c44ce9dcd1c9ba79afa3770841719fe28d648d015f5cd67712e'})
assert len([q for q in bank['questions'] if q['no']<=189])==154
assert sorted({q['no'] for q in bank['questions'] if q['no']<=189} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11)==list(range(1,190))
held12=check_batch('biology-photosynthesis-dr-ali-v1-q190-196.json',190,196,
    {190:'c',191:'a',192:'c',193:'b',194:'a',195:'c',196:'d'},
    {193,194},lambda n:[351,352] if n==190 else [352] if n<=194 else [353],
    {351:'a64b963d97d20ced09fddce23ed30d664f033a061498230443d5b92235e9a08f',352:'02dfa1b807a27e8f5c92e8e0524674548ee3c615379e96b909702759976792ae',353:'a02b4aed1118981ffeca2d70a74c0a2f5d37f2f8d76ef4518781bfe361883a4e'},
    '2051844bf87dcbb58cfbc1012a4147c63a3b539a9229b0457a826ea50534cb2f',
    'b9034a43d619fd5163a790231c897a70f66da0289b48d6fae2eacbd5677804fc',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q190-light-dark-graph.png':'b98328b29489128a44ac381db5a75610e00ac70c781c12199e1f4d2c5af2ef2b',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q191-calvin-cycle.png':'cdd475dfcfdf2fc770c3f5d558d73882f7cf74dbfff07e9a826f2a4302816410',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q195-c4-pathway.png':'bf1443cdefe70e8d7a787babb084e546574bfb5e875e81f4a017ecda5a430bd9',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q196-light-pathway.png':'8350a079b96e0b1dc7d31d73364aae6961263bc583e69099675be973defaa504'})
assert len([q for q in bank['questions'] if q['no']<=196])==159
assert sorted({q['no'] for q in bank['questions'] if q['no']<=196} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12)==list(range(1,197))
held13=check_batch('biology-photosynthesis-dr-ali-v1-q197-205.json',197,205,
    {197:'b',198:'d',199:'c',200:'a',201:'c',202:'d',203:'c',204:'b',205:'d'},
    {198,203,204},lambda n:[354],
    {354:'bcde6b3636c6ef65b01b21d31c08d8cb701a1266012943cf889c757cc9d2881a'},
    '2e5ab499a7e913204c4adbd1e8421f08f9c8210a25e880721ac3da94ab7577a6',
    '117529620045179ab3b242ec1188cbdd3332a23e1973cede2801296d7c453d6b',{})
assert len([q for q in bank['questions'] if q['no']<=205])==165
assert sorted({q['no'] for q in bank['questions'] if q['no']<=205} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12 | held13)==list(range(1,206))
held14=check_batch('biology-photosynthesis-dr-ali-v1-q206-214.json',206,214,
    {206:'b',207:'d',208:'b',209:'a',210:'c',211:'d',212:'d',213:'a',214:'b'},
    {207,210,211,213},lambda n:[355],
    {355:'9e1069ba5f0d98e02c9bf3c4e8d5d2f170727ff44622e62335455b05cbb281f9'},
    '20f609a5aba837a9c8972c62aaad09cc4e1882ad9f331bef8b1dec8af9c74708',
    'a2d168f2ae19f22cbd3cd62a966ce9fb9d7bbff01a31e38f566f83b5fef3bc90',{})
assert len([q for q in bank['questions'] if q['no']<=214])==170
assert sorted({q['no'] for q in bank['questions'] if q['no']<=214} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12 | held13 | held14)==list(range(1,215))
held15=check_batch('biology-photosynthesis-dr-ali-v1-q215-228.json',215,228,
    {215:'a',216:'d',217:'a',218:'c',219:'d',220:'b',221:'a',222:'c',223:'c',224:'d',225:'c',226:'c',227:'a',228:'a'},
    {218},lambda n:[355,356] if n==215 else [356],
    {355:'9e1069ba5f0d98e02c9bf3c4e8d5d2f170727ff44622e62335455b05cbb281f9',356:'63af36de2198a062c10ca289415ddd46ac9dc02e26e25d3fb9ff49afd5af544e'},
    'fb5f6ab0d6366f68a9026b86a9a73b0b86d1c3469db19a244bc550a34ed24f02',
    '989d14d261048bfc8ac92a2db26dacae424e5ba009f4c8628b6c064fdb57f8e0',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q215-light-graphs-ab.png':'4aceb0dad231f4b39f69daaf4b84cf1694286af1d2149bebf99ed485a13fda7e',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q215-light-graphs-cd.png':'c0b83b972762a0e1f9122d354815086ee0e9d2c1d661ab9a25c8dda039d6bc43'})
assert len([q for q in bank['questions'] if q['no']<=228])==183
assert sorted({q['no'] for q in bank['questions'] if q['no']<=228} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12 | held13 | held14 | held15)==list(range(1,229))
held16=check_batch('biology-photosynthesis-dr-ali-v1-q229-238.json',229,238,
    {229:'a',230:'d',231:'c',232:'d',233:'b',234:'d',235:'a',236:'b',237:'a',238:'c'},
    {231,237},lambda n:[357],
    {357:'4b82ed01cee67eb17081d67868afd643bccac454ac2e27a4ad73fbe4e6354efe'},
    '82d1c31b03e9e84e6f70a43950b7d08ce17555404475bdcc164e69ca00c1c2c2',
    'bc38627d5f889bc38152d73fc8ae8e4dc41741938bed812f22ec3fcad9c22bbb',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q232-priestley-bell-jars.png':'c26f07fa54c99eedc73188d6213137d350c2b49ec78ab760c0b3c4551c132b89'})
assert len([q for q in bank['questions'] if q['no']<=238])==191
assert sorted({q['no'] for q in bank['questions'] if q['no']<=238} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12 | held13 | held14 | held15 | held16)==list(range(1,239))
held17=check_batch('biology-photosynthesis-dr-ali-v1-q239-248.json',239,248,
    {239:'a',240:'c',241:'d',242:'d',243:'a',244:'c',245:'b',246:'d',247:'a',248:'a'},
    {246,247},lambda n:[358],
    {358:'739907ba92f7329025ad002ba6415f0dbd8cb6ae24f9ce8e2019461033bf14d0'},
    '0a588a332c155f073e6eb3710af924c04394d154bb1a28031834b88fcf1bc585',
    '075ae62314820602986ba5806f631642906f7c1b2d563735daa3e37c8f3edf81',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q241-electron-flow.png':'35fd20da44f30c68b9ba425627872f55d9c0fca661fcee64c2700bcac9d48cde'})
assert len([q for q in bank['questions'] if q['no']<=248])==199
assert sorted({q['no'] for q in bank['questions'] if q['no']<=248} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12 | held13 | held14 | held15 | held16 | held17)==list(range(1,249))
held18=check_batch('biology-photosynthesis-dr-ali-v1-q249-261.json',249,261,
    {249:'c',250:'b',251:'c',252:'d',253:'d',254:'b',255:'b',256:'b',257:'a',258:'a',259:'b',260:'d',261:'a'},
    {251,254,258,259},lambda n:[359],
    {359:'509a78d86d4b876f2c10e63cc8bff086b9090f0cd24d1bfb87d0f008f07ad6e1'},
    'faf31b1eeabb75b0542850c4e441c83c37c60f4c83c6d8e09b64312a0b8319bb',
    'e300004a0a11c8206a40ac89b1d62aa5796fe0db53432f5b8a0cb584c68c2a5f',{})
assert len([q for q in bank['questions'] if q['no']<=261])==208
assert sorted({q['no'] for q in bank['questions'] if q['no']<=261} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10 | held11 | held12 | held13 | held14 | held15 | held16 | held17 | held18)==list(range(1,262))
held19=check_batch('biology-photosynthesis-dr-ali-v1-q262-271.json',262,271,
    {262:'c',263:'b',264:'b',265:'a',266:'c',267:'a',268:'d',269:'d',270:'b',271:'a'},
    {266,269,270},lambda n:[360],
    {360:'069ef0f8ce738e4fef24c5a80b6d217b954d16fbec46c1f2d663eff8bd57b084'},
    'f917fd722e0a954f4cf818af7bafe29ecf73c88db503a0065af2ccd2fc672328',
    '398018097e1c5d143bb2ec50ffccf5e3dfea98790a99dc656eeaf052f0daf68f',{})
held20=check_batch('biology-photosynthesis-dr-ali-v1-q272-280.json',272,280,
    {272:'d',273:'b',274:'b',275:'a',276:'b',277:'c',278:'d',279:'c',280:'c'},
    {274,277,279},lambda n:[361],
    {361:'c2a9472c8c062e91a1d5fb565183e647c6b4905bc5340745ad0f3c9fe04749e2'},
    '8b9e31d135f5a4f0fe8ce13ca361aa447959bbdd22e71fee74ab9457ff6d7e23',
    'fc9736208bfaf6b0173dfbf72725b659cbe802e6e032a18d5490103270d86016',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q276-compensation-point.png':'0d9d75e8a03ad818f59aaa5962cb79daec22ee908263e1609111cde4bd332da0'})
held21=check_batch('biology-photosynthesis-dr-ali-v1-q281-285.json',281,285,
    {281:'b',282:'a',283:'b',284:'a',285:'a'},
    {281},lambda n:[362,363] if n==285 else [362],
    {362:'814c24f2de5efa2e20ce0457086aa8997f1ea124e178e89f91dab54798c41588',363:'7047663cd94697efb5d22f6881d19e11cd1399eb0a90410133c60663735d3e7d'},
    '47a7788a39deddd72cf12115816a461c7f7f70dfea0ac731481e00a0af2e51ad',
    '5c2fb23d972910130dac3f32ec2a8786109dfc9b14952631bdb546408a67e6d5',
    {'pdf-figures/biology-photosynthesis-dr-ali-v1-q284-calvin-stages.png':'21d2ef620e591023be92e82f132d1dcafc3bc280cc08e414f006404a1314b552',
     'pdf-figures/biology-photosynthesis-dr-ali-v1-q285-light-dark-labels.png':'20dce0a72936943067c48a50d60495195b2bda2b8a6222738417112459753648'})
held22=check_batch('biology-photosynthesis-dr-ali-v1-q286-296.json',286,296,
    {286:'b',287:'d',288:'a',289:'c',290:'b',291:'d',292:'b',293:'b',294:'c',295:'d',296:'a'},
    {294},lambda n:[363],
    {363:'7047663cd94697efb5d22f6881d19e11cd1399eb0a90410133c60663735d3e7d'},
    'c6d1f45e9b0143e972a8b02ef16adc2058baa6e19fd8882c5c9f659bf5a7628c',
    '3b98061d17d944473b16a90cbf23c9e94f0b184495977899651c3bb30aa6919d',{})
all_held=held|held2|held3|held4|held5|held6|held7|held8|held9|held10|held11|held12|held13|held14|held15|held16|held17|held18|held19|held20|held21|held22
assert len(bank['questions'])==235 and len(all_held)==61
assert sorted({q['no'] for q in bank['questions']} | all_held)==list(range(1,297))
assert not ({q['no'] for q in bank['questions']} & all_held)
print('PASS Volume 1 Photosynthesis Q1–Q296: 235 scored, sixty-one individually numbered holds; complete chapter-numbering review, production unverified')
