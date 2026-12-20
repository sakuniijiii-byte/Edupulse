#!/usr/bin/env python3
"""Guard reviewed Dr. Ali Photosynthesis Q1–Q62 and explicit numbered holds."""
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
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 13 · partial source-reviewed (Q1–Q62; twelve holds excluded)'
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
assert name in index['files'] and index['chapterCounts']['Biology|Photosynthesis in Plants']==216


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
assert len(bank['questions'])==50
assert sorted({q['no'] for q in bank['questions']} | held | held2 | held3 | held4)==list(range(1,63))
print('PASS Volume 1 Photosynthesis Q1–Q62: 50 scored, twelve numbered holds; Q63–Q296 unreviewed')
