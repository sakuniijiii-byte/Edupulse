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
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 8 · source-reviewed (Q1–Q361; 50 holds excluded)'
assert len(bank['questions']) == 311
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
cards = [q for q in bank['questions'] if 1 <= q['no'] <= 19]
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
# The next source page's separate batch remains immutable and holds Q24.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q20-30.json').read_text())
keys2='ccbcdcdbdbb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[20,30] and later['source_pdf_pages']==[185]
assert later['source_page_render_sha256']=={'185':'a1e998306eb7e37ea09ab3bafacdb7adf034f935debbfb2d69c7cd562dfc84df'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys2[n-20] for n in range(20,31)}
assert list(later['numbered_holds'])==['24'] and later['figures']=={}
assert later['numbered_holds']['24']['reason'] and later['numbered_holds']['24']['printed_key']=='d'
assert later['numbered_holds']['24']['source_pdf_pages']==[185]
assert sha(canon(later['numbered_holds']))=='4abb522339c6d8a59c228a9cf2a4dfeb5998412d893a24129011894d1ba2aa06'
cards=[q for q in bank['questions'] if 20<=q['no']<=30]
assert [q['no'] for q in cards]==[n for n in range(20,31) if n!=24]
assert later['batch_questions_sha256']==sha(canon(cards))=='5905794f81d9ceebbfdddf6be1377ecb0ca42fb467a13e0f3b793249e840f8d9'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n-20])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==185 and q['sourcePages']==row['pdf_pages']==[185]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0185.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['185']
# The membrane and cell-envelope batch Q31–Q45 on source p.186.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q31-45.json').read_text())
keys3='dbaadcacadcccbb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[31,45] and later['source_pdf_pages']==[186]
assert later['source_page_render_sha256']=={'186':'a0780b229ef82cabb9aabe7a90f2bf7e20869412f3ccab2e051df35763155fcf'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys3[n-31] for n in range(31,46)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 31<=q['no']<=45]
assert [q['no'] for q in cards]==list(range(31,46))
assert later['batch_questions_sha256']==sha(canon(cards))=='fe373a10233455c12bcc216673bc869acffa0b8e3fc051c3a3e04e29ca9d5609'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[n-31])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==186 and q['sourcePages']==row['pdf_pages']==[186]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0186.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['186']
assert {q['no'] for q in bank['questions'] if q['no'] <= 45} | {14,17,18,24} == set(range(1,46))
# The plasma-membrane batch Q46–Q58 on source p.187.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q46-58.json').read_text())
keys4='adcbcdddccdcd'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[46,58] and later['source_pdf_pages']==[187]
assert later['source_page_render_sha256']=={'187':'c08a3441433271c66ed8fa7e9048ed3c3ee519db39d4d89627dde76e19d0ab31'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys4[n-46] for n in range(46,59)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 46<=q['no']<=58]
assert [q['no'] for q in cards]==list(range(46,59))
assert later['batch_questions_sha256']==sha(canon(cards))=='23e4b774b90eddd7df8320df2cd05e6df6b2df520e6828469ddefc314759ad27'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[n-46])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==187 and q['sourcePages']==row['pdf_pages']==[187]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0187.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['187']
assert {q['no'] for q in bank['questions'] if q['no'] <= 58} | {14,17,18,24} == set(range(1,59))
# Plant cell walls, the endomembrane system, and Q62's unscored generalization.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q59-72.json').read_text())
keys5='cddbcdaccdcddb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[59,72] and later['source_pdf_pages']==[188]
assert later['source_page_render_sha256']=={'188':'ea75482cd3bba37090e23357bc7e6ac9b8ec0e656235ad32882b526bf6b23d16'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys5[n-59] for n in range(59,73)}
assert list(later['numbered_holds'])==['62'] and later['figures']=={}
assert later['numbered_holds']['62']['reason'] and later['numbered_holds']['62']['printed_key']=='b'
assert later['numbered_holds']['62']['source_pdf_pages']==[188]
assert sha(canon(later['numbered_holds']))=='dfee438f220300b898098d00340d2c8e0ae92126790101965937fbb2de06f029'
cards=[q for q in bank['questions'] if 59<=q['no']<=72]
assert [q['no'] for q in cards]==[n for n in range(59,73) if n!=62]
assert later['batch_questions_sha256']==sha(canon(cards))=='6adef2ff6552383b769ee2e1312f71c859d51a68931e3fdc971c914e478b26eb'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[n-59])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==188 and q['sourcePages']==row['pdf_pages']==[188]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0188.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['188']
assert {q['no'] for q in bank['questions'] if q['no'] <= 72} | {14,17,18,24,62} == set(range(1,73))
# ER/Golgi answer grid and source p.189.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q73-86.json').read_text())
keys6='bdcaccabcbaaad'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[73,86] and later['source_pdf_pages']==[189]
assert later['source_page_render_sha256']=={'189':'19ff556dc693c1bbecadaae6b46d250cbddb0af6e6af15ca0ddf06c51c5fb5b3'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys6[n-73] for n in range(73,87)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 73<=q['no']<=86]
assert [q['no'] for q in cards]==list(range(73,87))
assert later['batch_questions_sha256']==sha(canon(cards))=='9703d309f111cc331949721c97d8ddf7e07160bea19db90b7205b535ae6aa8e6'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys6[n-73])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==189 and q['sourcePages']==row['pdf_pages']==[189]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0189.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['189']
assert {q['no'] for q in bank['questions'] if q['no'] <= 86} | {14,17,18,24,62} == set(range(1,87))
# The lysosome, vacuole and mitochondrion source p.190 batch.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q87-99.json').read_text())
keys7='acddaabcabcdc'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[87,99] and later['source_pdf_pages']==[190]
assert later['source_page_render_sha256']=={'190':'63142f6e92a96b590477a1e21ce0cb902bebaa605f9e6970d0436a1fff6d7954'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys7[n-87] for n in range(87,100)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 87<=q['no']<=99]
assert [q['no'] for q in cards]==list(range(87,100))
assert later['batch_questions_sha256']==sha(canon(cards))=='45ce87e4c89be3d0afbce1787d9276778f141ff97069d75dcfa48ec1c27e3de5'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys7[n-87])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==190 and q['sourcePages']==row['pdf_pages']==[190]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0190.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['190']
assert {q['no'] for q in bank['questions'] if q['no'] <= 99} | {14,17,18,24,62} == set(range(1,100))
# Mitochondrial/plastid cell questions Q100–Q112 on PDF p.191.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q100-112.json').read_text())
keys8='bbcddbacdaacd'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[100,112] and later['source_pdf_pages']==[191]
assert later['source_page_render_sha256']=={'191':'e945a9cbe9c338c7852cebc39e524c0d332cf9c6309044e5517a1aa2130a5fe7'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys8[n-100] for n in range(100,113)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 100<=q['no']<=112]
assert [q['no'] for q in cards]==list(range(100,113))
assert later['batch_questions_sha256']==sha(canon(cards))=='25a69ab4eb925483aeb5a34e2ec19b02e7ca3cf6481cb3033d88e1f01a1c9205'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys8[n-100])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==191 and q['sourcePages']==row['pdf_pages']==[191]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0191.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['191']
assert {q['no'] for q in bank['questions'] if q['no'] <= 112} | {14,17,18,24,62} == set(range(1,113))
# Chloroplast, ribosome and cytoskeleton source p.192; complete Q1–Q130 disposition.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q113-130.json').read_text())
keys9='acadbbccdaaabccdbc'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[113,130] and later['source_pdf_pages']==[192]
assert later['source_page_render_sha256']=={'192':'55419321f54111e46f10d5a5ef12046d93b4acde677b55172455d4aa6211463f'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys9[n-113] for n in range(113,131)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 113<=q['no']<=130]
assert [q['no'] for q in cards]==list(range(113,131))
assert later['batch_questions_sha256']==sha(canon(cards))=='3fab523f7c9d6ac44680db0d6fe44b179411d667a688774577b6c2eab5133399'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys9[n-113])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==192 and q['sourcePages']==row['pdf_pages']==[192]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0192.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['192']
assert {q['no'] for q in bank['questions'] if q['no'] <= 130} | {14,17,18,24,62} == set(range(1,131))
# The Q137 diagram label conflicts with the printed key; Q138 has two defensible origins.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q131-138.json').read_text())
keys10='dabbcdaa'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[131,138] and later['source_pdf_pages']==[193]
assert later['source_page_render_sha256']=={'193':'daf0c3c29bdbd4a0636f10a70ed0abb844916e3f1f3339a6ae569352a71b405e'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys10[n-131] for n in range(131,139)}
assert list(later['numbered_holds'])==['137','138'] and later['figures']=={}
assert sha(canon(later['numbered_holds']))=='dc3ee38d4bbfafaadf3561f58da3bae989b5525775ee6664378d365a4388b288'
for n in (137,138):
    h=later['numbered_holds'][str(n)]
    assert h['reason'] and h['printed_key']=='a' and h['source_pdf_pages']==[193]
