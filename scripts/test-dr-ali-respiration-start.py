#!/usr/bin/env python3
"""Guard source/key-reviewed Dr. Ali Respiration in Plants Q1–Q26 and holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-respiration-in-plants-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Respiration in Plants'
bank = json.loads((R/'data'/name).read_text())
a = json.loads((R/'review-data/biology-respiration-dr-ali-v1-q1-26.json').read_text())
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject']) == ('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 14 · partial source-reviewed (Q1–Q37; six holds excluded)'
assert a['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_pdf'] == source and a['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert a['source_render_manifest_git_blob_shas'] == {'365-380':'056f0407b7c27682fb608bba4f2477b2d9c3df14','381-385':'ddbdac792382af2beda94cbd6aecfd6920e2f50e'}
assert a['chapter'] == chapter and a['bank_file'] == name
assert a['source_question_span'] == [1,26] and a['source_pdf_pages'] == [365,366,367]
assert a['source_page_render_sha256'] == {'365':'18abf34d87b71b00c165e86a0dd7b13dce555e9981c1399ea547211bbe3cf0aa','366':'59c67c492bbdda9f983a8098b29c0c3371ad85dd20bfafa7d6e03ac0d013ec0c','367':'21dd5dc13bf9f08b67b02297464236bdaf53acb9c0bac94fe90e6ead0f22ed02'}
assert a['printed_key_pdf_page'] == 385 and a['printed_key_render_sha256'] == '5b46b265a83ac98c81f4353a16c8856ca7f4fd12ae091e1bbcdaabebf05350c8'
keys = {1:'d',2:'d',3:'a',4:'c',5:'d',6:'d',7:'c',8:'d',9:'d',10:'b',11:'d',12:'a',13:'d',14:'b',15:'d',16:'d',17:'d',18:'d',19:'c',20:'c',21:'a',22:'b',23:'d',24:'b',25:'c',26:'c'}
assert a['verified_printed_keys'] == {str(n):keys[n] for n in range(1,27)}
held = {6,7,9,13,16}
assert list(a['numbered_holds']) == [str(n) for n in sorted(held)]
assert sha(canon(a['numbered_holds'])) == 'cd39671122d358d8e3047dd0e6df8d8026a525b1c1a60f344edf060e15900648'
def pages(n): return [365,366] if n==14 else [366,367] if n==26 else [365] if n<=13 else [366]
for n in held:
    h=a['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages(n) and h['printed_key']==keys[n] and h['reason']
assert a['figures']=={}
cards=[q for q in bank['questions'] if q['no']<=26]
assert len(cards)==21 and [q['no'] for q in cards]==[n for n in range(1,27) if n not in held]
assert a['batch_questions_sha256']==sha(canon(cards))=='742d458f14265dcdd6690b741f8bedbc85bc5ed98568407be7ed3540f407ba8f'
assert [row['printed_question'] for row in a['published']]==[q['no'] for q in cards]
for q,row in zip(cards,a['published']):
    n=q['no'];pp=pages(n)
    assert q['id']==q['qKey']==row['id']==f'respiration-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pp[0] and q['sourcePages']==row['pdf_pages']==pp
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in a['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-365-380/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-381-385/pdf-page-0385.jpg'
if image.exists():assert sha(image.read_bytes())==a['printed_key_render_sha256']
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Respiration in Plants']==153
second=json.loads((R/'review-data/biology-respiration-dr-ali-v1-q27-37.json').read_text())
keys2={27:'a',28:'d',29:'b',30:'a',31:'d',32:'c',33:'a',34:'d',35:'a',36:'b',37:'c'}
assert second['verified_printed_keys']=={str(n):keys2[n] for n in range(27,38)}
assert second['status']==a['status'] and second['source_pdf']==source and second['source_sha256']==a['source_sha256']
assert second['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert second['chapter']==chapter and second['bank_file']==name
assert second['source_question_span']==[27,37] and second['source_pdf_pages']==[367]
assert second['source_page_render_sha256']=={'367':a['source_page_render_sha256']['367']}
assert second['printed_key_pdf_page']==385 and second['printed_key_render_sha256']==a['printed_key_render_sha256']
assert list(second['numbered_holds'])==['29']
assert sha(canon(second['numbered_holds']))=='348f655e31036bb524a7842d31ccb155a225bae090e0175ea2fc80db6ff27e57'
assert second['numbered_holds']['29']['source_pdf_pages']==[367] and second['numbered_holds']['29']['printed_key']=='b' and second['numbered_holds']['29']['reason']
assert second['figures']=={}
cards2=[q for q in bank['questions'] if 27<=q['no']<=37]
assert len(cards2)==10 and [q['no'] for q in cards2]==[n for n in range(27,38) if n!=29]
assert second['batch_questions_sha256']==sha(canon(cards2))=='4e3b502e359b9f6262a1165de0bae72a9a3fc9a9d1c3cf8f65fdd28a307aaeaa'
assert [row['printed_question'] for row in second['published']]==[q['no'] for q in cards2]
for q,row in zip(cards2,second['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'respiration-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==367 and q['sourcePages']==row['pdf_pages']==[367]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert len(bank['questions'])==31
assert sorted({q['no'] for q in bank['questions']}|held|{29})==list(range(1,38))
print('PASS Volume 1 Respiration Q1–Q37: 31 scored, six numbered holds; Q38–Q192 unreviewed')
