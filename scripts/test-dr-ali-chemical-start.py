#!/usr/bin/env python3
"""Guard partial Volume 1 Chemical Coordination Q1–Q26; later cells unreviewed."""
import hashlib
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-chemical-coordination-and-integration-dr-ali-ex1b.json'
chapter = 'Chemical Coordination and Integration'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
bank = json.loads((R / 'data' / name).read_text())
d = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q1-26.json').read_text())
assert d['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert d['source_pdf'] == bank['sourcePdf'] == source and d['chapter'] == bank['chapter'] == chapter
assert d['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['source_render_manifest_git_blob_shas'] == {
    '549-564': 'b06aaef67792e89f2b9576650a03b28fe50cc323',
    '565-570': 'c5b54c8fd1934030e90bac5946aa66a56d0f1542'}
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b' and bank['subject'] == 'Biology'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 22 · source-reviewed Q1–Q93; 13 holds excluded'
assert d['bank_file'] == name and d['source_question_span'] == [1, 26]
assert d['source_pdf_pages'] == [549, 550, 551, 552] and d['printed_key_pdf_page'] == 570
assert d['source_page_render_sha256'] == {
    '549': 'e1efe3c64e2e2504fe8bad4b19d86bd189fc96b06dff935a7bdfc3431d4cfa18',
    '550': '382d80b18976b1840e470d3ca9ed68385c346a2c744765def28aeccaaaacc849',
    '551': 'fc42f2be3fe72c4b215829193463c05086b6f4493d806d7ef31ab5c6f1d2e980',
    '552': '9baaef857967cc4ef7d458e4e1f44ae03ad20f81fd2db1f8f95312e45bd6362d'}
assert d['printed_key_render_sha256'] == 'a83568bffa739b55811d8c63f9dff94edf6e7c11f637250440a1018b8ae5f9bd'
letters = 'aaddbdcbdddacabdbdbadcacbc'
assert len(letters) == 26
keys = dict(zip(range(1, 27), letters))
assert d['verified_printed_keys'] == {str(n): keys[n] for n in range(1, 27)}
assert set(d['numbered_holds']) == {'4', '13', '21', '25'}
assert sha(canon(d['numbered_holds'])) == '7b3cee4f3b8c4fc7a959393d52c64185c00374424e1901b595965d644f270b6c'
assert d['figures'] == {}
assert all(h['printed_key'] == keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {549, 550, 551, 552}
           for n, h in d['numbered_holds'].items())
first_cards = [q for q in bank['questions'] if q['no'] <= 26]
assert [q['no'] for q in first_cards] == [n for n in range(1, 27) if str(n) not in d['numbered_holds']]
assert sha(canon(first_cards)) == d['batch_questions_sha256'] == '95e76467e4543b8de278376f06199bad102ea01d64224b12ed6565ed6e793ca8'
assert [row['printed_question'] for row in d['published']] == [q['no'] for q in first_cards]
for q, row in zip(first_cards, d['published']):
    n = q['no']
    expected = 549 if n <= 4 else 550 if n <= 12 else 551 if n <= 20 else 552
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == expected and q['sourcePages'] == row['pdf_pages'] == [expected]
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in d['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-549-564/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
image = R / 'source-pdfs/dr-ali-review/volume-1-review-565-570/pdf-page-0570.jpg'
if image.exists():
    assert sha(image.read_bytes()) == d['printed_key_render_sha256']
assert len(first_cards) == 22
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Chemical Coordination and Integration'] == 238
print('PASS Volume 1 Chemical Coordination Q1–Q26: 22 scored, 4 holds; continuing ledger Q27–Q61 checked')

second = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q27-61.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert second[field] == d[field]
assert second['status'] == d['status'] and second['source_question_span'] == [27, 61]
assert second['source_pdf_pages'] == [553, 554, 555]
assert second['source_page_render_sha256'] == {
    '553': 'dda3118525ddeaf4088170deb1bfefc80ed051ef0bb97dbf5de4b8dc56da3115',
    '554': 'af37e470c31e3cab7eedfc1b86c605e9037e95e08a6b88a6e7a54f421fcab71e',
    '555': 'ceb63d2f3844593b0420f8f5f7703c9e2a3e3f8cba588096e0061d2821bd7a0d'}
second_letters = 'cbdcaddacbdbbabcbcdaccbcbbaabacabab'
assert len(second_letters) == 35
second_keys = dict(zip(range(27, 62), second_letters))
assert second['verified_printed_keys'] == {str(n): second_keys[n] for n in range(27, 62)}
assert set(second['numbered_holds']) == {'37', '46', '59'}
assert sha(canon(second['numbered_holds'])) == '9240816695331d02138beb1af620ed1cd663267711542a8733d0c5d6c67db45d'
assert second['figures'] == {}
assert all(h['printed_key'] == second_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {553, 554, 555}
           for n, h in second['numbered_holds'].items())
second_cards = [q for q in bank['questions'] if 27 <= q['no'] <= 61]
assert [q['no'] for q in second_cards] == [n for n in range(27, 62) if str(n) not in second['numbered_holds']]
assert sha(canon(second_cards)) == second['batch_questions_sha256'] == 'ad2d0580e48a6bd353ac681bdf3f0f3d96b99f036f288236ebfbef8dd6902279'
assert [row['printed_question'] for row in second['published']] == [q['no'] for q in second_cards]
for q, row in zip(second_cards, second['published']):
    n = q['no']
    pg = 553 if n <= 36 else 554 if n <= 46 else 555
    pages = [553, 554] if n == 36 else [pg]
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(second_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in second['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-549-564/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(first_cards) + len(second_cards) == 54
assert sorted([q['no'] for q in first_cards + second_cards] + list(map(int, d['numbered_holds'])) + list(map(int, second['numbered_holds']))) == list(range(1, 62))
print('PASS Volume 1 Chemical Coordination Q1–Q61: 54 scored, 7 holds; Q62–Q202 unreviewed')

third = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q62-93.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert third[field] == d[field]
assert third['status'] == d['status'] and third['source_question_span'] == [62, 93]
assert third['source_pdf_pages'] == [556, 557, 558]
assert third['source_page_render_sha256'] == {
    '556': 'e754c662f87460a5a438e04c8af796e4af0cded94445d86771567ee5418ad316',
    '557': 'c5c1889439a8df27855207d3596d1afa431882c51f19cee4279e30580a074ae5',
    '558': '144549ac3e1faaf7e0939e283f96a1e52dee860161728facc05923791b793c92'}
third_letters = 'cbddacddcabcbdabccdacdcbdbbccdbb'
assert len(third_letters) == 32
third_keys = dict(zip(range(62, 94), third_letters))
assert third['verified_printed_keys'] == {str(n): third_keys[n] for n in range(62, 94)}
assert set(third['numbered_holds']) == {'65', '69', '80', '83', '87', '91'}
assert sha(canon(third['numbered_holds'])) == '0e9e05d0d284f20ce8acf5f133fcbca197f1dff13e84b1f2711c15295590da40'
assert third['figures'] == {}
assert all(h['printed_key'] == third_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {556, 557, 558}
           for n, h in third['numbered_holds'].items())
third_cards = [q for q in bank['questions'] if 62 <= q['no'] <= 93]
assert [q['no'] for q in third_cards] == [n for n in range(62, 94) if str(n) not in third['numbered_holds']]
assert sha(canon(third_cards)) == third['batch_questions_sha256'] == 'b0bf0c31390a2f647648f0959caec05feabeaeb9fa22207ae655519dbde1a6e1'
assert [row['printed_question'] for row in third['published']] == [q['no'] for q in third_cards]
for q, row in zip(third_cards, third['published']):
    n = q['no']
    pg = 556 if n <= 70 else 557 if n <= 83 else 558
    pages = [557, 558] if n == 83 else [pg]
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(third_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in third['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-549-564/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(bank['questions']) == 80
assert sorted([q['no'] for q in bank['questions']] + list(map(int, d['numbered_holds'])) + list(map(int, second['numbered_holds'])) + list(map(int, third['numbered_holds']))) == list(range(1, 94))
print('PASS Volume 1 Chemical Coordination Q1–Q93: 80 scored, 13 holds; Q94–Q202 unreviewed')
