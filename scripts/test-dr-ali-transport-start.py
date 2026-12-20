#!/usr/bin/env python3
"""Guard the source-reviewed start of Volume 1 Chapter 11; unresolved cells remain unscored."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-transport-in-plants-dr-ali-ex1b.json'
ledger=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q1-29.json').read_text())
bank=json.loads((R/'data'/name).read_text())
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf';chapter='Transport in Plants'
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 11 · partial source-reviewed (Q1–Q29; eight holds excluded)'
assert ledger['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf']==source and ledger['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas']=={'281-296':'ad0df0ae196db1aee23a92ebb3946f830155401b','313-313':'699cf8bc23a3790ccbe6be2002e70ae0ab7d370f'}
assert ledger['chapter']==chapter and ledger['bank_file']==name
assert ledger['source_question_span']==[1,29] and ledger['source_pdf_pages']==[285,286,287]
assert ledger['source_page_render_sha256']=={'285':'8af2cfdf7c1f7a73171ded629fbeabdb05999c700d43d6f94e54f85dbf636db5','286':'30479d7c8c9cc31ba6878cdfb4f63baf1bda5d8f91e1c97829294e7a8bf139a7','287':'fe0a3d23a608c14b65ea721b61983e4e33c5a7f1a91c0e9498510c5ee3f21c4a'}
assert ledger['printed_key_pdf_page']==313 and ledger['printed_key_render_sha256']=='4d4695c813f864f2a53a30c1637116d0ca4498c89276dd8466eeee20c446c6f5'
keys={1:'b',2:'c',3:'d',4:'d',5:'a',6:'d',7:'c',8:'a',9:'a',10:'b',11:'d',12:'a',13:'d',14:'c',15:'b',16:'d',17:'d',18:'d',19:'d',20:'c',21:'d',22:'a',23:'a',24:'c',25:'b',26:'a',27:'b',28:'d',29:'b'}
assert ledger['verified_printed_keys']=={str(n):keys[n] for n in range(1,30)}
held={4,5,7,9,12,13,14,26}
assert list(ledger['numbered_holds'])==[str(n) for n in sorted(held)]
assert sha(canon(ledger['numbered_holds']))=='405114973e9103fd312296d46b9a935c95c37d9b93612ce7fd07472489a56a24'
def pages(n):return [285,286] if n==8 else [286,287] if n==19 else [285] if n<=7 else [286] if n<=18 else [287]
for n in held:
    h=ledger['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages(n) and h['printed_key']==keys[n] and h['reason']
assert ledger['figures']=={}
cards=bank['questions']
assert [q['no'] for q in cards]==[n for n in range(1,30) if n not in held]
assert ledger['batch_questions_sha256']==sha(canon(cards))=='878c6c94d7d9baba2e19ed6ac3a2a1c0d9526f79babc7dc68d276a9b44bdc91d'
assert [row['printed_question'] for row in ledger['published']]==[q['no'] for q in cards]
for q,row in zip(cards,ledger['published']):
    n=q['no'];pg=pages(n)[0]
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in ledger['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-313-313/pdf-page-0313.jpg'
if image.exists():assert sha(image.read_bytes())==ledger['printed_key_render_sha256']
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Transport in Plants']==21
print('PASS Volume 1 Transport in Plants Q1–Q29: 21 scored, eight numbered holds; remaining Q30–Q264 unreviewed')