cards=[q for q in bank['questions'] if 131<=q['no']<=138]
assert [q['no'] for q in cards]==list(range(131,137))
assert later['batch_questions_sha256']==sha(canon(cards))=='e95ecb263884cebebbc62206491408bdcefc760b81f32f359d19979dd23c376c'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys10[n-131])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==193 and q['sourcePages']==row['pdf_pages']==[193]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0193.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['193']
assert {q['no'] for q in bank['questions'] if q['no'] <= 138} | {14,17,18,24,62,137,138} == set(range(1,139))
# Centrosome and nuclear-envelope Q139–Q150; source p.194.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q139-150.json').read_text())
keys11='bddcdcddcbba'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[139,150] and later['source_pdf_pages']==[194]
assert later['source_page_render_sha256']=={'194':'fc6ecde1452934056de87fd537a912492e477232bdfbc1f530ebfc3a92e9e182'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys11[n-139] for n in range(139,151)}
assert later['numbered_holds']==later['figures']=={}
cards=[q for q in bank['questions'] if 139<=q['no']<=150]
assert [q['no'] for q in cards]==list(range(139,151))
assert later['batch_questions_sha256']==sha(canon(cards))=='3e0f4060f969e182e66ed7d779dae9fb826999c4e00eec703e7888e4796319ea'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys11[n-139])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==194 and q['sourcePages']==row['pdf_pages']==[194]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0194.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['194']
assert {q['no'] for q in bank['questions'] if q['no'] <= 150} | {14,17,18,24,62,137,138} == set(range(1,151))
# Nuclear-pore and chromosome centromere source p.194–195 diagram.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q151-160.json').read_text())
keys12='cdacccdcaa'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[151,160] and later['source_pdf_pages']==[194,195]
assert later['source_page_render_sha256']=={'194':'fc6ecde1452934056de87fd537a912492e477232bdfbc1f530ebfc3a92e9e182','195':'0836e215ca0492f53f850b8582bf14907007b4d61492ef6abc9a853bbcd60c19'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys12[n-151] for n in range(151,161)}
assert later['numbered_holds']=={}
ref='pdf-figures/biology-cell-unit-dr-ali-v1-q160-chromosome-centromere.png'
assert later['figures']=={ref:'b571da55e5791bd120a6c48fccf1d2c313031c38f3a71213c0cee57f7084e9f5'}
blob=(R/'images'/ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==later['figures'][ref]
cards=[q for q in bank['questions'] if 151<=q['no']<=160]
assert [q['no'] for q in cards]==list(range(151,161))
assert later['batch_questions_sha256']==sha(canon(cards))=='6ad7265526369af40cd10976b8f35957ab9cb27503e6c472e569237c85de98f8'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];pages=[194,195] if n==151 else [195];imgs=[ref] if n==160 else []
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys12[n-151])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==195 and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in later['source_page_render_sha256'].items():
    render=R/f'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no'] <= 160} | {14,17,18,24,62,137,138} == set(range(1,161))
