#!/usr/bin/env python3
"""Independent source/page/key and chapter-routing guard for Test I Q1–Q15."""
import hashlib
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
d = json.loads((R / 'review-data/biology-full-test-1-dr-ali-v1-q1-15.json').read_text())
assert d['status'] == 'PARTIAL TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert d['source_pdf'] == 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['source_render_manifest_git_blob_sha'] == '50146eac87a06db763e8d0549fe04bd32027eae0'
assert d['section'] == 'XI Full Syllabus Test I' and d['source_question_span'] == [1, 15]
assert d['source_pdf_pages'] == [571] and d['source_page_render_sha256'] == {
    '571': '24120956d37dda7895ea092352a5b435d014d64a9f273c0fdd5ec2db2c46771e'}
assert d['printed_key_pdf_page'] == 579
assert d['printed_key_render_sha256'] == '7a27fab1ae3987b5b5cea49b110460ae2d583acc0482bccb0e57be93120ba76f'
keys_string = 'badbdbabdbccaba'
assert len(keys_string) == 15
keys = dict(zip(range(1, 16), keys_string))
assert d['verified_printed_keys'] == {str(n): keys[n] for n in range(1, 16)}
assert set(d['numbered_holds']) == {'3', '4', '5', '6', '9', '15'}
assert sha(canon(d['numbered_holds'])) == '2d14a5f5cc138e1cd223b7ca014dcdbc341e97fe7b3434bdc39567b76f9f71b8'
assert d['figures'] == {}
assert all(h['printed_key'] == keys[int(n)] and h['source_pdf_pages'] == [571] and h['reason']
           for n, h in d['numbered_holds'].items())
expected_routes = {1: 'Digestion and Absorption', 2: 'Biomolecules',
                   7: 'Diversity in the Living World', 8: 'Diversity in the Living World',
                   10: 'Diversity in the Living World',
                   **{n: 'Morphology and Anatomy of Flowering Plants' for n in range(11, 15)}}
