#!/usr/bin/env python3
"""Guard source-verified start of XI Full Syllabus Test II (numeric 1–4 key)."""
import hashlib
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-diversity-in-the-living-world-dr-ali-v1-full-test2-q1-10.json'
d = json.loads((R/'review-data/biology-full-test-2-dr-ali-v1-q1-10.json').read_text())
bank = json.loads((R/'data'/name).read_text())
assert d['status'] == 'PARTIAL TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert d['source_pdf'] == bank['sourcePdf'] == 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['source_render_manifest_git_blobs'] == {'571-586':'50146eac87a06db763e8d0549fe04bd32027eae0',
                                                '587-597':'a04884a515c45868bb3e689b5cd4366e0bcebf76'}
assert d['section'] == 'XI Full Syllabus Test II' and d['source_question_span'] == [1,10]
assert d['source_pdf_pages'] == [580,581] and d['source_page_render_sha256'] == {
    '580':'2a7373a7cec0c28028a41da6899ebd30e3358967aa5c26e02c1c007baa365913',
    '581':'f910f5965c9e82aacfbbd2c4392e42a2dc288eb0f4df4bbb94542ef2fd66f3e2'}
assert d['printed_key_pdf_page'] == 589 and d['printed_key_render_sha256'] == 'f6dcb49511ee43540f7b37d3319c90fa87f941bdbc3bbc21f0d8706dd5886fd2'
keys = '2434224141'
assert d['verified_printed_keys'] == {str(n):keys[n-1] for n in range(1,11)}
assert set(d['numbered_holds']) == {'6','7','10'}
assert sha(canon(d['numbered_holds'])) == '1b38d672c5a22bac98b1062c2a445bf7d508f24eb04a1485b828056981507ffb'
assert all(h['printed_key'] == keys[int(n)-1] and h['reason'] and set(h['source_pdf_pages']) <= {580,581}
           for n,h in d['numbered_holds'].items())
assert d['figures'] == {}
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'full-test-2'
assert bank['exerciseLabel'] == 'Volume 1 · XI Full Syllabus Test II · source-reviewed Q1–Q90; 21 holds excluded'
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Diversity in the Living World'
first_cards=[q for q in bank['questions'] if q['no']<=10]
assert [q['no'] for q in first_cards] == [1,2,3,4,5,8,9]
assert d['bank_files'] == {name:sha(canon(first_cards))}
assert sha(canon(first_cards)) == '4fcb8fc650dd0719b8b53240302b327fa507661dbe09445c626734b2b337fc93'
assert [row['printed_question'] for row in d['published']] == [q['no'] for q in first_cards]
for q,row in zip(first_cards,d['published']):
    n=q['no']
    assert row['bank_file'] == name and row['chapter'] == bank['chapter'] == q['c'] == q['topic']
    assert q['id'] == q['qKey'] == row['id'] == f'v1-full-test2-q{n:03d}'
    assert q['a'] == row['printed_key'] == int(keys[n-1]) and q['acceptedCorrect'] == [q['a']-1]
    assert q['source'] == 'dr-ali' and q['section'] == 'full-test-2' and q['lockOrder'] is True
    assert q['sourcePage'] == row['pdf_page'] == 580 and q['sourcePages'] == row['pdf_pages'] == [580]
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg,digest in (*d['source_page_render_sha256'].items(),('589',d['printed_key_render_sha256'])):
    folder = '571-586' if int(pg)<=586 else '587-597'
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes()) == digest
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Diversity in the Living World']==6071
print('PASS Volume 1 XI Test II Q1–Q10: 7 routed scored, 3 held; next ledger checked separately')