# The four inspected chromosome/chloroplast source crops, pp.196 and 216.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q161-165.json').read_text())
keys13='bbabb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[161,165] and later['source_pdf_pages']==[196]
assert later['source_page_render_sha256']=={'196':'e2eab240c47c022b64010c0399e5b3ee20c0ac28e2dc646d6af5e2923b1e9789'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys13[n-161] for n in range(161,166)}
assert later['numbered_holds']=={}
refs={161:'pdf-figures/biology-cell-unit-dr-ali-v1-q161-satellite-chromosome.png',162:'pdf-figures/biology-cell-unit-dr-ali-v1-q162-centromere-count.png',164:'pdf-figures/biology-cell-unit-dr-ali-v1-q164-kinetochore.png',165:'pdf-figures/biology-cell-unit-dr-ali-v1-q165-chloroplast-section.png'}
expected={refs[161]:'935ea130ce97bd2bed69cccd59014f2e02fd8ce366207b68514c8b77ee18f280',refs[162]:'740bac1f932afe1d8bd7102ca41bbf46eb56a9abbb6dff2b76c9940e4339f735',refs[164]:'dfedc4830301656ebc2fc53256e617290fdc9139b27566f1dcf824da73b75470',refs[165]:'0e2bb939a165a7f874cc297d190f73a406d2335c806d9989ffad62c051cf9298'}
assert later['figures']==expected
for ref,digest in expected.items():
    blob=(R/'images'/ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
cards=[q for q in bank['questions'] if 161<=q['no']<=165]
assert [q['no'] for q in cards]==list(range(161,166))
assert later['batch_questions_sha256']==sha(canon(cards))=='adc1f5782438cab330f828caf1d44580b482280de7a1069af8b0ccf70850a1d6'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];imgs=[refs[n]] if n in refs else []
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys13[n-161])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==196 and q['sourcePages']==row['pdf_pages']==[196]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0196.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['196']
assert {q['no'] for q in bank['questions'] if q['no'] <= 165} | {14,17,18,24,62,137,138} == set(range(1,166))
# Three inspected organelle diagrams, pp.197 and 216.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q166-168.json').read_text())
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[166,168] and later['source_pdf_pages']==[197]
assert later['source_page_render_sha256']=={'197':'d126e571bd8d269d6ec49038ae96610a45c1935c53972e44ae42f6d7c1f4a9b7'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):'a' for n in range(166,169)}
assert later['numbered_holds']=={}
refs={166:'pdf-figures/biology-cell-unit-dr-ali-v1-q166-mitochondrion.png',167:'pdf-figures/biology-cell-unit-dr-ali-v1-q167-organelle-diagram.png',168:'pdf-figures/biology-cell-unit-dr-ali-v1-q168-cell-membrane.png'}
expected={refs[166]:'f920c673531294e1eb01d941704d952b7c83de5af4bfa3e78d10e8d082ac8212',refs[167]:'595cbc4f6787578ea9fdbc9617fe5c32aeab40dc59104388605df647bc29c875',refs[168]:'cefdd1fd24b33d79c8261249c1289e989593b91f4927b69c895f1106938f3d1c'}
assert later['figures']==expected
for ref,digest in expected.items():
    blob=(R/'images'/ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
cards=[q for q in bank['questions'] if 166<=q['no']<=168]
assert [q['no'] for q in cards]==list(range(166,169))
assert later['batch_questions_sha256']==sha(canon(cards))=='d0f73280415bd75475e80ccb81970030252236645c6ba5279ef78062f4dec603'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];imgs=[refs[n]]
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==1 and q['acceptedCorrect']==[0]
    assert q['sourcePage']==row['pdf_page']==197 and q['sourcePages']==row['pdf_pages']==[197]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0197.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['197']
