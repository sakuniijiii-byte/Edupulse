#!/usr/bin/env python3
"""Pin the reviewed Ecosystem source/key, published cards and numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-ecosystem-dr-ali-ex1.json'
bank = json.loads((R / 'data' / name).read_text())
a = json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q1-36.json').read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
assert bank['subject'] == 'Biology' and bank['chapter'] == a['chapter'] == 'Ecosystem'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == a['source_pdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 14 · source-reviewed (Q1–Q83; 19 holds excluded)'
assert a['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_sha256'] == '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert a['source_render_manifest_git_blob_shas'] == {'289-304': 'bed28625b88a77f902e3acee793cce48096ea474', '305-315': '0ce9de1fd435a5e84ffb68ecadba23e2428a78a0'}
assert a['source_question_span'] == [1, 36] and a['source_pdf_pages'] == [292, 293, 294]
assert a['source_page_render_sha256'] == {
    '292': '175dae92cf62c5af99b838bb3497037a001e8077f5ebcb8072663cc62f17b047',
    '293': 'eccf39a1b4d0f3a15294b44f23de4fdb7406adbccefa250b4aecc7b062de477e',
    '294': 'e91388016dafd76773d9e65bbdc1e8bc1c79608fddfe7fca272f842233ca75e8',
}
assert a['printed_key_pdf_page'] == 315 and a['printed_key_render_sha256'] == 'e87f9f0d1ad2465c31a0017143a49333d573612d19fef1fa0bbe56d12f534fcc'
keys = 'cdcadddbdcccaabcdcabaccbcbadcddcbada'
assert len(keys) == 36 and a['verified_printed_keys'] == dict(zip(map(str, range(1, 37)), keys))
assert list(a['numbered_holds']) == ['8', '9', '13', '22', '28', '31']
assert all(a['numbered_holds'].values())
assert a['bank_file'] == name and a['figures'] == {}
qs = [q for q in bank['questions'] if q['no'] <= 36]
assert len(qs) == 30 and [q['no'] for q in qs] == [n for n in range(1, 37) if str(n) not in a['numbered_holds']]
assert a['batch_questions_sha256'] == '3757cf41fb68579b32cdacbed365759bae88748bf4c9deff842e6bcef3a5397c' == sha(canon(qs))
assert [row['printed_question'] for row in a['published']] == [q['no'] for q in qs]
for q, row in zip(qs, a['published']):
    n = q['no']; page = 292 if n <= 10 else 293 if n <= 22 else 294
    assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
assert 'second Q8' in a['numbered_holds']['9'] and 'p.292' in a['numbered_holds']['8']
for page, digest in a['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-289-304/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
keyrender = R / 'source-pdfs/dr-ali-review/volume-2-review-305-315/pdf-page-0315.jpg'
if keyrender.exists(): assert sha(keyrender.read_bytes()) == a['printed_key_render_sha256']
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Ecosystem'] == 187
b = json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q37-63.json').read_text())
assert b['status'] == a['status'] and b['source_pdf'] == source and b['source_sha256'] == a['source_sha256']
assert b['chapter'] == a['chapter'] and b['bank_file'] == name
assert b['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert b['source_question_span'] == [37, 63] and b['source_pdf_pages'] == [295, 296, 297]
assert b['source_page_render_sha256'] == {
    '295': '1988aedf9533cd7a4ceb49e7fabd6c8de412aa8c7ef0a4c2ad4316186c4c9ef5',
    '296': 'b68972c291cf9bf784ce2e4a7ac4e28340d0f556ee15e4a1164413f412f4d4e9',
    '297': '6ffc5f216101265f5019d7173888db420dc2b1ee4c2d74dee3a3f7941646ed4e',
}
assert b['printed_key_pdf_page'] == 315 and b['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys2 = 'ccbbaddcbbcbcacaabbdcddaaba'
assert len(keys2) == 27 and b['verified_printed_keys'] == dict(zip(map(str, range(37, 64)), keys2))
assert list(b['numbered_holds']) == list(map(str, [37, 43, 52, 53, 56, 58, 59, 60]))
assert all(b['numbered_holds'].values()) and b['figures'] == {}
qs2 = [q for q in bank['questions'] if 37 <= q['no'] <= 63]
assert len(qs2) == 19
assert [q['no'] for q in qs2] == [n for n in range(37, 64) if str(n) not in b['numbered_holds']]
assert b['batch_questions_sha256'] == '387561f70571b9ba3c79597a79a6731b2297c36cd73a0459e453fac3cef67482' == sha(canon(qs2))
assert [row['printed_question'] for row in b['published']] == [q['no'] for q in qs2]
for q, row in zip(qs2, b['published']):
    n = q['no']; page = 295 if n <= 48 else 296 if n <= 59 else 297
    assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys2[n-37])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in b['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-289-304/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
c = json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q64-83.json').read_text())
assert c['status'] == a['status'] and c['source_pdf'] == source and c['source_sha256'] == a['source_sha256']
assert c['chapter'] == a['chapter'] and c['bank_file'] == name
assert c['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert c['source_question_span'] == [64, 83] and c['source_pdf_pages'] == [297, 298]
assert c['source_page_render_sha256'] == {
    '297': '6ffc5f216101265f5019d7173888db420dc2b1ee4c2d74dee3a3f7941646ed4e',
    '298': 'a8e432e9a8640d7c024a8db07339230f85b9817218571fbb7d3f5c03be633482',
}
assert c['printed_key_pdf_page'] == 315 and c['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys3 = 'dbadaabbbaacbaabacdd'
assert len(keys3) == 20 and c['verified_printed_keys'] == dict(zip(map(str, range(64, 84)), keys3))
assert list(c['numbered_holds']) == list(map(str, [69, 71, 77, 80, 81])) and all(c['numbered_holds'].values())
qs3 = [q for q in bank['questions'] if 64 <= q['no'] <= 83]
assert len(bank['questions']) == 64 and len(qs3) == 15
assert [q['no'] for q in qs3] == [n for n in range(64, 84) if str(n) not in c['numbered_holds']]
assert c['batch_questions_sha256'] == '95c3088215aa723e25a3c7a3310696728e41c7841dcc701856fd164861e49465' == sha(canon(qs3))
assert [row['printed_question'] for row in c['published']] == [q['no'] for q in qs3]
figures = {
    'pdf-figures/biology-ecosystem-dr-ali-v2-q064-forest-number-pyramid.png': ('3e80b83490e000b817078676ffd9e4e099c045ec1e9d17e9de3e3cb8e7fb92bc', [1540, 1225, 2330, 1880]),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q068-nutrient-cycle.png': ('e67c306af4661a6dd73a00030c71090273bc6daeabf3a91fd1e99376bea6909f', [895, 2430, 2070, 2905]),
}
assert c['figures'] == {f: {'sha256': digest, 'source_pdf_page': 297, 'crop_box_144dpi': box} for f, (digest, box) in figures.items()}
for ref, (digest, _) in figures.items(): assert sha((R / 'images' / ref).read_bytes()) == digest
for q, row in zip(qs3, c['published']):
    n = q['no']; page = 297 if n <= 68 else 298
    assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys3[n-64])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [f for f in figures if f'q{n:03}' in f] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in c['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-289-304/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
print('PASS Dr. Ali Ecosystem Q1–Q83: 64 source/key-checked cards; 19 individually numbered, unscored holds')