second=json.loads((R/'review-data/biology-full-test-2-dr-ali-v1-q11-26.json').read_text())
for field in ('source_pdf','source_sha256','source_render_manifest_git_blobs','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert second[field]==d[field]
assert second['status']==d['status'] and second['source_question_span']==[11,26]
assert second['source_pdf_pages']==[581,582] and second['source_page_render_sha256']=={
    '581':'f910f5965c9e82aacfbbd2c4392e42a2dc288eb0f4df4bbb94542ef2fd66f3e2',
    '582':'a004b9026208c9156469f49b8584d54fc0454b172d45c5473b748a271bcaf0a6'}
second_keys='1144133343442322'
assert second['verified_printed_keys']=={str(n):second_keys[n-11] for n in range(11,27)}
assert set(second['numbered_holds'])=={'14','15','18','21','22','23'}
assert sha(canon(second['numbered_holds']))=='becb71b121ce1942895621104aabf20ca5db876340236b0f6fa77730cf331999'
assert second['figures']=={}
assert len(second['bank_files'])==4
assert [r['printed_question'] for r in second['published']]==[n for n in range(11,27) if str(n) not in second['numbered_holds']]
second_cards={}
for filename,digest in second['bank_files'].items():
    b=json.loads((R/'data'/filename).read_text())
    assert b['sourceId']=='dr-ali' and b['exercise']=='full-test-2' and b['subject']=='Biology' and b['sourcePdf']==d['source_pdf']
    assert b['exerciseLabel']=='Volume 1 · XI Full Syllabus Test II · source-reviewed Q1–Q90; 21 holds excluded'
    subset=[q for q in b['questions'] if 11<=q['no']<=26]
    assert sha(canon(subset))==digest
    for q in subset:
        assert q['no'] not in second_cards and q['c']==q['topic']==b['chapter']
        second_cards[q['no']]=(filename,q)
assert sorted(second_cards)==[r['printed_question'] for r in second['published']]
for row in second['published']:
    n=row['printed_question'];filename,q=second_cards[n];pg=581 if n<=18 else 582
    assert row['bank_file']==filename and row['chapter']==q['c']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test2-q{n:03d}'
    assert q['a']==row['printed_key']==int(second_keys[n-11]) and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-2' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==[pg]
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in second['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([q['no'] for q in first_cards]+list(second_cards)+[int(n) for batch in (d,second) for n in batch['numbered_holds']])==list(range(1,27))
assert index['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants']==2189
assert index['chapterCounts']['Biology|Respiration in Plants']==999
assert index['chapterCounts']['Biology|Cell Cycle and Cell Division']==1236
print('PASS Volume 1 XI Test II Q1–Q26: 17 routed scored, 9 held; next ledger checked separately')

third=json.loads((R/'review-data/biology-full-test-2-dr-ali-v1-q27-38.json').read_text())
for field in ('source_pdf','source_sha256','source_render_manifest_git_blobs','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert third[field]==d[field]
assert third['status']==d['status'] and third['source_question_span']==[27,38]
assert third['source_pdf_pages']==[582,583] and third['source_page_render_sha256']=={
    '582':'a004b9026208c9156469f49b8584d54fc0454b172d45c5473b748a271bcaf0a6',
    '583':'2823bdc1bc2a13f81e1506f7ffea48ef2b882c744fbfd903d6170630c3ca7ed1'}
third_keys='322112122322'
assert third['verified_printed_keys']=={str(n):third_keys[n-27] for n in range(27,39)}
assert set(third['numbered_holds'])=={'28','30','31','36'}
assert sha(canon(third['numbered_holds']))=='868dcc12ee3a0afc8aac88e1f674074ff6a4f359081c0a3e726c5d0eefb7e4d8'
assert third['figures']=={} and len(third['bank_files'])==5
assert [r['printed_question'] for r in third['published']]==[n for n in range(27,39) if str(n) not in third['numbered_holds']]
third_cards={}
for filename,digest in third['bank_files'].items():
    b=json.loads((R/'data'/filename).read_text())
    assert b['sourceId']=='dr-ali' and b['exercise']=='full-test-2' and b['subject']=='Biology' and b['sourcePdf']==d['source_pdf']
    assert b['exerciseLabel']=='Volume 1 · XI Full Syllabus Test II · source-reviewed Q1–Q90; 21 holds excluded'
    subset=[q for q in b['questions'] if 27<=q['no']<=38]
    assert sha(canon(subset))==digest
    assert index['files'].count(filename)==1
    for q in subset:
        assert q['no'] not in third_cards and q['c']==q['topic']==b['chapter']
        third_cards[q['no']]=(filename,q)
assert sorted(third_cards)==[r['printed_question'] for r in third['published']]
for row in third['published']:
    n=row['printed_question'];filename,q=third_cards[n];pg=582 if n==27 else 583
    pages=[582,583] if n==27 else [583]
    assert row['bank_file']==filename and row['chapter']==q['c']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test2-q{n:03d}'
    assert q['a']==row['printed_key']==int(third_keys[n-27]) and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-2' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in third['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([q['no'] for q in first_cards]+list(second_cards)+list(third_cards)+[int(n) for batch in (d,second,third) for n in batch['numbered_holds']])==list(range(1,39))
assert index['chapterCounts']['Biology|Transport in Plants']==219
assert index['chapterCounts']['Biology|Mineral Nutrition']==167
assert index['chapterCounts']['Biology|Photosynthesis in Plants']==1389
print('PASS Volume 1 XI Test II Q1–Q38: 25 routed scored, 13 held; next ledger checked separately')

fourth=json.loads((R/'review-data/biology-full-test-2-dr-ali-v1-q39-48.json').read_text())
for field in ('status','source_pdf','source_sha256','source_render_manifest_git_blobs','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert fourth[field]==d[field]
assert fourth['source_question_span']==[39,48] and fourth['source_pdf_pages']==[584]
assert fourth['source_page_render_sha256']=={'584':'f407e7993ce5edd77b57b41583ef6b0c79344584d99b0c2a02e36c35e5d8d8f4'}
fourth_keys='4313241211'
assert fourth['verified_printed_keys']=={str(n):fourth_keys[n-39] for n in range(39,49)}
assert fourth['numbered_holds']==fourth['figures']=={}
assert [r['printed_question'] for r in fourth['published']]==list(range(39,49))
fourth_cards={}
for filename,digest in fourth['bank_files'].items():
    b=json.loads((R/'data'/filename).read_text())
    assert b['sourceId']=='dr-ali' and b['exercise']=='full-test-2' and b['subject']=='Biology' and b['sourcePdf']==d['source_pdf']
    assert b['exerciseLabel']=='Volume 1 · XI Full Syllabus Test II · source-reviewed Q1–Q90; 21 holds excluded'
    subset=[q for q in b['questions'] if 39<=q['no']<=48]
    assert sha(canon(subset))==digest
    assert index['files'].count(filename)==1
    for q in subset:
        assert q['no'] not in fourth_cards and q['c']==q['topic']==b['chapter']
        fourth_cards[q['no']]=(filename,q)
assert sorted(fourth_cards)==list(range(39,49))
for row in fourth['published']:
    n=row['printed_question'];filename,q=fourth_cards[n]
    assert row['bank_file']==filename and row['chapter']==q['c']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test2-q{n:03d}'
    assert q['a']==row['printed_key']==int(fourth_keys[n-39]) and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-2' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==584 and q['sourcePages']==row['pdf_pages']==[584]
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
image=R/'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-0584.jpg'
if image.exists():assert sha(image.read_bytes())==fourth['source_page_render_sha256']['584']
assert sorted([q['no'] for q in first_cards]+list(second_cards)+list(third_cards)+list(fourth_cards)+[int(n) for batch in (d,second,third,fourth) for n in batch['numbered_holds']])==list(range(1,49))
assert index['chapterCounts']['Biology|Plant Growth and Development']==989
assert index['chapterCounts']['Biology|Structural Organisation in Animals']==1422
assert index['chapterCounts']['Biology|Animal Kingdom']==1589
print('PASS Volume 1 XI Test II Q1–Q48: 35 routed scored, 13 held; next ledgers checked separately')

# The last two bounded ledgers finish Test II, while Test III remains untouched.
reviewed=[d,second,third,fourth]
all_scored={q['no']:q for batch in (first_cards, [q for _,q in second_cards.values()],
                              [q for _,q in third_cards.values()], [q for _,q in fourth_cards.values()]) for q in batch}
for label,span,keys,pages,expected_holds,hold_digest in (
    ('q49-68',[49,68],'14322323143414232443',[585,586],{'49','57','58','59','63'},'7e4a6cb5f01b223602c94ebe10ada817b70bf776e4f402eaa1a9368439db6a21'),
    ('q69-90',[69,90],'4232314233113143421324',[586,587,588],{'73','74','76'},'1a6be049815a51d56587f5eb53b431341473535e92bf776160f84724fc61de93')):
    ledger=json.loads((R/f'review-data/biology-full-test-2-dr-ali-v1-{label}.json').read_text())
    reviewed.append(ledger)
    assert ledger['status']==('COMPLETE TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED' if label=='q69-90' else d['status'])
    for field in ('source_pdf','source_sha256','source_render_manifest_git_blobs','section',
                  'printed_key_pdf_page','printed_key_render_sha256'):
        assert ledger[field]==d[field]
    assert ledger['source_question_span']==span and ledger['source_pdf_pages']==pages
    assert ledger['verified_printed_keys']=={str(n):keys[n-span[0]] for n in range(span[0],span[1]+1)}
    assert set(ledger['numbered_holds'])==expected_holds
    assert sha(canon(ledger['numbered_holds']))==hold_digest
    assert ledger['figures']=={}
    for n,h in ledger['numbered_holds'].items():
        assert h['printed_key']==keys[int(n)-span[0]] and h['reason'] and set(h['source_pdf_pages'])<=set(pages)
    for pg,digest in ledger['source_page_render_sha256'].items():
        folder='571-586' if int(pg)<=586 else '587-597'
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    batch_cards={}
    for filename,digest in ledger['bank_files'].items():
        b=json.loads((R/'data'/filename).read_text())
        assert b['sourceId']=='dr-ali' and b['exercise']=='full-test-2' and b['subject']=='Biology' and b['sourcePdf']==d['source_pdf']
        assert b['exerciseLabel']=='Volume 1 · XI Full Syllabus Test II · source-reviewed Q1–Q90; 21 holds excluded'
        assert index['files'].count(filename)==1
        subset=[q for q in b['questions'] if span[0]<=q['no']<=span[1]]
        assert sha(canon(subset))==digest
        for q in subset:
            assert q['no'] not in all_scored and q['no'] not in batch_cards and q['c']==q['topic']==b['chapter']
            batch_cards[q['no']]=(filename,q)
    assert sorted(batch_cards)==[r['printed_question'] for r in ledger['published']]
    for row in ledger['published']:
        n=row['printed_question'];filename,q=batch_cards[n]
        assert row['bank_file']==filename and row['chapter']==q['c']
        assert q['id']==q['qKey']==row['id']==f'v1-full-test2-q{n:03d}'
        assert q['a']==row['printed_key']==int(keys[n-span[0]]) and q['acceptedCorrect']==[q['a']-1]
        assert q['source']=='dr-ali' and q['section']=='full-test-2' and q['lockOrder'] is True
        assert q['sourcePage']==row['pdf_page'] and q['sourcePages']==row['pdf_pages']
        assert set(q['sourcePages'])<=set(pages) and q['sourcePage'] in q['sourcePages']
        assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
        assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    all_scored.update((n,q) for n,(_,q) in batch_cards.items())
all_held={int(n) for batch in reviewed for n in batch['numbered_holds']}
assert len(all_scored)==69 and len(all_held)==21 and not (all_scored.keys() & all_held)
assert sorted(all_scored.keys() | all_held)==list(range(1,91))
print('PASS Volume 1 XI Test II Q1–Q90: 69 routed scored, 21 explicitly held; Test III reviewed separately')