assert {q['no'] for q in bank['questions'] if q['no'] <= 168} | {14,17,18,24,62,137,138} == set(range(1,169))
# Q169 ambiguous diagram and Q174 non-unique answer are unscored holds.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q169-176.json').read_text())
keys14='accadadb'
assert len(keys14)==8
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[169,176] and later['source_pdf_pages']==[198,199]
assert later['source_page_render_sha256']=={'198':'75e5d2fc4770eeb8cacbf0d7b1be9a0e5769a4b6e4e3bcfc3a9384cb5c5af1b5','199':'21cf70329be1c528f8d149b60d17440961e75777a1064569500295dfa4fc7b1b'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys14[n-169] for n in range(169,177)}
assert list(later['numbered_holds'])==['169','174']
assert sha(canon(later['numbered_holds']))=='f43daa7b089f019a47e4ed96bf0606cdae7fe027b08ba523073bd3315afc6f41'
for n,page in ((169,198),(174,199)):
    h=later['numbered_holds'][str(n)]
    assert h['printed_key']==keys14[n-169] and h['reason'] and h['source_pdf_pages']==[page]
refs={170:'pdf-figures/biology-cell-unit-dr-ali-v1-q170-animal-cell.png',171:'pdf-figures/biology-cell-unit-dr-ali-v1-q171-golgi-body.png',172:'pdf-figures/biology-cell-unit-dr-ali-v1-q172-cell-types-table.png'}
expected={refs[170]:'22b9975867f93da42eed81598aa545cfc2503c585edb3485a44e7c58fb48f4ed',refs[171]:'86324f32c221c26b9fc30084b278f8e0cabbf4b3986d6cb56ce693776cbb7222',refs[172]:'aa03379ccc7ba500e9fe2739809ef703560fb55433ef1a242754e999633eec17'}
assert later['figures']==expected
for ref,digest in expected.items():
    blob=(R/'images'/ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
cards=[q for q in bank['questions'] if 169<=q['no']<=176]
assert [q['no'] for q in cards]==[170,171,172,173,175,176]
assert later['batch_questions_sha256']==sha(canon(cards))=='c8f433f5b6f0d21d7bbd6b822929c156956b868070f1455d6db144c572f054f8'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];page=198 if n==170 else 199;imgs=[refs[n]] if n in refs else []
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys14[n-169])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in later['source_page_render_sha256'].items():
    render=R/f'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no'] <= 176} | {14,17,18,24,62,137,138,169,174} == set(range(1,177))
