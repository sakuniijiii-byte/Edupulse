#!/usr/bin/env python3
"""Verify the bounded Dr. Ali Volume 1 Chapter 8 start, including unscored holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-cell-the-unit-of-life-dr-ali-ex1b.json'
bank = json.loads((R / 'data' / name).read_text())
audit = json.loads((R / 'review-data/biology-cell-unit-dr-ali-v1-q1-19.json').read_text())
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == source
assert bank['chapter'] == 'Cell: The Unit of Life' and bank['subject'] == 'Biology'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 8 · source-reviewed (Q1–Q19; 3 holds excluded)'
assert len(bank['questions']) == 16
assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert audit['source_pdf'] == source and audit['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b', '201-216': 'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert audit['source_question_span'] == [1, 19] and audit['source_pdf_pages'] == [183,184]
assert audit['source_page_render_sha256'] == {'183': '88a5a0113b61982814e6996369867b2cf6d7d95b9032bca5b6747e328dfea619', '184': 'e1401d9a56022ded8de8f05d35c095554091b78fee63c431b0ccab216c12641a'}
assert audit['printed_key_pdf_page'] == 216 and audit['printed_key_render_sha256'] == '5da06a701d69ce489adba3d411d63851dd39b2f57eeccfa33e1e46a7f21ccdbb'
keys = 'ccaacdaacbdbaddddcb'
assert audit['verified_printed_keys'] == {str(n): keys[n-1] for n in range(1,20)}
assert list(audit['numbered_holds']) == ['14','17','18'] and audit['figures'] == {}
assert sha(canon(audit['numbered_holds'])) == 'fb42d20d3ac4d608600367f561fa9d755aac84f015b92c1365da74b528d77eca'
for n in (14,17,18):
    h=audit['numbered_holds'][str(n)]
    assert h['printed_key']==keys[n-1] and h['reason'] and h['source_pdf_pages']==[184]
cards = bank['questions']
assert [q['no'] for q in cards] == [n for n in range(1,20) if n not in (14,17,18)]
assert audit['batch_questions_sha256'] == sha(canon(cards)) == '8f8d198f1c0dbeae9e73bbab5e3544dddfc423000dc6d7d84432eb5b4e7d5d5d'
assert [row['printed_question'] for row in audit['published']] == [q['no'] for q in cards]
for q,row in zip(cards,audit['published']):
    n=q['no'];page=183 if n<=8 else 184;pages=[183,184] if n==9 else [page]
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page, digest in audit['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
key=R/'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-0216.jpg'
if key.exists():assert sha(key.read_bytes())==audit['printed_key_render_sha256']
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['files'].count(name)==1 and idx['chapterCounts']['Biology|Cell: The Unit of Life']==208
print('PASS Volume 1 Cell: The Unit of Life Q1–Q19: 16 cards, three mesosome holds, key p.216; chapter and PDF incomplete')
