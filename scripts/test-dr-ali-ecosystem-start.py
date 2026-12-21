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
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 14 · source-reviewed (Q1–Q236; 70 holds excluded)'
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
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Ecosystem'] == 289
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
assert len(qs3) == 15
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
# Keep each page batch immutable; only the whole-bank label and catalog grow.
for filename, start, end, pages, digests, keys, holds, batch_digest in [
    ('q84-109', 84, 109, [299, 300],
     ['33ea28346f13fa0b52fccff32bc0e84c063f936df53434c3e532b93d1c531cb7',
      '272d06c598e20c60b7b5d6c6ce3ba64d1e09b02d5e0b6ac58c016df7b150e7cc'],
     list('bcddbdbabccabbdbc') + ['', 'd', 'a', 'c', 'd', 'b', 'c', 'b', 'a'],
     [89, 92, 94, 96, 98, 101, 103, 104, 105, 107],
     '2b119619a2f7bbf753ae8065385c2d1a8ffb4b85a95ef17d609694d37bc1f321'),
    ('q110-127', 110, 127, [301, 302],
     ['795efe509756874b34625a5506f3cc483e801fbb29499b654873ecaec260fb2d',
      'e93c7a0e975b273cac6768795c615a9f32ca6ade0f45e99a97215b36ca87a4f7'],
     list('badacdbccdcdacdaac'), [110, 118, 120, 124, 126, 127],
     '5c6fb1e1b1aebc30901e566933dcf0b26c4861b3a58450170cda5727aaeb7341'),
]:
    d = json.loads((R / 'review-data' / f'biology-ecosystem-dr-ali-v2-{filename}.json').read_text())
    assert d['status'] == a['status'] and d['source_pdf'] == source and d['source_sha256'] == a['source_sha256']
    assert d['chapter'] == a['chapter'] and d['bank_file'] == name and d['figures'] == {}
    assert d['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
    assert d['source_question_span'] == [start, end] and d['source_pdf_pages'] == pages
    assert d['source_page_render_sha256'] == dict(zip(map(str, pages), digests))
    assert d['printed_key_pdf_page'] == 315 and d['printed_key_render_sha256'] == a['printed_key_render_sha256']
    assert len(keys) == end - start + 1 and d['verified_printed_keys'] == dict(zip(map(str, range(start, end+1)), keys))
    assert list(d['numbered_holds']) == list(map(str, holds)) and all(d['numbered_holds'].values())
    batch = [q for q in bank['questions'] if start <= q['no'] <= end]
    assert [q['no'] for q in batch] == [n for n in range(start, end+1) if n not in holds]
    assert d['batch_questions_sha256'] == batch_digest == sha(canon(batch))
    assert [row['printed_question'] for row in d['published']] == [q['no'] for q in batch]
    for q, row in zip(batch, d['published']):
        n = q['no']; page = pages[0] if n <= (99 if start == 84 else 118) else pages[1]
        assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-start])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page, digest in d['source_page_render_sha256'].items():
        render = R / f'source-pdfs/dr-ali-review/volume-2-review-289-304/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == digest