assert [r['printed_question'] for r in d['published']] == sorted(expected_routes)
assert {r['printed_question']: r['chapter'] for r in d['published']} == expected_routes
assert len(d['bank_files']) == 4
cards = {}
for filename, digest in d['bank_files'].items():
    bank = json.loads((R / 'data' / filename).read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'full-test-1'
    assert bank['subject'] == 'Biology' and bank['sourcePdf'] == d['source_pdf']
    assert bank['exerciseLabel'] == ('Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q30; 8 holds excluded' if any(q['no'] >= 16 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q15; 6 holds excluded')
    first_batch = [q for q in bank['questions'] if q['no'] <= 15]
    assert sha(canon(first_batch)) == digest
    for q in first_batch:
        assert q['no'] not in cards
        assert q['c'] == q['topic'] == bank['chapter'] == expected_routes[q['no']]
        cards[q['no']] = (filename, q)
assert sorted(cards) == sorted(expected_routes)
for row in d['published']:
    n = row['printed_question']
    filename, q = cards[n]
    assert filename == row['bank_file'] and q['id'] == q['qKey'] == row['id'] == f'v1-full-test1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n]) - 96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['source'] == 'dr-ali' and q['section'] == 'full-test-1' and q['lockOrder'] is True
    assert q['sourcePage'] == row['pdf_page'] == 571 and q['sourcePages'] == row['pdf_pages'] == [571]
    assert q['sourcePdf'] == d['source_pdf'] and q['img'] == row['figure_refs'] == []
    assert q['optionImages'] == [[], [], [], []] and len(q['o']) == 4 and q['s']
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg, digest in [('571', d['source_page_render_sha256']['571']),
                   ('579', d['printed_key_render_sha256'])]:
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
index = json.loads((R / 'data/practice-bank-index.json').read_text())
for filename in d['bank_files']:
    assert index['files'].count(filename) == 1
assert index['chapterCounts']['Biology|Digestion and Absorption'] == 225
assert index['chapterCounts']['Biology|Biomolecules'] == 416
assert index['chapterCounts']['Biology|Diversity in the Living World'] == 5553
assert index['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants'] == 642
print('PASS Volume 1 Test I Q1–Q15: 9 routed scored, 6 held; next ledger checked separately')

second = json.loads((R / 'review-data/biology-full-test-1-dr-ali-v1-q16-30.json').read_text())
for field in ('source_pdf','source_sha256','source_render_manifest_git_blob_sha','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert second[field] == d[field]
assert second['status'] == d['status'] and second['source_question_span'] == [16, 30]
assert second['source_pdf_pages'] == [572, 573]
assert second['source_page_render_sha256'] == {
    '572': '645232de655a1541b84f8f7e7162fccb3d5443ed6f4d1dad00b3847acc608726',
    '573': '1c059bc3a736ca580072ca22df34b4bbf439ddc3d861a528e08735bbbc8a0220'}
second_letters = 'bbbcdacbbaddbcc'
assert len(second_letters) == 15
second_keys = dict(zip(range(16, 31), second_letters))
assert second['verified_printed_keys'] == {str(n): second_keys[n] for n in range(16, 31)}
assert set(second['numbered_holds']) == {'16','22'}
assert sha(canon(second['numbered_holds'])) == '2a73131597afd5f257f0cf3008c636cb57b9499e0a638fc05a06a9c4e036cf59'
assert second['figures'] == {}
assert all(h['printed_key'] == second_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {572,573}
           for n,h in second['numbered_holds'].items())
second_routes = {17:'Morphology and Anatomy of Flowering Plants',
                 **{n:'Diversity in the Living World' for n in (18,19,20,21,23,25,26,27,28,29)},
                 24:'Sexual Reproduction in Flowering Plants',30:'Sexual Reproduction in Flowering Plants'}
assert [r['printed_question'] for r in second['published']] == sorted(second_routes)
assert {r['printed_question']:r['chapter'] for r in second['published']} == second_routes
assert len(second['bank_files']) == 3
second_cards = {}
for filename, digest in second['bank_files'].items():
    bank = json.loads((R/'data'/filename).read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'full-test-1'
    assert bank['subject'] == 'Biology' and bank['sourcePdf'] == d['source_pdf']
    assert bank['exerciseLabel'] == 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q30; 8 holds excluded'
    batch = [q for q in bank['questions'] if 16 <= q['no'] <= 30]
    assert sha(canon(batch)) == digest
    for q in batch:
        assert q['no'] not in second_cards
        assert q['c'] == q['topic'] == bank['chapter'] == second_routes[q['no']]
        second_cards[q['no']] = (filename,q)
assert sorted(second_cards) == sorted(second_routes)
for row in second['published']:
    n = row['printed_question']
    filename,q = second_cards[n]
    assert filename == row['bank_file'] and q['id'] == q['qKey'] == row['id'] == f'v1-full-test1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(second_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['source'] == 'dr-ali' and q['section'] == 'full-test-1' and q['lockOrder'] is True
    assert q['sourcePage'] == row['pdf_page'] == 572
    assert q['sourcePages'] == row['pdf_pages'] == ([572,573] if n == 30 else [572])
    assert q['sourcePdf'] == d['source_pdf'] and q['img'] == row['figure_refs'] == []
    assert q['optionImages'] == [[],[],[],[]] and len(q['o']) == 4 and q['s']
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg, digest in second['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert sorted(list(cards) + list(second_cards) + [int(n) for n in d['numbered_holds']] + [int(n) for n in second['numbered_holds']]) == list(range(1,31))
assert index['chapterCounts']['Biology|Sexual Reproduction in Flowering Plants'] == 357
print('PASS Volume 1 Test I Q1–Q30: 22 routed scored, 8 held; Q31–Q90 unreviewed')
