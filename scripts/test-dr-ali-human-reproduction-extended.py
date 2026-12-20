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
assert len(by_no) == len(bank['questions']) == 67
assert [q['no'] for q in bank['questions']] == sorted(by_no)
assert bank['chapter'] == 'Human Reproduction' and bank['sourceId'] == 'dr-ali'
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 3 · source-reviewed (Q1–Q94; 27 holds excluded)'
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_digest = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
key_digest = 'eba5d5a0d5169c6abe388c34e371aa92cd84458bc191bcfb5d3f15eeb81e98c0'
# Each printed-key sequence and disposition is independently pinned to the viewed answer grid and scan.
specs = [
    ('30-37', 30, 37, 'cdbbaaba', [30, 32, 37], [31, 33, 34, 35, 36], {40: '7f302c6af65177027af33370026c599140f296bdab9a2417a8400dc037ca1984', 41: 'e8ce2ffa8e89e8e14af06fce225d38f129d02b2ca25e3c9f909c54a9c627b908'}, {31: (40, [930, 1350, 1950, 2010], 'female-hormone-flow'), 33: (41, [1070, 270, 1780, 935], 'sperm'), 34: (41, [1080, 1120, 1730, 1470], 'blastocyst'), 36: (41, [1550, 2020, 2260, 2500], 'ovary')}),
    ('38-48', 38, 48, 'aaacbdcbcbb', [41, 45, 46], [38, 39, 40, 42, 43, 44, 47, 48], {42: 'b2f14e5d83508f4d0461bc0c58df9736f6e03f6d8837cdb38fe40a92bc0e9ef7', 43: '1f539385797ba6a6aa52b4599a3bbf5c14d00ee1285bb0febc2eadf57e035438'}, {39: (42, [800, 400, 2040, 1120], 'cycle-hormones'), 47: (43, [780, 1300, 2060, 2180], 'cleavage-implantation'), 48: (43, [1590, 2570, 2230, 3160], 'ovulation')}),
    ('49-72', 49, 72, 'dcdcbbcab bac cacbbcabbbdd'.replace(' ', ''), [49, 51, 52, 67], [50, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 68, 69, 70, 71, 72], {44: 'b5903d43b95defb3bb36aac275c6666943ea965cd32dafe10b02fb3a2c1ea662', 45: '1d9849cfd9863abfef2a013e5230dd70a35cc0c561bf24ea99a2f6ce0748d951'}, {}),
    ('73-94', 73, 94, 'abcddddadcd d c a b a c c c a c d'.replace(' ', ''), [84, 87, 88, 90], [73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 85, 86, 89, 91, 92, 93, 94], {46: '799bbc95111d6ea2dd7c83aee9a56778749e365094371841d251a4067a082081', 47: '409250baeed9c593a671a72f617794ff6f57e57176ddcc3d1055a0ed22750c78'}, {73: (46, [290, 240, 730, 675], 'option-a')}),
]
seen = set()
for suffix, first, last, keys, holds, published, page_digests, figure_specs in specs:
    audit = json.loads((ROOT / 'review-data' / f'biology-human-reproduction-dr-ali-v2-q{suffix}.json').read_text())
    assert len(keys) == last-first+1, suffix
    assert audit['source_pdf'] == bank['sourcePdf'] == source
    assert audit['source_sha256'] == source_digest
    assert audit['source_render_manifest_git_blob_sha'] == '1a0bd12d6232a5c52f731cc2fe2ece85de4c2a65'
    assert audit['key_render_manifest_git_blob_sha'] == 'e5c51370423811bc153ea5c44ce36e0f9040d6e7'
    assert audit['printed_key_pdf_page'] == 61 and audit['printed_key_render_sha256'] == key_digest
    assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == bank_name
    assert audit['source_question_span'] == [first, last]
    assert audit['source_pdf_pages'] == list(page_digests)
    assert audit['source_page_render_sha256'] == {str(k): v for k, v in page_digests.items()}
    assert audit['verified_printed_keys'] == dict(zip(map(str, range(first, last+1)), keys))
    assert sorted(map(int, audit['numbered_holds'])) == holds
    assert all(audit['numbered_holds'].values())
    assert [row['printed_question'] for row in audit['published']] == published
    assert set(published) | set(holds) == set(range(first, last+1)) and not set(published) & set(holds)
    assert sha(canon([q for q in bank['questions'] if first <= q['no'] <= last])) == audit['batch_questions_sha256']
    assert not seen.intersection(range(first, last+1))
    seen.update(range(first, last+1))
    for page, digest in page_digests.items():
        render = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-32-47' / f'pdf-page-{page:04}.jpg'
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
assert seen == set(range(30, 95))
assert len(by_no) == 67 and all(n not in by_no for n in (30, 32, 37, 41, 45, 46, 49, 51, 52, 67, 84, 87, 88, 90))
key_render = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-48-61/pdf-page-0061.jpg'
if key_render.exists():
    assert sha(key_render.read_bytes()) == key_digest
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(bank_name) == 1
assert catalog['chapterCounts']['Biology|Human Reproduction'] == 303
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 3 Human Reproduction Q1–Q94: 67' in report
print('PASS Dr. Ali Human Reproduction Q30–Q94: 51 reviewed cards, 14 numbered holds; later source cells unapproved')