# Q181 and Q183 remain individually numbered, unscored holds.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q177-189.json').read_text())
keys15='dacbdbcdcabcb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'185-200':'08336dd5de144bcb401b24c551b48b45f6bbc9b4','201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[177,189] and later['source_pdf_pages']==[200]
assert later['source_page_render_sha256']=={'200':'eae390d4a7def874eb095b428aa291600ac1ec6784f1c41b236978b1a302f2b0'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys15[n-177] for n in range(177,190)}
assert list(later['numbered_holds'])==['181','183'] and later['figures']=={}
assert sha(canon(later['numbered_holds']))=='518f1e09b43555de2c6ce4335fce9a8c767b43019c1329117580a49235cb25af'
for n in (181,183):
    h=later['numbered_holds'][str(n)]
    assert h['printed_key']==keys15[n-177] and h['reason'] and h['source_pdf_pages']==[200]
cards=[q for q in bank['questions'] if 177<=q['no']<=189]
assert [q['no'] for q in cards]==[n for n in range(177,190) if n not in (181,183)]
assert later['batch_questions_sha256']==sha(canon(cards))=='e1c12bdf4c1cbc0edb5fff9b1eea5ec8e1f7dabeaf01962dd5940b2f033a5f26'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys15[n-177])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==200 and q['sourcePages']==row['pdf_pages']==[200]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-185-200/pdf-page-0200.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['200']
assert {q['no'] for q in bank['questions'] if q['no'] <= 189} | {14,17,18,24,62,137,138,169,174,181,183} == set(range(1,190))
# Q195 is a fixation-artifact mesosome and must remain unscored.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q190-195.json').read_text())
keys16='bdbbad'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[190,195] and later['source_pdf_pages']==[201]
assert later['source_page_render_sha256']=={'201':'7e1b54d2483ad325560c5f7e4ff73ff6fce71767780b20177002726e9b1faf7a'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys16[n-190] for n in range(190,196)}
assert list(later['numbered_holds'])==['195'] and later['figures']=={}
assert sha(canon(later['numbered_holds']))=='f5db6e0684e8b3c80c0417cc76cb5a338dfe430af2c4da6246edbd14c8bbbef2'
h=later['numbered_holds']['195']
assert h['printed_key']=='d' and h['reason'] and h['source_pdf_pages']==[201]
cards=[q for q in bank['questions'] if 190<=q['no']<=195]
assert [q['no'] for q in cards]==list(range(190,195))
assert later['batch_questions_sha256']==sha(canon(cards))=='4beef1393b78c12bc18d7a0540765422777cc5c406872445d1d1b8da98a6b955'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys16[n-190])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==201 and q['sourcePages']==row['pdf_pages']==[201]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-0201.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['201']
assert {q['no'] for q in bank['questions'] if q['no'] <= 195} | {14,17,18,24,62,137,138,169,174,181,183,195} == set(range(1,196))
# Q196 mesosome premise held; Q198 source-cropped lipid-bilayer choices.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q196-202.json').read_text())
keys17='aabaacb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[196,202] and later['source_pdf_pages']==[202]
assert later['source_page_render_sha256']=={'202':'c9a2772d7eabb22e9061e5a6dd102594d62abce1747106061287e88a8777d833'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys17[n-196] for n in range(196,203)}
assert list(later['numbered_holds'])==['196']
assert sha(canon(later['numbered_holds']))=='f65e5ceda6849448523be3eae1687e591d865195199f2bd9462e214460709739'
h=later['numbered_holds']['196']
assert h['printed_key']=='a' and h['reason'] and h['source_pdf_pages']==[202]
ref='pdf-figures/biology-cell-unit-dr-ali-v1-q198-bilayer-choices.png'
assert later['figures']=={ref:'3d7c8a827bb402a2dfd62eb8e4ea9170c42984371fabbd4844e2efa1139c145b'}
blob=(R/'images'/ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==later['figures'][ref]
cards=[q for q in bank['questions'] if 196<=q['no']<=202]
assert [q['no'] for q in cards]==list(range(197,203))
assert later['batch_questions_sha256']==sha(canon(cards))=='6d5f123bb24edd822f22aa4a683284903b7204d071b1c56f73b23cec014a92c7'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];imgs=[ref] if n==198 else []
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys17[n-196])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==202 and q['sourcePages']==row['pdf_pages']==[202]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-0202.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['202']
assert {q['no'] for q in bank['questions'] if q['no'] <= 202} | {14,17,18,24,62,137,138,169,174,181,183,195,196} == set(range(1,203))
# Q203 spans two pages; Q205 is an unscored centriole generalization.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q203-212.json').read_text())
keys18='ccddbddccb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[203,212] and later['source_pdf_pages']==[202,203]
assert later['source_page_render_sha256']=={'202':'c9a2772d7eabb22e9061e5a6dd102594d62abce1747106061287e88a8777d833','203':'18fe7eb77a98fddc76b6cddd3059cd5efb59017c0c560e6fa572f376aab9c776'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys18[n-203] for n in range(203,213)}
assert list(later['numbered_holds'])==['205']
assert sha(canon(later['numbered_holds']))=='f9da1477f3df6723e125851df0f6562ffad65c906915cd2f74cc5e08e0964972'
h=later['numbered_holds']['205']
assert h['printed_key']=='d' and h['reason'] and h['source_pdf_pages']==[203]
ref='pdf-figures/biology-cell-unit-dr-ali-v1-q211-rough-er.png'
assert later['figures']=={ref:'9bfb06513da72b95c6cbd41792fd2bcdbe7e08cee61ba7259d4386e24b548961'}
blob=(R/'images'/ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==later['figures'][ref]
cards=[q for q in bank['questions'] if 203<=q['no']<=212]
assert [q['no'] for q in cards]==[n for n in range(203,213) if n!=205]
assert later['batch_questions_sha256']==sha(canon(cards))=='ba9194091396fb54d3c8204b834fba68c2d90e4a5548cff4b7843156d89da2cd'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];page=202 if n==203 else 203;pages=[202,203] if n==203 else [203];imgs=[ref] if n==211 else []
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys18[n-203])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in later['source_page_render_sha256'].items():
    render=R/f'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no'] <= 212} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205} == set(range(1,213))
