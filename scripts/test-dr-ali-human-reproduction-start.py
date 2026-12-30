#!/usr/bin/env python3
"""Guard only the individually reviewed Human Reproduction Q1–Q29 source cells."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
bank_name = 'biology-human-reproduction-dr-ali-ex1.json'
audit_name = 'biology-human-reproduction-dr-ali-v2-q1-12.json'
bank = json.loads((ROOT / 'data' / bank_name).read_text())
audit = json.loads((ROOT / 'review-data' / audit_name).read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
assert bank['sourceId'] == 'dr-ali' and bank['subject'] == 'Biology' and bank['exercise'] == 'ex1'
assert bank['sourcePdf'] == audit['source_pdf'] == source
assert audit['source_sha256'] == '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert audit['source_render_manifest_git_blob_sha'] == '1a0bd12d6232a5c52f731cc2fe2ece85de4c2a65'
assert audit['key_render_manifest_git_blob_sha'] == 'e5c51370423811bc153ea5c44ce36e0f9040d6e7'
assert bank['chapter'] == audit['chapter'] == 'Human Reproduction' and audit['bank_file'] == bank_name
assert audit['source_question_span'] == [1, 12] and audit['source_pdf_pages'] == [32, 33]
assert audit['printed_key_pdf_page'] == 61
assert audit['source_page_render_sha256'] == {
    '32': '05fce180c0cd6a617302fc26675530f8228e4e70b99ff8c782051f025311e3f4',
    '33': '937d7924276c38ff5e2fdfd15fa08d401de3795dc36975687d0db7a235939810',
}
assert audit['printed_key_render_sha256'] == 'eba5d5a0d5169c6abe388c34e371aa92cd84458bc191bcfb5d3f15eeb81e98c0'
keys = 'dacbcbdbbabd'
assert audit['verified_printed_keys'] == dict(zip(map(str, range(1, 13)), keys))
assert sorted(map(int, audit['numbered_holds'])) == [1, 2, 3, 5, 7, 10, 12]
assert all(audit['numbered_holds'].values())
assert [row['printed_question'] for row in audit['published']] == [4, 6, 8, 9, 11]
assert set(map(int, audit['numbered_holds'])) | {r['printed_question'] for r in audit['published']} == set(range(1, 13))
qs = bank['questions']
assert [q['no'] for q in qs[:16]] == [4, 6, 8, 9, 11, 14, 15, 16, 17, 18, 19, 22, 23, 24, 28, 29]
assert sha(canon(qs[:5])) == audit['batch_questions_sha256']
for q, row in zip(qs[:5], audit['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'hr-dr-ali-v2-q{n:03}'
    assert row['printed_question'] == n and q['a'] == row['printed_key'] == ord(keys[n-1]) - 96
    assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (32 if n <= 9 else 33)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert len(q['o']) == 4 and all(q['o']) and q['optionImages'] == [[], [], [], []]
    assert q['img'] == ([audit['figures'][str(n)]['ref']] if str(n) in audit['figures'] else [])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for n, page, box, filename in (
    (9, 32, [1870, 1680, 2440, 2215], 'biology-human-reproduction-dr-ali-v2-q009-male-system.png'),
    (11, 33, [600, 225, 2300, 1435], 'biology-human-reproduction-dr-ali-v2-q011-testosterone-feedback.png'),
):
    fig = audit['figures'][str(n)]
    assert fig['printed_question'] == n and fig['source_page'] == page and fig['source_crop_xyxy'] == box
    assert fig['ref'] == 'pdf-figures/' + filename
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
second = json.loads((ROOT / 'review-data/biology-human-reproduction-dr-ali-v2-q13-18.json').read_text())
assert second['source_pdf'] == source and second['source_sha256'] == audit['source_sha256']
assert second['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert second['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert second['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert second['chapter'] == bank['chapter'] and second['bank_file'] == bank_name
assert second['source_question_span'] == [13, 18] and second['source_pdf_pages'] == [34, 35]
assert second['source_page_render_sha256'] == {
    '34': 'a68bdc10f556159b5924b9133b57ee30ca06ec8f13b676e0290ca29ede7498ae',
    '35': 'adebcf25e5535b45addc7b6cd7962ec0c7b19190ef2817da73ddecf22e8d2ddf',
}
assert second['verified_printed_keys'] == dict(zip(map(str, range(13, 19)), 'bacbad'))
assert sorted(map(int, second['numbered_holds'])) == [13] and all(second['numbered_holds'].values())
assert [r['printed_question'] for r in second['published']] == [14, 15, 16, 17, 18]
assert set(map(int, second['numbered_holds'])) | {r['printed_question'] for r in second['published']} == set(range(13, 19))
assert sha(canon(qs[5:10])) == second['batch_questions_sha256']
for q, row in zip(qs[5:10], second['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'hr-dr-ali-v2-q{n:03}'
    assert row['printed_question'] == n and q['a'] == row['printed_key'] == ord('bacbad'[n-13]) - 96
    assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (34 if n < 16 else 35)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert len(q['o']) == 4 and all(q['o']) and q['optionImages'] == [[], [], [], []]
    assert q['img'] == [second['figures'][str(n)]['ref']]
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for n, page, box, filename in (
    (14, 34, [710, 1190, 2540, 1760], 'female-tract'),
    (15, 34, [1570, 2370, 2510, 3230], 'female-system'),
    (16, 35, [1460, 285, 2660, 940], 'mammary-gland'),
    (17, 35, [280, 1130, 2470, 2210], 'menstrual-cycle'),
    (18, 35, [1620, 2350, 2700, 3170], 'testis-section'),
):
    fig = second['figures'][str(n)]
    assert fig['printed_question'] == n and fig['source_page'] == page and fig['source_crop_xyxy'] == box
    assert fig['ref'] == f'pdf-figures/biology-human-reproduction-dr-ali-v2-q{n:03}-{filename}.png'
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
third = json.loads((ROOT / 'review-data/biology-human-reproduction-dr-ali-v2-q19-23.json').read_text())
assert third['source_pdf'] == source and third['source_sha256'] == audit['source_sha256']
assert third['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert third['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert third['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert third['chapter'] == bank['chapter'] and third['bank_file'] == bank_name
assert third['source_question_span'] == [19, 23] and third['source_pdf_pages'] == [36, 37]
assert third['source_page_render_sha256'] == {
    '36': '6c31723851e006af23a323dfbb0447a06734cb15d8a6c51dd4dcace852d4eda7',
    '37': 'e23dbec6fe05bb8f6b1fcd4b727fa04d775834d5e08de391982247ba06821198',
}
assert third['verified_printed_keys'] == dict(zip(map(str, range(19, 24)), 'dcdbd'))
assert sorted(map(int, third['numbered_holds'])) == [20, 21] and all(third['numbered_holds'].values())
assert [r['printed_question'] for r in third['published']] == [19, 22, 23]
assert set(map(int, third['numbered_holds'])) | {r['printed_question'] for r in third['published']} == set(range(19, 24))
assert sha(canon(qs[10:13])) == third['batch_questions_sha256']
for q, row in zip(qs[10:13], third['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'hr-dr-ali-v2-q{n:03}'
    assert row['printed_question'] == n and q['a'] == row['printed_key'] == ord('dcdbd'[n-19]) - 96
    assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (36 if n == 19 else 37)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert len(q['o']) == 4 and all(q['o']) and q['optionImages'] == [[], [], [], []]
    assert q['img'] == [third['figures'][str(n)]['ref']]
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for n, page, box, tag in (
    (19, 36, [630, 210, 2090, 875], 'female-sagittal'),
    (22, 37, [900, 715, 1890, 1560], 'male-system'),
    (23, 37, [730, 1900, 2050, 2690], 'ovarian-hormones'),
):
    fig = third['figures'][str(n)]
    assert fig['printed_question'] == n and fig['source_page'] == page and fig['source_crop_xyxy'] == box
    assert fig['ref'] == f'pdf-figures/biology-human-reproduction-dr-ali-v2-q{n:03}-{tag}.png'
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
fourth = json.loads((ROOT / 'review-data/biology-human-reproduction-dr-ali-v2-q24-29.json').read_text())
assert fourth['source_pdf'] == source and fourth['source_sha256'] == audit['source_sha256']
assert fourth['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert fourth['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert fourth['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert fourth['chapter'] == bank['chapter'] and fourth['bank_file'] == bank_name
assert fourth['source_question_span'] == [24, 29] and fourth['source_pdf_pages'] == [38, 39]
assert fourth['source_page_render_sha256'] == {
    '38': '28d3c007facef37069fa56eac05403b904a09c89e6f83b60272f51e174cf24eb',
    '39': '49284c87dcf907da7acf5a3f92e995aa68bfc842bc1fd14f2cc40d944d94bb82',
}
assert fourth['verified_printed_keys'] == dict(zip(map(str, range(24, 30)), 'cacacc'))
assert sorted(map(int, fourth['numbered_holds'])) == [25, 26, 27] and all(fourth['numbered_holds'].values())
assert [r['printed_question'] for r in fourth['published']] == [24, 28, 29]
assert set(map(int, fourth['numbered_holds'])) | {r['printed_question'] for r in fourth['published']} == set(range(24, 30))
assert sha(canon(qs[13:16])) == fourth['batch_questions_sha256']
for q, row in zip(qs[13:16], fourth['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'hr-dr-ali-v2-q{n:03}'
    assert row['printed_question'] == n and q['a'] == row['printed_key'] == ord('cacacc'[n-24]) - 96
    assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (38 if n == 24 else 39)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert len(q['o']) == 4 and all(q['o']) and q['optionImages'] == [[], [], [], []]
    assert q['img'] == ([fourth['figures'][str(n)]['ref']] if str(n) in fourth['figures'] else [])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for n, page, box, tag in (
    (28, 39, [250, 900, 2510, 1770], 'gametogenesis'),
    (29, 39, [780, 2340, 2100, 2910], 'hormone-cycle'),
):
    fig = fourth['figures'][str(n)]
    assert fig['printed_question'] == n and fig['source_page'] == page and fig['source_crop_xyxy'] == box
    assert fig['ref'] == f'pdf-figures/biology-human-reproduction-dr-ali-v2-q{n:03}-{tag}.png'
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for directory, n, digest in (
    ('volume-2-review-32-47', 32, audit['source_page_render_sha256']['32']),
    ('volume-2-review-32-47', 33, audit['source_page_render_sha256']['33']),
    ('volume-2-review-32-47', 34, second['source_page_render_sha256']['34']),
    ('volume-2-review-32-47', 35, second['source_page_render_sha256']['35']),
    ('volume-2-review-32-47', 36, third['source_page_render_sha256']['36']),
    ('volume-2-review-32-47', 37, third['source_page_render_sha256']['37']),
    ('volume-2-review-32-47', 38, fourth['source_page_render_sha256']['38']),
    ('volume-2-review-32-47', 39, fourth['source_page_render_sha256']['39']),
    ('volume-2-review-48-61', 61, audit['printed_key_render_sha256']),
):
    page = ROOT / 'source-pdfs/dr-ali-review' / directory / f'pdf-page-{n:04}.jpg'
    if page.exists():
        assert sha(page.read_bytes()) == digest
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(bank_name) == 1
assert catalog['chapterCounts']['Biology|Human Reproduction'] == 1458
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 3 Human Reproduction Q1–Q260: 172' in report
print('PASS Dr. Ali Volume 2 Human Reproduction Q1–Q29: 16 source/key-reviewed cards, 13 numbered holds; rest of PDF incomplete')
