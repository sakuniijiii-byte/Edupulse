#!/usr/bin/env python3
"""Guard the source-checked beginning of Dr. Ali Volume 2 Chapter 6."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-molecular-basis-of-inheritance-dr-ali-ex1.json'
bank = json.loads((ROOT / 'data' / name).read_text())
audit = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q1-13.json').read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_sha = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
page_sha = '5a38fcca3320e4f87d89bb991de875c7908c8d8221c76e5be37e0b34bc04ccd2'
key_sha = '13c74953b846eaf0dfc747838abc9ecb3c5725956e859abc9b9b19d2d083b2fd'
keys = dict(zip(map(str, range(1, 14)), 'ccbaddddbacba'))
assert len(keys) == 13
assert bank['sourceId'] == 'dr-ali' and bank['chapter'] == 'Molecular Basis of Inheritance'
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 6 · source-reviewed (Q1–Q80; 19 holds excluded)'
assert bank['sourcePdf'] == audit['source_pdf'] == source and audit['source_sha256'] == source_sha
assert audit['source_render_manifest_git_blob_sha'] == '5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit['key_render_manifest_git_blob_sha'] == 'ea0b92c7d69292f4803707e1fc9b13453d682260'
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_question_span'] == [1, 13] and audit['source_pdf_pages'] == [109]
assert audit['source_page_render_sha256'] == {'109': page_sha}
assert audit['printed_key_pdf_page'] == 149 and audit['printed_key_render_sha256'] == key_sha
assert audit['verified_printed_keys'] == keys
assert list(audit['numbered_holds']) == ['1', '6', '11'] and all(audit['numbered_holds'].values())
assert audit['figures'] == {}
questions = bank['questions']
assert [q['no'] for q in questions] == [n for n in range(1, 81) if n not in (1, 6, 11, 17, 27, 28, 29, 30, 33, 34, 44, 46, 50, 56, 57, 61, 64, 66, 69)]
assert sha(canon([q for q in questions if q['no'] <= 13])) == audit['batch_questions_sha256'] == '2e5f8bdc8b22365bc2cae53e50f89d17afaac633069b473e0c20bb4d3b1f871e'
first_batch = [q for q in questions if q['no'] <= 13]
assert [r['printed_question'] for r in audit['published']] == [q['no'] for q in first_batch]
for q, row in zip(first_batch, audit['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'mbi-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[str(n)]) - 96
    assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 109
    assert q['sourcePages'] == row['pdf_pages'] == [109]
    assert q['img'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest, folder in [(109, page_sha, 'volume-2-review-94-109'), (149, key_sha, 'volume-2-review-142-149')]:
    render = ROOT / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
# Next original page, with individually excluded damaged/key-conflicted cells.
audit2 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q14-30.json').read_text())
keys2 = dict(zip(map(str, range(14, 31)), 'dbcbaabdacdddacab'))
second_batch = [q for q in questions if 14 <= q['no'] <= 30]
assert len(keys2)==17 and [q['no'] for q in second_batch]==[n for n in range(14,31) if n not in (17,27,28,29,30)]
assert audit2['chapter']==bank['chapter'] and audit2['bank_file']==name
assert audit2['source_pdf']==source and audit2['source_sha256']==source_sha
assert audit2['source_render_manifest_git_blob_sha']=='2a091fcea4518c9c924080713b98eaaa96b25409'
assert audit2['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit2['source_question_span']==[14,30] and audit2['source_pdf_pages']==[110]
assert audit2['source_page_render_sha256']=={'110':'43c1a300208b83d2b8e76138e21518f60e73689ec12d8371f36cddf187a20040'}
assert audit2['printed_key_pdf_page']==149 and audit2['printed_key_render_sha256']==key_sha
assert audit2['verified_printed_keys']==keys2
assert list(audit2['numbered_holds'])==['17','27','28','29','30'] and all(audit2['numbered_holds'].values())
assert audit2['figures']=={}
assert sha(canon(second_batch))==audit2['batch_questions_sha256']=='983a43ffcfd4f512e19957ef5088c54e7940153b274c6b4e3b14678d7716e901'
assert [r['printed_question'] for r in audit2['published']]==[q['no'] for q in second_batch]
for q,row in zip(second_batch,audit2['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==110 and q['sourcePages']==row['pdf_pages']==[110]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render110=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0110.jpg'
if render110.exists(): assert sha(render110.read_bytes())==audit2['source_page_render_sha256']['110']
audit3 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q31-47.json').read_text())
keys3 = dict(zip(map(str, range(31, 48)), 'bbdbbbbbacbbacddb'))
third_batch = [q for q in questions if 31 <= q['no'] <= 47]
assert len(keys3)==17 and [q['no'] for q in third_batch]==[n for n in range(31,48) if n not in (33,34,44,46)]
assert audit3['chapter']==bank['chapter'] and audit3['bank_file']==name
assert audit3['source_pdf']==source and audit3['source_sha256']==source_sha
assert audit3['source_render_manifest_git_blob_sha']==audit2['source_render_manifest_git_blob_sha']
assert audit3['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit3['source_question_span']==[31,47] and audit3['source_pdf_pages']==[111]
assert audit3['source_page_render_sha256']=={'111':'f1f3281c9d06aa200ba05f5e25bbea7e5d5ffec5363aa292339935bd0c774bcf'}
assert audit3['printed_key_pdf_page']==149 and audit3['printed_key_render_sha256']==key_sha
assert audit3['verified_printed_keys']==keys3
assert list(audit3['numbered_holds'])==['33','34','44','46'] and all(audit3['numbered_holds'].values())
assert audit3['figures']=={}
assert sha(canon(third_batch))==audit3['batch_questions_sha256']=='c2f52a0b10c3eecb2efddf21c8458f137192aadce87f4a5ed52608f0e059cdc7'
assert [r['printed_question'] for r in audit3['published']]==[q['no'] for q in third_batch]
for q,row in zip(third_batch,audit3['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==111 and q['sourcePages']==row['pdf_pages']==[111]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render111=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0111.jpg'
if render111.exists(): assert sha(render111.read_bytes())==audit3['source_page_render_sha256']['111']
audit4 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q48-65.json').read_text())
keys4 = dict(zip(map(str, range(48, 66)), 'bcdcadddbbcdcabbbc'))
fourth_batch = [q for q in questions if 48 <= q['no'] <= 65]
assert len(keys4)==18 and [q['no'] for q in fourth_batch]==[n for n in range(48,66) if n not in (50,56,57,61,64)]
assert audit4['chapter']==bank['chapter'] and audit4['bank_file']==name
assert audit4['source_pdf']==source and audit4['source_sha256']==source_sha
assert audit4['source_render_manifest_git_blob_sha']==audit2['source_render_manifest_git_blob_sha']
assert audit4['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit4['source_question_span']==[48,65] and audit4['source_pdf_pages']==[112]
assert audit4['source_page_render_sha256']=={'112':'8a390e1796c51062c5cff2a76e2f74fbdd72861a47b5a69fb3dea13c10bc6f24'}
assert audit4['printed_key_pdf_page']==149 and audit4['printed_key_render_sha256']==key_sha
assert audit4['verified_printed_keys']==keys4
assert list(audit4['numbered_holds'])==['50','56','57','61','64'] and all(audit4['numbered_holds'].values())
assert audit4['figures']=={}
assert sha(canon(fourth_batch))==audit4['batch_questions_sha256']=='2524af73ec0db0ecf47a6e9d143c8bfbaac09580cfbcd0749de26b8fc802c1fe'
assert [r['printed_question'] for r in audit4['published']]==[q['no'] for q in fourth_batch]
for q,row in zip(fourth_batch,audit4['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==112 and q['sourcePages']==row['pdf_pages']==[112]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render112=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0112.jpg'
if render112.exists(): assert sha(render112.read_bytes())==audit4['source_page_render_sha256']['112']
audit5 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q66-80.json').read_text())
keys5 = dict(zip(map(str, range(66, 81)), 'accaddcacccdcbd'))
fifth_batch = [q for q in questions if 66 <= q['no'] <= 80]
assert len(keys5)==15 and [q['no'] for q in fifth_batch]==[n for n in range(66,81) if n not in (66,69)]
assert audit5['chapter']==bank['chapter'] and audit5['bank_file']==name
assert audit5['source_pdf']==source and audit5['source_sha256']==source_sha
assert audit5['source_render_manifest_git_blob_sha']==audit2['source_render_manifest_git_blob_sha']
assert audit5['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit5['source_question_span']==[66,80] and audit5['source_pdf_pages']==[113]
assert audit5['source_page_render_sha256']=={'113':'5765276c27c50a1fda10d02279ed36f015d47ac9f8f8c9fc90b72c16ef78856a'}
assert audit5['printed_key_pdf_page']==149 and audit5['printed_key_render_sha256']==key_sha
assert audit5['verified_printed_keys']==keys5
assert list(audit5['numbered_holds'])==['66','69'] and all(audit5['numbered_holds'].values())
assert audit5['figures']=={}
assert sha(canon(fifth_batch))==audit5['batch_questions_sha256']=='3ff305563f1667d47798bf550741d3578da980c726170adfa6bd0ba3b703e886'
assert [r['printed_question'] for r in audit5['published']]==[q['no'] for q in fifth_batch]
for q,row in zip(fifth_batch,audit5['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==113 and q['sourcePages']==row['pdf_pages']==[113]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render113=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0113.jpg'
if render113.exists(): assert sha(render113.read_bytes())==audit5['source_page_render_sha256']['113']
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(name) == 1
assert catalog['chapterCounts']['Biology|Molecular Basis of Inheritance'] == 412
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 6 Molecular Basis of Inheritance Q1–Q80: 61' in report
print('PASS Dr. Ali Molecular Basis Q1–Q80: 61 source/key-reviewed cards, 19 numbered holds; Q81–Q377 unreviewed')