# Q215 mesosome and Q218 cyanobacterial pigment terminology remain unscored.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q213-221.json').read_text())
keys19='dddbacabb'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[213,221] and later['source_pdf_pages']==[204]
assert later['source_page_render_sha256']=={'204':'e6a97bad17ba2f6649b6761508afdd9d86211a21fd3dc875798a973b394bd9c4'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys19[n-213] for n in range(213,222)}
assert list(later['numbered_holds'])==['215','218']
assert sha(canon(later['numbered_holds']))=='131b0c2dd3142675e1b752ebb885ab71fdc8130ffa6988802a1e03378585ba5b'
for n in (215,218):
    h=later['numbered_holds'][str(n)]
    assert h['printed_key']==keys19[n-213] and h['reason'] and h['source_pdf_pages']==[204]
refs={213:'pdf-figures/biology-cell-unit-dr-ali-v1-q213-membrane-fluidity.png',221:'pdf-figures/biology-cell-unit-dr-ali-v1-q221-mitochondrion.png'}
expected={refs[213]:'d7885a7dd178a5039d733a6c28b55c3f17647394074a17ce49e52be13a25c8db',refs[221]:'ebceccc0a3a304fb9b9307055353970460c6c038cddcf2faa45df79b24d74fdf'}
assert later['figures']==expected
for ref,digest in expected.items():
    blob=(R/'images'/ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
cards=[q for q in bank['questions'] if 213<=q['no']<=221]
assert [q['no'] for q in cards]==[n for n in range(213,222) if n not in (215,218)]
assert later['batch_questions_sha256']==sha(canon(cards))=='97df639a76082d9f47ffa4f5f2b9d3fe32b63c8dce452a07debfc2ae059deb87'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];imgs=[refs[n]] if n in refs else []
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys19[n-213])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==204 and q['sourcePages']==row['pdf_pages']==[204]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-0204.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['204']
assert {q['no'] for q in bank['questions'] if q['no'] <= 221} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218} == set(range(1,222))
# Q222's three true capsule advantages and Q227's unreadable leader stay unscored.
later = json.loads((R/'review-data/biology-cell-unit-dr-ali-v1-q222-233.json').read_text())
keys20='dacbcacbacba'
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_render_manifest_git_blob_shas']=={'201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
assert later['source_question_span']==[222,233] and later['source_pdf_pages']==[205]
assert later['source_page_render_sha256']=={'205':'441ae80be5376ef3b3302f1e624c56a4993dde2f50b58f8f00de54efe71166fb'}
assert later['printed_key_pdf_page']==216 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys20[n-222] for n in range(222,234)}
assert list(later['numbered_holds'])==['222','227'] and later['figures']=={}
assert sha(canon(later['numbered_holds']))=='3626c58a306d81907649f48d440e797afac9f30e071a3893e158eb6a24b60d59'
for n in (222,227):
    h=later['numbered_holds'][str(n)]
    assert h['printed_key']==keys20[n-222] and h['reason'] and h['source_pdf_pages']==[205]
