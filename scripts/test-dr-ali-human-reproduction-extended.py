#!/usr/bin/env python3
"""Guard individually adjudicated Volume 2 Human Reproduction Q30–Q94, not later OCR."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
bank_name = 'biology-human-reproduction-dr-ali-ex1.json'
bank = json.loads((ROOT / 'data' / bank_name).read_text())
by_no = {q['no']: q for q in bank['questions']}
assert len(by_no) == len(bank['questions']) == 172
assert [q['no'] for q in bank['questions']] == sorted(by_no)
assert bank['chapter'] == 'Human Reproduction' and bank['sourceId'] == 'dr-ali'
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 3 · source-reviewed (Q1–Q260; 88 holds excluded)'
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_digest = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
key_digest = 'eba5d5a0d5169c6abe388c34e371aa92cd84458bc191bcfb5d3f15eeb81e98c0'
# Each printed-key sequence and disposition is independently pinned to the viewed answer grid and scan.
specs = [
    ('30-37', 30, 37, 'cdbbaaba', [30, 32, 37], [31, 33, 34, 35, 36], {40: '7f302c6af65177027af33370026c599140f296bdab9a2417a8400dc037ca1984', 41: 'e8ce2ffa8e89e8e14af06fce225d38f129d02b2ca25e3c9f909c54a9c627b908'}, {31: (40, [930, 1350, 1950, 2010], 'female-hormone-flow'), 33: (41, [1070, 270, 1780, 935], 'sperm'), 34: (41, [1080, 1120, 1730, 1470], 'blastocyst'), 36: (41, [1550, 2020, 2260, 2500], 'ovary')}),
    ('38-48', 38, 48, 'aaacbdcbcbb', [40, 41, 45, 46], [38, 39, 42, 43, 44, 47, 48], {42: 'b2f14e5d83508f4d0461bc0c58df9736f6e03f6d8837cdb38fe40a92bc0e9ef7', 43: '1f539385797ba6a6aa52b4599a3bbf5c14d00ee1285bb0febc2eadf57e035438'}, {39: (42, [800, 400, 2040, 1120], 'cycle-hormones'), 47: (43, [780, 1300, 2060, 2180], 'cleavage-implantation'), 48: (43, [1590, 2570, 2230, 3160], 'ovulation')}),
    ('49-72', 49, 72, 'dcdcbbcab bac cacbbcabbbdd'.replace(' ', ''), [49, 51, 52, 67], [50, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 68, 69, 70, 71, 72], {44: 'b5903d43b95defb3bb36aac275c6666943ea965cd32dafe10b02fb3a2c1ea662', 45: '1d9849cfd9863abfef2a013e5230dd70a35cc0c561bf24ea99a2f6ce0748d951'}, {}),
    ('73-94', 73, 94, 'abcddddadcd d c a b a c c c a c d'.replace(' ', ''), [84, 87, 88, 90], [73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 85, 86, 89, 91, 92, 93, 94], {46: '799bbc95111d6ea2dd7c83aee9a56778749e365094371841d251a4067a082081', 47: '409250baeed9c593a671a72f617794ff6f57e57176ddcc3d1055a0ed22750c78'}, {73: (46, [290, 240, 730, 675], 'option-a')}),
    ('95-121', 95, 121, 'cdccc cc?babadddbabab cdbbbdc'.replace(' ', ''), [95, 96, 97, 98, 99, 102, 109, 111, 121], [100, 101, 103, 104, 105, 106, 107, 108, 110, 112, 113, 114, 115, 116, 117, 118, 119, 120], {48: '55d0f7da74d46b55862743d828ac42e13691cfe540eab20529dc3451888abe26', 49: '657f4e0a1eefe62292a769d2cfdd2d5afc0331561cafeedc30c9d5dca3449b82'}, {}),
    ('122-144', 122, 144, 'daccdddcacbbdbaabacbbda', [122, 126, 128, 129, 130, 138, 140], [123, 124, 125, 127, 131, 132, 133, 134, 135, 136, 137, 139, 141, 142, 143, 144], {50: '3f4fe43eb760d66b264fdebd1213053769896f173bd8022ceb323b2e56194e3d', 51: '18541bf7b88bf4ec3ef93af62eec5fc8ddea16fcf13420d3588be573eeb5079d', 52: '8a707f2c11e79d867e9e0ae1d7681523a33cd7f0a36a6406014f6c35c96b4f4d'}, {}),
    ('145-167', 145, 167, 'dbcdcdaadccbadababdcdcd', [148, 151, 152, 153, 155, 158, 163, 164, 166, 167], [145, 146, 147, 149, 150, 154, 156, 157, 159, 160, 161, 162, 165], {52: '8a707f2c11e79d867e9e0ae1d7681523a33cd7f0a36a6406014f6c35c96b4f4d', 53: '910585eea0f409bdfd00f1fd4f1f65144c4bbbf2ca4b56b7567d53ba8103367a'}, {}),
    ('168-179', 168, 179, 'cbcbdbccacad', [171, 172, 175, 177], [168, 169, 170, 173, 174, 176, 178, 179], {54: 'bb97b2c597acb65a2e6ec52b708a4f9e1ac9f10c993d3e9463f6f402a07fd8c2'}, {}),
    ('180-210', 180, 210, 'acaaddaaddaccbacdbbccaaabbcadbc', [180, 182, 184, 188, 191, 192, 193, 194, 197, 209], [181, 183, 185, 186, 187, 189, 190, 195, 196, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 210], {55: 'e54b237ef087b46f861529e3a5287bbcd7afa8ab597863fd2e9c75b832ad2dde', 56: 'c6521fdaf69e1a9725f3f111280ec87b7003f6bb256f5259281f90fc2d21651b', 57: '79bbb6c28b60572e7be0435d9486535cbb0d0000156e05024c917d641d5ef04c'}, {}),
    ('211-236', 211, 236, 'cacdbcacbdcbbabcdbcccdbbaa', [212, 214, 219, 221, 223, 224, 226, 231, 233, 234], [211, 213, 215, 216, 217, 218, 220, 222, 225, 227, 228, 229, 230, 232, 235, 236], {58: 'e989704b38d1a51e3d539176e856952f4b4b5f7c59fcffc0713540df2ee73402', 59: 'c03d65c6aa5e84e3d7f17e617b3271a7bd0b2b3b2a53abc24a3b9408262a4a68'}, {211: (58, [850, 275, 1370, 640], 'blastocyst')}),
    ('237-260', 237, 260, 'dacbacbdabcbaaccbcabbbcc', [237, 238, 244, 246, 249, 250, 252, 254, 256, 259], [239, 240, 241, 242, 243, 245, 247, 248, 251, 253, 255, 257, 258, 260], {60: '20e0ceb4deb96e825187b4fde393047cfd050adda094e465e1645a8ac649090b', 61: 'eba5d5a0d5169c6abe388c34e371aa92cd84458bc191bcfb5d3f15eeb81e98c0'}, {}),
]
seen = set()
all_holds = set()
for suffix, first, last, keys, holds, published, page_digests, figure_specs in specs:
    audit = json.loads((ROOT / 'review-data' / f'biology-human-reproduction-dr-ali-v2-q{suffix}.json').read_text())
    assert len(keys) == last-first+1, suffix
    assert audit['source_pdf'] == bank['sourcePdf'] == source
    assert audit['source_sha256'] == source_digest
    assert audit['source_render_manifest_git_blob_sha'] == ('e5c51370423811bc153ea5c44ce36e0f9040d6e7' if first >= 95 else '1a0bd12d6232a5c52f731cc2fe2ece85de4c2a65')
    assert audit['key_render_manifest_git_blob_sha'] == 'e5c51370423811bc153ea5c44ce36e0f9040d6e7'
    assert audit['printed_key_pdf_page'] == 61 and audit['printed_key_render_sha256'] == key_digest
    assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == bank_name
    assert audit['source_question_span'] == [first, last]
    assert audit['source_pdf_pages'] == list(page_digests)
    assert audit['source_page_render_sha256'] == {str(k): v for k, v in page_digests.items()}
    assert audit['verified_printed_keys'] == dict(zip(map(str, range(first, last+1)), [None if key == '?' else key for key in keys]))
    assert sorted(map(int, audit['numbered_holds'])) == holds
    all_holds.update(holds)
    assert all(audit['numbered_holds'].values())
    assert [row['printed_question'] for row in audit['published']] == published
    assert set(published) | set(holds) == set(range(first, last+1)) and not set(published) & set(holds)
    assert sha(canon([q for q in bank['questions'] if first <= q['no'] <= last])) == audit['batch_questions_sha256']
    assert not seen.intersection(range(first, last+1))
    seen.update(range(first, last+1))
    for page, digest in page_digests.items():
        render = ROOT / 'source-pdfs/dr-ali-review' / ('volume-2-review-48-61' if page >= 48 else 'volume-2-review-32-47') / f'pdf-page-{page:04}.jpg'
        if render.exists():
            assert sha(render.read_bytes()) == digest
    for row in audit['published']:
        n = row['printed_question']
        q = by_no[n]
        assert q['id'] == q['qKey'] == row['id'] == f'hr-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-first])-96
        assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
        assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
        assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] in page_digests
        assert q['sourcePages'] == row['pdf_pages'] and all(p in page_digests for p in row['pdf_pages'])
        if n == 73:
            assert q['img'] == []
            assert q['optionImages'] == [[audit['figures'][f'73{tag}']['ref']] for tag in 'abcd']
        else:
            assert q['img'] == ([audit['figures'][str(n)]['ref']] if str(n) in audit['figures'] else [])
            assert q['optionImages'] == [[], [], [], []]
        assert len(q['o']) == 4 and all(q['o']) and q['s'] and q['q']
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for key, figure in audit['figures'].items():
        n = int(key[:2]) if key.startswith('73') and len(key) == 3 else int(key)
        assert n in published and figure['printed_question'] == n
        if n == 73:
            tag = key[-1]
            assert figure['source_page'] == 46
            assert figure['source_crop_xyxy'] == {'a': [290, 240, 730, 675], 'b': [765, 240, 1270, 675], 'c': [1320, 240, 1800, 675], 'd': [1830, 240, 2320, 675]}[tag]
        else:
            page, box, tag = figure_specs[n]
            assert figure['source_page'] == page and figure['source_crop_xyxy'] == box
        raw = (ROOT / 'images' / figure['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == figure['sha256']
assert seen == set(range(30, 261))
assert len(by_no) == 172 and len(all_holds) == 75
assert set(by_no).intersection(seen) == seen - all_holds
key_render = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-48-61/pdf-page-0061.jpg'
if key_render.exists():
    assert sha(key_render.read_bytes()) == key_digest
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(bank_name) == 1
assert catalog['chapterCounts']['Biology|Human Reproduction'] == 1458
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 3 Human Reproduction Q1–Q260: 172' in report
print('PASS Dr. Ali Human Reproduction Q30–Q260: 156 reviewed cards, 75 numbered holds; chapter numbering reviewed, held cells unapproved')
