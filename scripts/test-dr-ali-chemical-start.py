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
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 22 · source-reviewed Q1–Q202; 27 holds excluded'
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
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Chemical Coordination and Integration'] == 1283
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
assert len(first_cards) + len(second_cards) + len(third_cards) == 80
assert sorted([q['no'] for q in first_cards + second_cards + third_cards] + list(map(int, d['numbered_holds'])) + list(map(int, second['numbered_holds'])) + list(map(int, third['numbered_holds']))) == list(range(1, 94))
print('PASS Volume 1 Chemical Coordination Q1–Q93: 80 scored, 13 holds; Q94–Q202 unreviewed')

fourth = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q94-113.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert fourth[field] == d[field]
assert fourth['status'] == d['status'] and fourth['source_question_span'] == [94, 113]
assert fourth['source_pdf_pages'] == [558, 559, 560, 561]
assert fourth['source_page_render_sha256'] == {
    '558': '144549ac3e1faaf7e0939e283f96a1e52dee860161728facc05923791b793c92',
    '559': '0e3b8db0f784bd29ceb4e7d403b8e4b73e0ac2109d1b7dde9bb887c63181a344',
    '560': '52e5d3785c0ab530437001e70775c8d548d72de462c9480784d646858da41ce6',
    '561': '874ca96ebeba02d9a8cb2c8545d1edb68e00504ebf69da1e20253775176e7846'}
fourth_letters = 'dccdbddcdbababddcabd'
assert len(fourth_letters) == 20
fourth_keys = dict(zip(range(94, 114), fourth_letters))
assert fourth['verified_printed_keys'] == {str(n): fourth_keys[n] for n in range(94, 114)}
assert set(fourth['numbered_holds']) == {'105', '107'}
assert sha(canon(fourth['numbered_holds'])) == '396794637c5224e2ec115eee911c5106f9344e1518c3c1300c153119a7d66b20'
assert fourth['figures'] == {}
assert all(h['printed_key'] == fourth_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {558, 559, 560, 561}
           for n, h in fourth['numbered_holds'].items())