cards=[q for q in bank['questions'] if 222<=q['no']<=233]
assert [q['no'] for q in cards]==[n for n in range(222,234) if n not in (222,227)]
assert later['batch_questions_sha256']==sha(canon(cards))=='d0c4c917502570c013ec91346321df021238dc734b63076e366f9f25737d0b28'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys20[n-222])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==205 and q['sourcePages']==row['pdf_pages']==[205]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render=R/'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-0205.jpg'
if render.exists(): assert sha(render.read_bytes())==later['source_page_render_sha256']['205']
assert {q['no'] for q in bank['questions'] if q['no'] <= 233} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227} == set(range(1,234))
# Bounded ledgers after Q233 share a strict, immutable card/figure/source check.
def check_new_batch(label, span, pages, page_sha, keys, card_sha, hold_sha, hold_numbers, figures, status=None):
    ledger=json.loads((R/f'review-data/biology-cell-unit-dr-ali-v1-q{label}.json').read_text())
    assert ledger['status']==(status or audit['status']) and ledger['source_pdf']==source and ledger['source_sha256']==audit['source_sha256']
    assert ledger['chapter']==bank['chapter'] and ledger['bank_file']==name
    assert ledger['source_render_manifest_git_blob_shas']=={'201-216':'a0ddcff0b74226f623a1739c4c50917be58f4b61'}
    assert ledger['source_question_span']==list(span) and ledger['source_pdf_pages']==pages
    assert ledger['source_page_render_sha256']==page_sha
    assert ledger['printed_key_pdf_page']==216 and ledger['printed_key_render_sha256']==audit['printed_key_render_sha256']
    assert ledger['verified_printed_keys']=={str(n):keys[n] for n in range(span[0],span[1]+1)}
    assert list(map(int,ledger['numbered_holds']))==hold_numbers
    assert sha(canon(ledger['numbered_holds']))==hold_sha
    for n in hold_numbers:
        h=ledger['numbered_holds'][str(n)]
        assert h['printed_key']==keys[n] and h['reason'] and h['source_pdf_pages']
    assert ledger['figures']==figures
    for ref,digest in figures.items():
        blob=(R/'images'/ref).read_bytes()
        assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
    cards=[q for q in bank['questions'] if span[0]<=q['no']<=span[1]]
    assert [q['no'] for q in cards]==[n for n in range(span[0],span[1]+1) if n not in hold_numbers]
    assert ledger['batch_questions_sha256']==sha(canon(cards))==card_sha
    assert [row['printed_question'] for row in ledger['published']]==[q['no'] for q in cards]
    for q,row in zip(cards,ledger['published']):
        n=q['no']
        assert q['id']==q['qKey']==row['id']==f'cell-unit-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page'] and q['sourcePages']==row['pdf_pages']
        assert set(q['sourcePages']).issubset(pages) and q['sourcePage'] in q['sourcePages']
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and all(ref in figures for ref in q['img']) and q['optionImages']==[[],[],[],[]]
        assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for page,digest in page_sha.items():
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-201-216/pdf-page-{int(page):04}.jpg'
        if image.exists(): assert sha(image.read_bytes())==digest

check_new_batch('234-243',(234,243),[205,206],
    {'205':'441ae80be5376ef3b3302f1e624c56a4993dde2f50b58f8f00de54efe71166fb','206':'8fa6107e4d0473003da82b40774964b372608bdf0fafe4888c87d9a81f36fba0'},
    dict(zip(range(234,244),'cdcadadddc')),
    '6b89f5f302423eac3bc71eb3b257100e6a7f8e633cb17471cc108071c37f98ff',
    'eccd201cfa337f28c545aa919481ae0ed69c1e9443446ea3acc2b7219eb16ec6',
    [236,237,239,240,243],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 243} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243}==set(range(1,244))
check_new_batch('244-256',(244,256),[206,207],
    {'206':'8fa6107e4d0473003da82b40774964b372608bdf0fafe4888c87d9a81f36fba0','207':'ca8390b3d573b48ebf9c630dd6d55483baf4fc386f86b3090f923ee9137a2572'},
    dict(zip(range(244,257),'daccabddabddd')),
    '29a0dc096798741b6d57da337131647c56e7b0ba083bfaddbc0aaf13ea24226d',
    '0bed8c171fb1f2f9e6f37d4a0bc34ba8673587e6e6f238aabaa439c5aee75492',
    [246,248],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 256} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248}==set(range(1,257))
check_new_batch('257-268',(257,268),[208],
    {'208':'f9730ff583c97dc9eea20256c262eda716525b8ad0ee6cab6b9a6d9effa071ba'},
    dict(zip(range(257,269),'bddcbcbdabad')),
    '6ba83b69d691f99187c986c3fa6304701affba96faef8f2949d8413fbfa66ebe',
    'bd49ec79c56022a3e5ad7119213cf4263a0690e8ff7447f89a3ebc9073e6654b',
    [260,263,264,265,268],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 268} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268}==set(range(1,269))
