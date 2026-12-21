#!/usr/bin/env python3
"""Pin reviewed Chapter 15 source cells against bank, figures and numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-biodiversity-and-conservation-dr-ali-ex1.json'
ledger_name = 'biology-biodiversity-dr-ali-v2-q1-25.json'
bank = json.loads((R / 'data' / name).read_text())
a = json.loads((R / 'review-data' / ledger_name).read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
assert bank['subject'] == 'Biology' and bank['chapter'] == a['chapter'] == 'Biodiversity and Conservation'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == a['source_pdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 15 · source-reviewed (Q1–Q131; 60 holds excluded)'
assert a['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_sha256'] == '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert a['source_render_manifest_git_blob_shas'] == {'316-330': 'f098f27a8604fa2229c019e7480e973eca985225', '331-345': '7aea6b80e09ff6397110d9b54878bdf71a3781a3'}
assert a['source_question_span'] == [1, 25] and a['source_pdf_pages'] == [316, 317, 318]
assert a['source_page_render_sha256'] == {
    '316': 'c1732961fc46f170867510c91da33dd0b2549a1bd8956c9614282426ad27f0cf',
    '317': '2207a56ed38edda0f608e45a6a9d1be575a7f2e4d7378c83a0314e533f9b3abf',
    '318': '9b48c4b978dd23f0b3f539d0eb223b5e3f05ef385c4c44a19412bdf6d452167d',
}
assert a['printed_key_pdf_page'] == 331
assert a['printed_key_render_sha256'] == 'ce9e0c3a180557a3ff5fbd7eefefc52a574cecd544c839af9d11d0d915e209b1'
keys = 'aadaaadbadcbabacdaabcbcda'
assert len(keys) == 25 and a['verified_printed_keys'] == dict(zip(map(str, range(1, 26)), keys))
assert list(a['numbered_holds']) == list(map(str, [2, 4, 5, 7, 12, 13, 14, 18, 19, 20, 22]))
assert all(a['numbered_holds'].values()) and a['figures'] == {}
qs = [q for q in bank['questions'] if q['no'] <= 25]
assert len(qs) == 14 and [q['no'] for q in qs] == [n for n in range(1, 26) if str(n) not in a['numbered_holds']]
assert a['batch_questions_sha256'] == '28010a1fc416d4f80bfa15189b2ae7d406465952b8147a4bff0d5362595d2a05' == sha(canon(qs))
assert [row['printed_question'] for row in a['published']] == [q['no'] for q in qs]
for q, row in zip(qs, a['published']):
    n = q['no']; page = 316 if n <= 13 else 317
    pages = [317, 318] if n == 25 else [page]
    assert q['id'] == q['qKey'] == row['id'] == f'biodiversity-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in a['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-316-330/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
keyrender = R / 'source-pdfs/dr-ali-review/volume-2-review-331-345/pdf-page-0331.jpg'
if keyrender.exists(): assert sha(keyrender.read_bytes()) == a['printed_key_render_sha256']
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Biodiversity and Conservation'] == 160
b = json.loads((R / 'review-data/biology-biodiversity-dr-ali-v2-q26-40.json').read_text())
assert b['status'] == a['status'] and b['chapter'] == a['chapter'] and b['bank_file'] == name
assert b['source_pdf'] == source and b['source_sha256'] == a['source_sha256']
assert b['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert b['source_question_span'] == [26, 40] and b['source_pdf_pages'] == [318, 319, 320]
assert b['source_page_render_sha256'] == {
    '318': '9b48c4b978dd23f0b3f539d0eb223b5e3f05ef385c4c44a19412bdf6d452167d',
    '319': '337e2dad12c718f4e1313ef50e98805846ea2862385d09892f651876af5e15a3',
    '320': '35c514f99e9b4334c943b12831ccb1497a578ef5185b50289bf1ebf3b2a9b85a',
}
assert b['printed_key_pdf_page'] == 331 and b['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys2 = 'cbdccbaaadacddd'
assert len(keys2) == 15 and b['verified_printed_keys'] == dict(zip(map(str, range(26, 41)), keys2))
assert list(b['numbered_holds']) == list(map(str, [26, 32, 33, 39]))
assert all(b['numbered_holds'].values())
assert b['figures'] == {
    'pdf-figures/biology-biodiversity-dr-ali-v2-q035-species-area-graph.png': '3b564e5f14bdb5f6aef755fcc215453bbcd4f1cff110e760e7cc0365363c2dce',
    'pdf-figures/biology-biodiversity-dr-ali-v2-q037-gradient-arrows.png': '36bc2b732d2feca9d36a02de36226a79388ed7c7677479e614b4278de2601553',
}
qs2 = [q for q in bank['questions'] if 26 <= q['no'] <= 40]
assert len(qs2) == 11 and [q['no'] for q in qs2] == [n for n in range(26, 41) if str(n) not in b['numbered_holds']]
assert [q['no'] for q in bank['questions'] if q['no'] <= 40] == [q['no'] for q in qs + qs2]
assert b['batch_questions_sha256'] == '1635f1387971698ac51cbeff50c9710cce5d2ad215570cdb21e7965334a00016' == sha(canon(qs2))
assert [row['printed_question'] for row in b['published']] == [q['no'] for q in qs2]
for q, row in zip(qs2, b['published']):
    n = q['no']; page = 318 if n <= 33 else 319 if n <= 39 else 320
    assert q['id'] == q['qKey'] == row['id'] == f'biodiversity-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys2[n-26])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in b['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-316-330/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
for ref, digest in b['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
c = json.loads((R / 'review-data/biology-biodiversity-dr-ali-v2-q41-63.json').read_text())
assert c['status'] == a['status'] and c['chapter'] == a['chapter'] and c['bank_file'] == name
assert c['source_pdf'] == source and c['source_sha256'] == a['source_sha256']
assert c['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert c['source_question_span'] == [41, 63] and c['source_pdf_pages'] == [320, 321, 322, 323]
assert c['source_page_render_sha256'] == {
    '320': '35c514f99e9b4334c943b12831ccb1497a578ef5185b50289bf1ebf3b2a9b85a',
    '321': '4da7f2537546d18c0789cd6a6be15ecd947ac56ff70814e46c24b8a017212645',
    '322': '9e3d3f6263cca5e2298e4d09a5af78299d99d0a87b1c356dfa7b8d728a141d12',
    '323': '5e987f86e20db7170ed4af4ad7772c6ecf8856318d1a42ea53bf4a8628b73eb2',
}
assert c['printed_key_pdf_page'] == 331 and c['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys3 = 'dabaadaabdabcddbcbacddb'
assert len(keys3) == 23 and c['verified_printed_keys'] == dict(zip(map(str, range(41, 64)), keys3))
assert list(c['numbered_holds']) == list(map(str, [46, 48, 50, 51, 55, 57, 60, 61, 63]))
assert all(c['numbered_holds'].values())
assert c['figures'] == {'pdf-figures/biology-biodiversity-dr-ali-v2-q041-diversity-types.png': 'ba5dccd0b437b96ff1889b1312eb7f2aa785783f4700b32d88da73566147a3cb'}
qs3 = [q for q in bank['questions'] if 41 <= q['no'] <= 63]
assert len(qs3) == 14 and [q['no'] for q in qs3] == [n for n in range(41, 64) if str(n) not in c['numbered_holds']]
assert [q['no'] for q in bank['questions'] if q['no'] <= 63] == [q['no'] for q in qs + qs2 + qs3]
assert c['batch_questions_sha256'] == '997df06a76b69d4ad510ebb8d10cec64989147af589d6c4e353dde259fdd4b8d' == sha(canon(qs3))
assert [row['printed_question'] for row in c['published']] == [q['no'] for q in qs3]
for q, row in zip(qs3, c['published']):
    n = q['no']; page = 320 if n <= 45 else 321 if n <= 54 else 322
    pages = [321, 322] if n == 54 else [page]
    assert q['id'] == q['qKey'] == row['id'] == f'biodiversity-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys3[n-41])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in c['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-316-330/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
for ref, digest in c['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
d = json.loads((R / 'review-data/biology-biodiversity-dr-ali-v2-q64-80.json').read_text())
assert d['status'] == a['status'] and d['chapter'] == a['chapter'] and d['bank_file'] == name
assert d['source_pdf'] == source and d['source_sha256'] == a['source_sha256']
assert d['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert d['source_question_span'] == [64, 80] and d['source_pdf_pages'] == [323, 324, 325]
assert d['source_page_render_sha256'] == {
    '323': '5e987f86e20db7170ed4af4ad7772c6ecf8856318d1a42ea53bf4a8628b73eb2',
    '324': '7746934a469edfb6255a8cb744d77f57500fd3efcb509801d15e16c2392c475d',
    '325': 'd92390c45a8f6fd1faed0b8417267f28ce85d2505f83fdc69d0cbca870580326',
}
assert d['printed_key_pdf_page'] == 331 and d['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys4 = 'ddcbdbcdbabcbccdc'
assert len(keys4) == 17 and d['verified_printed_keys'] == dict(zip(map(str, range(64, 81)), keys4))
assert list(d['numbered_holds']) == list(map(str, [64, 67, 68, 69, 70, 71, 72, 75, 77]))
assert all(d['numbered_holds'].values())
assert d['figures'] == {'pdf-figures/biology-biodiversity-dr-ali-v2-q073-conservation-flowchart.png': 'eb4aab26934ea833c5f116d4c42bb9a0a3ff74f49a44357bd8b936f01c41c50c'}
qs4 = [q for q in bank['questions'] if 64 <= q['no'] <= 80]
assert len(qs4) == 8 and [q['no'] for q in qs4] == [n for n in range(64, 81) if str(n) not in d['numbered_holds']]
assert [q['no'] for q in bank['questions'] if q['no'] <= 80] == [q['no'] for q in qs + qs2 + qs3 + qs4]
assert d['batch_questions_sha256'] == '3ef97e1c2fec58f9c97648337e31b45d3c54487d3b0831556512895f9deda064' == sha(canon(qs4))
assert [row['printed_question'] for row in d['published']] == [q['no'] for q in qs4]
for q, row in zip(qs4, d['published']):
    n = q['no']; page = 323 if n <= 72 else 324 if n <= 77 else 325
    assert q['id'] == q['qKey'] == row['id'] == f'biodiversity-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys4[n-64])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in d['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-316-330/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
for ref, digest in d['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
e = json.loads((R / 'review-data/biology-biodiversity-dr-ali-v2-q81-100.json').read_text())
assert e['status'] == a['status'] and e['chapter'] == a['chapter'] and e['bank_file'] == name
assert e['source_pdf'] == source and e['source_sha256'] == a['source_sha256']
assert e['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert e['source_question_span'] == [81, 100] and e['source_pdf_pages'] == [325, 326, 327]
assert e['source_page_render_sha256'] == {
    '325': 'd92390c45a8f6fd1faed0b8417267f28ce85d2505f83fdc69d0cbca870580326',
    '326': '9e52ae8385d7b7edaa769d4414bbacd93a5b9494fb97c0436632bcacd3e930db',
    '327': '5189139aced32fa90009e20a957a04953bca076b8691e342fd3241a545530a23',
}
assert e['printed_key_pdf_page'] == 331 and e['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys5 = 'ddcabbdddaddabddbbbc'
assert len(keys5) == 20 and e['verified_printed_keys'] == dict(zip(map(str, range(81, 101)), keys5))
assert list(e['numbered_holds']) == list(map(str, [81, 82, 86, 88, 93, 96, 97, 98, 99]))
assert all(e['numbered_holds'].values()) and e['figures'] == {}
qs5 = [q for q in bank['questions'] if 81 <= q['no'] <= 100]
assert len(qs5) == 11 and [q['no'] for q in qs5] == [n for n in range(81, 101) if str(n) not in e['numbered_holds']]
assert e['batch_questions_sha256'] == 'c010ae2e20ce043cfba4ece84a0d9af9197a2735f7cbcbd33a80a40289f9fd5f' == sha(canon(qs5))
assert [row['printed_question'] for row in e['published']] == [q['no'] for q in qs5]
for q, row in zip(qs5, e['published']):
    n = q['no']; page = 325 if n <= 87 else 326 if n <= 94 else 327
    pages = [325, 326] if n == 87 else [page]
    assert q['id'] == q['qKey'] == row['id'] == f'biodiversity-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys5[n-81])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in e['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-316-330/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
f = json.loads((R / 'review-data/biology-biodiversity-dr-ali-v2-q101-131.json').read_text())
assert f['status'] == a['status'] and f['chapter'] == a['chapter'] and f['bank_file'] == name
assert f['source_pdf'] == source and f['source_sha256'] == a['source_sha256']
assert f['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert f['source_question_span'] == [101, 131] and f['source_pdf_pages'] == [327, 328, 329, 330]
assert f['source_page_render_sha256'] == {
    '327': '5189139aced32fa90009e20a957a04953bca076b8691e342fd3241a545530a23',
    '328': 'caa24de530e961adb47f90149ee1d541dec0ec80309789af5de0378864eab20c',
    '329': '6c65a27a5055888273194561a2c1a25aba4e0aba55a9c619516ceefd4c05d124',
    '330': '4b72761fd1ce392ed6090416820f9f707176b6c9776354158a7c93366104ee03',
}
assert f['printed_key_pdf_page'] == 331 and f['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys6 = 'ccbabacaccccbddbdddacdbbcccdcdc'
assert len(keys6) == 31 and f['verified_printed_keys'] == dict(zip(map(str, range(101, 132)), keys6))
assert list(f['numbered_holds']) == list(map(str, [101, 102, 103, 104, 105, 106, 107, 108, 110, 112, 113, 114, 115, 117, 119, 125, 128, 131]))
assert all(f['numbered_holds'].values()) and f['figures'] == {}
qs6 = [q for q in bank['questions'] if 101 <= q['no'] <= 131]
assert len(qs6) == 13 and [q['no'] for q in qs6] == [n for n in range(101, 132) if str(n) not in f['numbered_holds']]
assert len(bank['questions']) == 71 and [q['no'] for q in bank['questions']] == [q['no'] for q in qs + qs2 + qs3 + qs4 + qs5 + qs6]
assert f['batch_questions_sha256'] == '50e9c6c61d8a335dfdcfb7ecd590f8ee26fc648c8e118c04499c8e363665917a' == sha(canon(qs6))
assert [row['printed_question'] for row in f['published']] == [q['no'] for q in qs6]
for q, row in zip(qs6, f['published']):
    n = q['no']; page = 327 if n <= 104 else 328 if n <= 112 else 329 if n <= 123 else 330
    pages = [329, 330] if n == 123 else [page]
    assert q['id'] == q['qKey'] == row['id'] == f'biodiversity-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys6[n-101])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in f['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-316-330/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
print('PASS Dr. Ali Biodiversity Q1–Q131: 71 source/key-reviewed cards, 60 numbered holds, four pinned figures, p.331 key')