fourth_cards = [q for q in bank['questions'] if 94 <= q['no'] <= 113]
assert [q['no'] for q in fourth_cards] == [n for n in range(94, 114) if str(n) not in fourth['numbered_holds']]
assert sha(canon(fourth_cards)) == fourth['batch_questions_sha256'] == '797871579f02b3ab1d3e269a24d0a3a42c8b559456b43b7093d1cedfa394233d'
assert [row['printed_question'] for row in fourth['published']] == [q['no'] for q in fourth_cards]
for q, row in zip(fourth_cards, fourth['published']):
    n = q['no']
    pg = 558 if n == 94 else 559 if n <= 104 else 560 if n <= 107 else 561
    pages = [558, 559] if n == 94 else [pg]
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(fourth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in fourth['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-549-564/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(first_cards) + len(second_cards) + len(third_cards) + len(fourth_cards) == 98
assert sorted([q['no'] for q in first_cards + second_cards + third_cards + fourth_cards] + list(map(int, d['numbered_holds'])) + list(map(int, second['numbered_holds'])) + list(map(int, third['numbered_holds'])) + list(map(int, fourth['numbered_holds']))) == list(range(1, 114))
print('PASS Volume 1 Chemical Coordination Q1–Q113: 98 scored, 15 holds; Q114–Q202 unreviewed')

fifth = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q114-146.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert fifth[field] == d[field]
assert fifth['status'] == d['status'] and fifth['source_question_span'] == [114, 146]
assert fifth['source_pdf_pages'] == [561, 562, 563, 564]
assert fifth['source_page_render_sha256'] == {
    '561': '874ca96ebeba02d9a8cb2c8545d1edb68e00504ebf69da1e20253775176e7846',
    '562': 'ac06290c0c9105996a63464c6b7177778046ae3f9ad69d91933faedcbf17f4f9',
    '563': 'e9b16fc1c3a96805f6c7e8bbc04397281cbf5146d541c0663030ff40a8cc9653',
    '564': 'f2417e55649e10359c3a87b711ee0834d6d38f4e7dcdd0fc8e83e6677f3242cc'}
fifth_letters = 'bcbacbdbcadcddadadddabacaaaddcdbb'
assert len(fifth_letters) == 33
fifth_keys = dict(zip(range(114, 147), fifth_letters))
assert fifth['verified_printed_keys'] == {str(n): fifth_keys[n] for n in range(114, 147)}
assert set(fifth['numbered_holds']) == {'139'}
assert sha(canon(fifth['numbered_holds'])) == 'ea687ae818c781fb6b4f3dbbb04e32e914a4c0e22af078b944b56f01ff4614e5'
assert fifth['numbered_holds']['139']['reason'].find('excess') >= 0
assert fifth['figures'] == {}
fifth_cards = [q for q in bank['questions'] if 114 <= q['no'] <= 146]
assert [q['no'] for q in fifth_cards] == [n for n in range(114, 147) if str(n) not in fifth['numbered_holds']]
assert sha(canon(fifth_cards)) == fifth['batch_questions_sha256'] == '8afb0f942a2cdab333e2912ebe6ddf21dce8dfed69c099b32271b3b08fdd2bb4'
assert [row['printed_question'] for row in fifth['published']] == [q['no'] for q in fifth_cards]
for q, row in zip(fifth_cards, fifth['published']):
    n = q['no']
    pg = 561 if n == 114 else 562 if n <= 133 else 563 if n <= 139 else 564
    pages = [561, 562] if n == 114 else [562, 563] if n == 133 else [pg]
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(fifth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in fifth['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-549-564/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(first_cards) + len(second_cards) + len(third_cards) + len(fourth_cards) + len(fifth_cards) == 130
assert sorted([q['no'] for q in first_cards + second_cards + third_cards + fourth_cards + fifth_cards] + list(map(int, d['numbered_holds'])) + list(map(int, second['numbered_holds'])) + list(map(int, third['numbered_holds'])) + list(map(int, fourth['numbered_holds'])) + list(map(int, fifth['numbered_holds']))) == list(range(1, 147))
print('PASS Volume 1 Chemical Coordination Q1–Q146: 130 scored, 16 holds; Q147–Q202 unreviewed')

sixth = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q147-188.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert sixth[field] == d[field]
assert sixth['status'] == d['status'] and sixth['source_question_span'] == [147, 188]
assert sixth['source_pdf_pages'] == [564, 565, 566, 567]
assert sixth['source_page_render_sha256'] == {
    '564': 'f2417e55649e10359c3a87b711ee0834d6d38f4e7dcdd0fc8e83e6677f3242cc',
    '565': '60bfb26b7a051c55998b7310fb7bbf77786744ff662ec226cb6191236a198dc5',
    '566': '4bed452e6a5e39142981e065c8673cd069ac8886c402b3d2b409defb2bb577f9',
    '567': '450d12630e662ae893a0d6de23d5f547c18a197297e9aaa5d9cc17e5d87b52f9'}
sixth_letters = 'dcddbcbcbdcdcdadcaddcacddddabdcddbbbabaada'
assert len(sixth_letters) == 42
sixth_keys = dict(zip(range(147, 189), sixth_letters))
assert sixth['verified_printed_keys'] == {str(n): sixth_keys[n] for n in range(147, 189)}
assert set(sixth['numbered_holds']) == {'147', '148', '149', '159', '170', '172'}
assert sha(canon(sixth['numbered_holds'])) == 'd03400b57f86090075de0d1977f95bf9aa199a3a80c19f81b2e106771e706857'
assert sixth['figures'] == {}
sixth_cards = [q for q in bank['questions'] if 147 <= q['no'] <= 188]
assert [q['no'] for q in sixth_cards] == [n for n in range(147, 189) if str(n) not in sixth['numbered_holds']]
assert sha(canon(sixth_cards)) == sixth['batch_questions_sha256'] == '994ba3ab0690f356f411f39e7761cde0f5cc03a40ce2fc27ab7f49af1e2f25ae'
assert [row['printed_question'] for row in sixth['published']] == [q['no'] for q in sixth_cards]
for q, row in zip(sixth_cards, sixth['published']):
    n = q['no']
    pg = 565 if n <= 158 else 566 if n <= 172 else 567
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(sixth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == [pg]
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in sixth['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-{549 if int(pg) <= 564 else 565}-{564 if int(pg) <= 564 else 570}/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(first_cards) + len(second_cards) + len(third_cards) + len(fourth_cards) + len(fifth_cards) + len(sixth_cards) == 166
assert sorted([q['no'] for q in first_cards + second_cards + third_cards + fourth_cards + fifth_cards + sixth_cards] + [int(n) for batch in (d, second, third, fourth, fifth, sixth) for n in batch['numbered_holds']]) == list(range(1, 189))
print('PASS Volume 1 Chemical Coordination Q1–Q188: 166 scored, 22 holds; Q189–Q202 unreviewed')

last = json.loads((R / 'review-data/biology-chemical-dr-ali-v1-q189-202.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert last[field] == d[field]
assert last['status'] == 'COMPLETE CHAPTER-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert last['source_question_span'] == [189, 202] and last['source_pdf_pages'] == [568, 569]
assert last['source_page_render_sha256'] == {
    '568': 'd5039227df1570f5d267ae4eac585bd9b6aef255c2cff0d115750b669790b4fb',
    '569': 'b4813749190a6e0b9a76f496db6fa8ec78402eece685cd25a0d1f4f922d71323'}
last_letters = 'adcabdaabccdcc'
assert len(last_letters) == 14
last_keys = dict(zip(range(189, 203), last_letters))
assert last['verified_printed_keys'] == {str(n): last_keys[n] for n in range(189, 203)}
assert set(last['numbered_holds']) == {'189', '190', '196', '197', '202'}
assert sha(canon(last['numbered_holds'])) == 'a65304676c52c48c86921d69f839c3803ad799b61ed24814d562ab7f5b7d7eea'
assert last['figures'] == {}
last_cards = [q for q in bank['questions'] if 189 <= q['no'] <= 202]
assert [q['no'] for q in last_cards] == [n for n in range(189, 203) if str(n) not in last['numbered_holds']]
assert sha(canon(last_cards)) == last['batch_questions_sha256'] == 'a2c1a19434b74ba32092fc7887742a2cb2b43504214612bb2ade6add3ef8bdaf'
assert [row['printed_question'] for row in last['published']] == [q['no'] for q in last_cards]
for q, row in zip(last_cards, last['published']):
    n = q['no']
    pg = 568 if n <= 200 else 569
    assert q['id'] == q['qKey'] == row['id'] == f'chemical-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(last_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == pg and q['sourcePages'] == row['pdf_pages'] == [pg]
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in last['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-565-570/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(bank['questions']) == 175
all_holds = [int(n) for batch in (d, second, third, fourth, fifth, sixth, last) for n in batch['numbered_holds']]
assert len(all_holds) == 27 and sorted([q['no'] for q in bank['questions']] + all_holds) == list(range(1, 203))
print('PASS Volume 1 Chemical Coordination Q1–Q202: 175 scored, 27 holds; production unverified')