check_new_batch('269-284',(269,284),[209],
    {'209':'9d28df86c395146aa14a8f78eafa3e7e0acdc2510d1c19e6b50344ee030467b9'},
    dict(zip(range(269,285),'cbbacdddcabdddbc')),
    '2993bf4474383bf4ee6413f3e66fbf0667eb08a1d823cf6e5c8e979f8554c396',
    '4f890efe66e9f0822e242c5c4e1b2cbccfe75d9b4248d1eec15972b80a70de7f',
    [280],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 284} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268,280}==set(range(1,285))
check_new_batch('285-297',(285,297),[210],
    {'210':'2338abac11e72de77dda2f89bcd5662b93887b2462bb85de05387cf035e33b5c'},
    dict(zip(range(285,298),'bcbbcdbaabdda')),
    '8ff67b9a4290c16304ee0083ea613bda9fedd6165a27a289aaebf8f5413c4fb3',
    'b3f3daaf0e6819465ffaf48adf140bdfe851e2d374cf8bbd5566473841f7deb5',
    [287,288,291,294],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 297} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268,280,287,288,291,294}==set(range(1,298))
check_new_batch('298-310',(298,310),[211],
    {'211':'4a28f21c3c2d17fa9cec704e253c2046727a2f7e8b52bc0983e9686787765dba'},
    dict(zip(range(298,311),'adbcdcbccaccb')),
    'b45884b5a495eb7b9e59f2f21a3c68d3f1b85fdeb01da295393431a89e70cfb0',
    '5c4c6f988bc92e30a4823b5c2d694a4b09714add931ba5bca2a3cbf8835bfddc',
    [301,309,310],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 310} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268,280,287,288,291,294,301,309,310}==set(range(1,311))
check_new_batch('311-320',(311,320),[212],
    {'212':'8a885e30145f8ece793cf0a10cec89affc6f9ab096ce20d281aff60d285167d6'},
    dict(zip(range(311,321),'bbdbaddcaa')),
    '0d6842cae59591fd07b18ea30fecf3bc077e24a7be862086af8b73bf084a5362',
    'ee99c4c9a157b0b68795ec093afb6f31eeaf080da0356dc0ba900bb3bcd4db63',
    [317],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 320} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268,280,287,288,291,294,301,309,310,317}==set(range(1,321))
check_new_batch('321-335',(321,335),[213],
    {'213':'feb6cd51a38193f99d73b3f87b923e312a4744e7d29673dd0b59f9e6b4163af7'},
    dict(zip(range(321,336),'adbccbdbaddbddc')),
    '5250ffd7e9c446606a4923bcba962433222d441466259e565567e6d173cbde2b',
    'cb8e0341d0f6e64e7c3bc7b65dbd1e0e049d619d250839c9b11a2eda4e5c936e',
    [323,324,326,330],{})
assert {q['no'] for q in bank['questions'] if q['no'] <= 335} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268,280,287,288,291,294,301,309,310,317,323,324,326,330}==set(range(1,336))
check_new_batch('336-348',(336,348),[214],
    {'214':'9dae33dac4c992192f0147ff4fa5ac8e603cdb0495f9a86d0e32fbedb1c77b11'},
    dict(zip(range(336,349),'ddabdddcadaac')),
    'ae74ceb77b92130266969f8570aa4ac2149e37e2a51b7013d3d695f6d9d54f28',
    'f7404f3365353f97b0cb569076744aea09c8f12fa950c2c19a83784aedef942f',
    [336,337,342,344,347],{})
check_new_batch('349-361',(349,361),[215],
    {'215':'32e36ccc2b9911f2a2b0e8731affe43f7d92711701f0df87776e1cf9711a272a'},
    dict(zip(range(349,362),'bbddbdcbbcdda')),
    '0ab9048b36f27f8f62a472f7bbe0db1bf7a2325d9eeb01b75e04956e80328b61',
    '8d15cfbf0b8bc390d51eefdf03f5140ee05e77fa52e7af68a3443c6b9d0ccd9a',
    [351,358],{},status='CHAPTER COMPLETE LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED')
assert {q['no'] for q in bank['questions']} | {14,17,18,24,62,137,138,169,174,181,183,195,196,205,215,218,222,227,236,237,239,240,243,246,248,260,263,264,265,268,280,287,288,291,294,301,309,310,317,323,324,326,330,336,337,342,344,347,351,358}==set(range(1,362))
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['files'].count(name)==1 and idx['chapterCounts']['Biology|Cell: The Unit of Life']==1530
print('PASS Volume 1 Cell: The Unit of Life Q1–Q361: 311 cards, fifty holds, key p.216; chapter complete, PDF incomplete')
