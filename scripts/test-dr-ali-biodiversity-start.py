#!/usr/bin/env python3
"""Pin the first 25 reviewed Chapter 15 source cells against bank and ledger."""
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
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 15 · source-reviewed (Q1–Q40; 15 holds excluded)'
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
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Biodiversity and Conservation'] == 114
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
assert len(bank['questions']) == 25 and [q['no'] for q in bank['questions']] == [q['no'] for q in qs + qs2]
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
print('PASS Dr. Ali Biodiversity Q1–Q40: 25 source/key-reviewed cards, 15 numbered holds, two pinned figures, p.331 key')