assert json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q84-109.json').read_text())['verified_printed_keys']['101'] == ''
e = json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q128-149.json').read_text())
assert e['status'] == a['status'] and e['source_pdf'] == source and e['source_sha256'] == a['source_sha256']
assert e['chapter'] == a['chapter'] and e['bank_file'] == name
assert e['source_render_manifest_git_blob_shas'] == a['source_render_manifest_git_blob_shas']
assert e['source_question_span'] == [128, 149] and e['source_pdf_pages'] == [303, 304, 305]
assert e['source_page_render_sha256'] == {
    '303': '9db3190ea513b1b31b00a0b943005fa445351d7d292a407dee888c542176a122',
    '304': 'aa54465d2524d8094e9c60459ee2b9b71d0f64eb02674b1b10693ee34034fa47',
    '305': 'a8c81a708a6ba2e6c5251b6345fbfd0a79bf044a56a4ca057f6873ae797e0ea3',
}
assert e['printed_key_pdf_page'] == 315 and e['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys4 = 'cabccbbadddbccaaccadca'
assert len(keys4) == 22 and e['verified_printed_keys'] == dict(zip(map(str, range(128, 150)), keys4))
assert list(e['numbered_holds']) == list(map(str, [128, 130, 131, 134, 135, 139, 140, 142, 143, 148]))
assert all(e['numbered_holds'].values())
qs4 = [q for q in bank['questions'] if 128 <= q['no'] <= 149]
assert len(qs4) == 12
assert [q['no'] for q in qs4] == [n for n in range(128, 150) if str(n) not in e['numbered_holds']]
assert e['batch_questions_sha256'] == 'd6b4d1d64dcf9089caebd8411d6a18d0c74c5e1cab6715d73e09ad1cac63bf16' == sha(canon(qs4))
assert [row['printed_question'] for row in e['published']] == [q['no'] for q in qs4]
figures4 = {
    'pdf-figures/biology-ecosystem-dr-ali-v2-q136-trophic-chains.png': (303, [335, 2235, 2550, 3150], '545175e2282695c616c11b11e743e16d7a2e4e68d05b6a4a4908dcf18423abae'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q138-nutrient-paths.png': (304, [875, 620, 2050, 1580], 'f13ecf8fdf452271e0a6d812471be1efffd0fedfee5cda0bbe12672342f55a68'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q147-nitrogen-cycle.png': (305, [555, 1600, 2220, 2250], 'c8f6eaafd74d83d8115db8edebdd6a1e4c7551a4e5615d85bbfc73a60a345e0f'),
}
assert e['figures'] == {f: {'sha256': digest, 'source_pdf_page': page, 'crop_box_144dpi': box} for f, (page, box, digest) in figures4.items()}
for ref, (_, _, digest) in figures4.items(): assert sha((R / 'images' / ref).read_bytes()) == digest
for q, row in zip(qs4, e['published']):
    n = q['no']; page = 303 if n <= 136 else 304 if n <= 142 else 305
    assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys4[n-128])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [f for f in figures4 if f'q{n:03}' in f]
    assert q['optionImages'] == [[], [], [], []] and q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in e['source_page_render_sha256'].items():
    directory = '289-304' if int(page) <= 304 else '305-315'
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-{directory}/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
f = json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q150-167.json').read_text())
assert f['status'] == a['status'] and f['source_pdf'] == source and f['source_sha256'] == a['source_sha256']
assert f['chapter'] == a['chapter'] and f['bank_file'] == name
assert f['source_render_manifest_git_blob_shas'] == {'305-315': '0ce9de1fd435a5e84ffb68ecadba23e2428a78a0'}
assert f['source_question_span'] == [150, 167] and f['source_pdf_pages'] == [306, 307]
assert f['source_page_render_sha256'] == {
    '306': '892e7663c7d004cee4aea82fac3bf8dde66c56f859be36396c2180a5e1927343',
    '307': '9fe278debdfce82c2379c1d4fc565700f5e1c5b04bf903485c04404f9c05e933',
}
assert f['printed_key_pdf_page'] == 315 and f['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys5 = 'abaabbaddacabdddbb'
assert len(keys5) == 18 and f['verified_printed_keys'] == dict(zip(map(str, range(150, 168)), keys5))
assert list(f['numbered_holds']) == list(map(str, [150, 151, 152, 158, 162, 163, 164, 165]))
assert all(f['numbered_holds'].values())
qs5 = [q for q in bank['questions'] if 150 <= q['no'] <= 167]
assert len(qs5) == 10
assert [q['no'] for q in qs5] == [n for n in range(150, 168) if str(n) not in f['numbered_holds']]
assert f['batch_questions_sha256'] == 'c67b53d9ddf747f001aa7681af417e12368487daf515da2a8ca7c8da0102e834' == sha(canon(qs5))
assert [row['printed_question'] for row in f['published']] == [q['no'] for q in qs5]
figures5 = {
    'pdf-figures/biology-ecosystem-dr-ali-v2-q157-phosphorus-cycle.png': (306, [900, 1790, 1810, 2590], 'b11beae4cbe6ffb49fb2b233f1795d2d39a3b1885091b0ec10f2a90f84f60742'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q160-inverted-biomass.png': (307, [865, 230, 1710, 480], 'c1e19dac3450b49a75541a5f8a16d0c4bdc20d50a003d4d7ebc6647b7e7049d3'),
}
assert f['figures'] == {ref: {'sha256': digest, 'source_pdf_page': page, 'crop_box_144dpi': box} for ref, (page, box, digest) in figures5.items()}
for ref, (_, _, digest) in figures5.items(): assert sha((R / 'images' / ref).read_bytes()) == digest
for q, row in zip(qs5, f['published']):
    n = q['no']; page = 306 if n <= 159 else 307
    assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys5[n-150])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [ref for ref in figures5 if f'q{n:03}' in ref]
    assert q['optionImages'] == [[], [], [], []] and q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in f['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-305-315/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
g = json.loads((R / 'review-data/biology-ecosystem-dr-ali-v2-q168-192.json').read_text())
assert g['status'] == a['status'] and g['source_pdf'] == source and g['source_sha256'] == a['source_sha256']
assert g['chapter'] == a['chapter'] and g['bank_file'] == name
assert g['source_render_manifest_git_blob_shas'] == {'305-315': '0ce9de1fd435a5e84ffb68ecadba23e2428a78a0'}
assert g['source_question_span'] == [168, 192] and g['source_pdf_pages'] == [307, 308, 309, 310]
assert g['source_page_render_sha256'] == {
    '307': '9fe278debdfce82c2379c1d4fc565700f5e1c5b04bf903485c04404f9c05e933',
    '308': '6899474c6c980af47929b50b0670e54ba6cf05d6b573dbc6153c647f771a4053',
    '309': 'e75ba5639ccdc381ea581e88fbd96e085ba38b36c77e1ea671c10ec1c6e215fe',
    '310': '0fcefe7749a492157e00e4428cce050737e449084e2eed3d2b5e29737917ca6b',
}
assert g['printed_key_pdf_page'] == 315 and g['printed_key_render_sha256'] == a['printed_key_render_sha256']
keys6 = 'bbdacacaabcbcdcdbabcaddca'
assert len(keys6) == 25 and g['verified_printed_keys'] == dict(zip(map(str, range(168, 193)), keys6))
assert list(g['numbered_holds']) == list(map(str, [168, 171, 176, 178, 179, 181, 182, 183, 185, 190]))
assert all(g['numbered_holds'].values())
qs6 = [q for q in bank['questions'] if 168 <= q['no'] <= 192]
assert len(qs6) == 15
assert [q['no'] for q in qs6] == [n for n in range(168, 193) if str(n) not in g['numbered_holds']]
assert g['batch_questions_sha256'] == '1eb63b2c66307085a286a48dbfeb4fb2ecc4181777d13f5f7bce8a6c9bbe17ac' == sha(canon(qs6))
assert [row['printed_question'] for row in g['published']] == [q['no'] for q in qs6]
figures6 = {
    'pdf-figures/biology-ecosystem-dr-ali-v2-q172-energy-pyramids.png': (308, [320, 1700, 2410, 2000], '3023141ce61051737dcff936dd7936038d915841edaec9dfdedcaccd157466c5'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q177-lithosere-stages.png': (309, [990, 175, 1820, 765], '8d3b7700ad3c713634742e8d1a4a36c39b83a9c7bb9f1930a1864f8ac9bd0a95'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q180-food-web.png': (309, [980, 1340, 1770, 1980], '12c2b4d3c547ea95ad6d4b5892e8792a346830acf6c530d3582e7a540876bd25'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q192-hydrosere-stages.png': (310, [310, 2110, 2210, 3125], 'b1f6dbecd798bfbb786b33c02694b92a956dada90c1817b270e90d9d6d659e0b'),
}
assert g['figures'] == {ref: {'sha256': digest, 'source_pdf_page': page, 'crop_box_144dpi': box} for ref, (page, box, digest) in figures6.items()}
for ref, (_, _, digest) in figures6.items(): assert sha((R / 'images' / ref).read_bytes()) == digest
for q, row in zip(qs6, g['published']):
    n = q['no']; page = 308 if n <= 176 else 309 if n <= 182 else 310
    assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys6[n-168])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == [ref for ref in figures6 if f'q{n:03}' in ref]
    assert q['optionImages'] == [[], [], [], []] and q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
assert next(q for q in qs6 if q['no'] == 172)['o'] == ['Diagram (a)', 'Diagram (b)', 'Diagram (c)', 'Diagram (d)']
for page, digest in g['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-2-review-305-315/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
# Close the final printed range, including the cross-page Q224 diagram and its options.
final_batches = [
    ('q193-220', 193, 220, [311, 312, 313],
     ['a8e933f80c9404557b00226ada208d03fe8b63913868f3e4481cd3eafe24d50b',
      'f7e448fd43afd69b9eb53f7b1169dc19d63f3c7802a9ebaf36d0eb0b261e3ca7',
      '2b1dc9684b54e835d9bf7438ff73281c1caed88403ee6c24803be38c40176ea0'],
     'aabdcadaadbaaadcaacdacababcd', [208, 209, 211],
     '913f03bebe5ddcb671fc0fb68d1858d98edf33e3aa0fd608367a2b7ce1b13bd4'),
    ('q221-236', 221, 236, [313, 314, 315],
     ['2b1dc9684b54e835d9bf7438ff73281c1caed88403ee6c24803be38c40176ea0',
      '34953a58e78da250a1fa5bd23f1629ad167d7d3d8a76b674531ee8f993cab990',
      'e87f9f0d1ad2465c31a0017143a49333d573612d19fef1fa0bbe56d12f534fcc'],
     'adbadcbbacdadbab', [223, 226, 229, 232],
     'c562980ef38f46457d3a38f3965e869950e84cc378619f2387a699c14f9cb7c7'),
]
last_figures = {
    'pdf-figures/biology-ecosystem-dr-ali-v2-q224-food-web.png': (313, [890, 2610, 1920, 3280], '45a1188508e38e84b0e9fa5d0c869d9bf45f7a7fd895c45b777076a163c47771'),
    'pdf-figures/biology-ecosystem-dr-ali-v2-q225-marine-biomass.png': (314, [920, 630, 1460, 860], 'ba3eba497e261158913783bd20716c6b4b359289d7cd19b25b6df013428b82ac'),
}
for filename, start, end, pages, digests, keys, holds, batch_digest in final_batches:
    h = json.loads((R / 'review-data' / f'biology-ecosystem-dr-ali-v2-{filename}.json').read_text())
    assert h['status'] == a['status'] and h['source_pdf'] == source and h['source_sha256'] == a['source_sha256']
    assert h['chapter'] == a['chapter'] and h['bank_file'] == name
    assert h['source_render_manifest_git_blob_shas'] == {'305-315': '0ce9de1fd435a5e84ffb68ecadba23e2428a78a0'}
    assert h['source_question_span'] == [start, end] and h['source_pdf_pages'] == pages
    assert h['source_page_render_sha256'] == dict(zip(map(str, pages), digests))
    assert h['printed_key_pdf_page'] == 315 and h['printed_key_render_sha256'] == a['printed_key_render_sha256']
    assert len(keys) == end - start + 1 and h['verified_printed_keys'] == dict(zip(map(str, range(start, end+1)), keys))
    assert list(h['numbered_holds']) == list(map(str, holds)) and all(h['numbered_holds'].values())
    expected_figures = last_figures if start == 221 else {}
    assert h['figures'] == {ref: {'sha256': digest, 'source_pdf_page': page, 'crop_box_144dpi': box}
                           for ref, (page, box, digest) in expected_figures.items()}
    batch = [q for q in bank['questions'] if start <= q['no'] <= end]
    assert [q['no'] for q in batch] == [n for n in range(start, end+1) if n not in holds]
    assert h['batch_questions_sha256'] == batch_digest == sha(canon(batch))
    assert [row['printed_question'] for row in h['published']] == [q['no'] for q in batch]
    for q, row in zip(batch, h['published']):
        n = q['no']
        page = 311 if n <= 201 else 312 if n <= 211 else 313 if n <= 224 else 314 if n <= 233 else 315
        source_pages = [313, 314] if n == 224 else [page]
        assert q['id'] == q['qKey'] == row['id'] == f'ecosystem-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-start])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == source_pages
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source and q['c'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == [ref for ref in expected_figures if f'q{n:03}' in ref]
        assert q['optionImages'] == [[], [], [], []] and q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page, digest in h['source_page_render_sha256'].items():
        render = R / f'source-pdfs/dr-ali-review/volume-2-review-305-315/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == digest
for ref, (_, _, digest) in last_figures.items(): assert sha((R / 'images' / ref).read_bytes()) == digest
assert len(bank['questions']) == 166
all_holds = set().union(*(set(json.loads(p.read_text())['numbered_holds'])
                         for p in (R / 'review-data').glob('biology-ecosystem-dr-ali-v2-q*.json')))
assert len(all_holds) == 70 and {q['no'] for q in bank['questions']} | set(map(int, all_holds)) == set(range(1, 237))
assert {q['no'] for q in bank['questions']} & set(map(int, all_holds)) == set()
print('PASS Dr. Ali Ecosystem Q1–Q236: 166 source/key-checked cards; 70 individually numbered, unscored holds')
