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
    assert bank['exerciseLabel'] == ('Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q90; 21 holds excluded' if any(q['no'] >= 53 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q52; 14 holds excluded' if any(q['no'] >= 31 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q30; 8 holds excluded' if any(q['no'] >= 16 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q15; 6 holds excluded')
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
assert index['chapterCounts']['Biology|Digestion and Absorption'] == 242
assert index['chapterCounts']['Biology|Biomolecules'] == 1386
assert index['chapterCounts']['Biology|Diversity in the Living World'] == 6071
assert index['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants'] == 2189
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
    assert bank['exerciseLabel'] == ('Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q90; 21 holds excluded' if any(q['no'] >= 53 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q52; 14 holds excluded' if any(q['no'] >= 31 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q30; 8 holds excluded')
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
assert index['chapterCounts']['Biology|Sexual Reproduction in Flowering Plants'] == 1369
print('PASS Volume 1 Test I Q1–Q30: 22 routed scored, 8 held; next ledger checked separately')

third = json.loads((R / 'review-data/biology-full-test-1-dr-ali-v1-q31-52.json').read_text())
for field in ('source_pdf','source_sha256','source_render_manifest_git_blob_sha','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert third[field] == d[field]
assert third['status'] == d['status'] and third['source_question_span'] == [31, 52]
assert third['source_pdf_pages'] == [573, 574]
assert third['source_page_render_sha256'] == {
    '573': '1c059bc3a736ca580072ca22df34b4bbf439ddc3d861a528e08735bbbc8a0220',
    '574': '3538cf61dac1e20d6f98a49abbe7408181bfb569bcb272b5dbf2a83d7cc9bbf3'}
third_letters = 'ccdccaccbdcbdaadccbaab'
assert len(third_letters) == 22
third_keys = dict(zip(range(31, 53), third_letters))
assert third['verified_printed_keys'] == {str(n): third_keys[n] for n in range(31, 53)}
assert set(third['numbered_holds']) == {'32','40','41','45','46','52'}
assert sha(canon(third['numbered_holds'])) == '36bbda42c457d50151f6930c3194851dac36f78392d5314b08d02e3a6e70449a'
assert third['figures'] == {}
third_routes = {n:'Diversity in the Living World' for n in (31,33,34,35,36,37,38,39,43,47,50)}
third_routes.update({n:'Morphology and Anatomy of Flowering Plants' for n in (42,48,49)})
third_routes.update({44:'Mineral Nutrition',51:'Photosynthesis in Plants'})
assert [r['printed_question'] for r in third['published']] == sorted(third_routes)
assert {r['printed_question']:r['chapter'] for r in third['published']} == third_routes
assert len(third['bank_files']) == 4
third_cards = {}
for filename,digest in third['bank_files'].items():
    bank = json.loads((R/'data'/filename).read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'full-test-1'
    assert bank['subject'] == 'Biology' and bank['sourcePdf'] == d['source_pdf']
    assert bank['exerciseLabel'] == ('Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q90; 21 holds excluded' if any(q['no'] >= 53 for q in bank['questions']) else 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q52; 14 holds excluded')
    batch = [q for q in bank['questions'] if 31 <= q['no'] <= 52]
    assert sha(canon(batch)) == digest
    for q in batch:
        assert q['no'] not in third_cards
        assert q['c'] == q['topic'] == bank['chapter'] == third_routes[q['no']]
        third_cards[q['no']] = (filename,q)
assert sorted(third_cards) == sorted(third_routes)
for row in third['published']:
    n = row['printed_question']
    filename,q = third_cards[n]
    assert filename == row['bank_file'] and q['id'] == q['qKey'] == row['id'] == f'v1-full-test1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(third_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['source'] == 'dr-ali' and q['section'] == 'full-test-1' and q['lockOrder'] is True
    assert q['sourcePage'] == row['pdf_page'] == (573 if n <= 41 else 574)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['sourcePdf'] == d['source_pdf'] and q['img'] == row['figure_refs'] == []
    assert q['optionImages'] == [[],[],[],[]] and len(q['o']) == 4 and q['s']
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg,digest in third['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert sorted(list(cards)+list(second_cards)+list(third_cards)+[int(n) for batch in (d,second,third) for n in batch['numbered_holds']]) == list(range(1,53))
assert index['chapterCounts']['Biology|Mineral Nutrition'] == 167
assert index['chapterCounts']['Biology|Photosynthesis in Plants'] == 1389
print('PASS Volume 1 Test I Q1–Q52: 38 routed scored, 14 held; final ledger checked separately')

last = json.loads((R/'review-data/biology-full-test-1-dr-ali-v1-q53-90.json').read_text())
for field in ('source_pdf','source_sha256','source_render_manifest_git_blob_sha','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert last[field] == d[field]
assert last['status'] == 'COMPLETE TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert last['source_question_span'] == [53,90] and last['source_pdf_pages'] == [575,576,577,578]
assert last['source_page_render_sha256'] == {
    '575': '17ebf6e6e9f19a06c542023b35f6f3013a82b0bfbcc0e7838ae969e0041587ef',
    '576': 'd60074c1ee892f7c9644022b2d648d6342c291eca98e11173c01ce4a8e2b774c',
    '577': '85ed34d525d96ca73cf3eee8bcb87853ec58234f039bb408259ae5062f7d9068',
    '578': '32448e0d677bb8d6a15f7e46e9be02e4206ed46d54f6ac37c459b00f1c7ce285'}
last_letters = 'adcbdbbbadabbcbabbbabbcbcdaadcdbcbbbcd'
assert len(last_letters) == 38
last_keys = dict(zip(range(53,91), last_letters))
assert last['verified_printed_keys'] == {str(n):last_keys[n] for n in range(53,91)}
assert set(last['numbered_holds']) == {'59','61','64','69','75','81','85'}
assert sha(canon(last['numbered_holds'])) == '7edc46f8e9dc237e6b9a77e2ce71251a30066e1d829e2d7735eaaa3c1d42447a'
assert last['figures'] == {}
assert len(last['bank_files']) == 13
assert [r['printed_question'] for r in last['published']] == [n for n in range(53,91) if str(n) not in last['numbered_holds']]
last_cards = {}
for filename,digest in last['bank_files'].items():
    bank = json.loads((R/'data'/filename).read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'full-test-1'
    assert bank['subject'] == 'Biology' and bank['sourcePdf'] == d['source_pdf']
    assert bank['exerciseLabel'] == 'Volume 1 · XI Full Syllabus Test I · source-reviewed Q1–Q90; 21 holds excluded'
    batch = [q for q in bank['questions'] if 53<=q['no']<=90]
    assert sha(canon(batch)) == digest
    for q in batch:
        assert q['no'] not in last_cards and q['c'] == q['topic'] == bank['chapter']
        last_cards[q['no']] = (filename,q)
assert sorted(last_cards) == [r['printed_question'] for r in last['published']]
for row in last['published']:
    n=row['printed_question'];filename,q=last_cards[n]
    pg = 575 if n<=63 else 576 if n<=73 else 577 if n<=81 else 578
    pages = [576,577] if n==73 else [pg]
    assert filename == row['bank_file'] and q['c'] == row['chapter']
    assert q['id'] == q['qKey'] == row['id'] == f'v1-full-test1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(last_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['source'] == 'dr-ali' and q['section'] == 'full-test-1' and q['lockOrder'] is True
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['sourcePdf'] == d['source_pdf'] and q['img'] == row['figure_refs'] == []
    assert q['optionImages'] == [[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg,digest in last['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-571-586/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
holds=[int(n) for batch in (d,second,third,last) for n in batch['numbered_holds']]
assert len(holds)==21 and sorted(list(cards)+list(second_cards)+list(third_cards)+list(last_cards)+holds)==list(range(1,91))
expected_counts={'Digestion and Absorption':242,'Diversity in the Living World':6071,'Morphology and Anatomy of Flowering Plants':2189,'Mineral Nutrition':167,'Sexual Reproduction in Flowering Plants':1369,'Cell Cycle and Cell Division':1236,'Molecular Basis of Inheritance':1992,'Chemical Coordination and Integration':1283,'Human Reproduction':1458,'Biotechnology and its Applications':1057,'Strategies for Enhancement in Food Production':72,'Organisms and Populations':938,'Transport in Plants':219}
for chapter,count in expected_counts.items():
    assert index['chapterCounts']['Biology|'+chapter]==count
print('PASS Volume 1 XI Full Syllabus Test I Q1–Q90: 69 routed scored, 21 numbered holds; production unverified')
