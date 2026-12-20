#!/usr/bin/env python3
"""Guard Chapter 4 source-reviewed cells, printed keys, crops and numbered holds."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-reproductive-health-dr-ali-ex1.json'
bank = json.loads((ROOT / 'data' / name).read_text())
questions = bank['questions']
by_no = {q['no']: q for q in questions}
assert len(questions) == len(by_no) == 63
assert list(by_no) == sorted(by_no)
assert bank['chapter'] == 'Reproductive Health' and bank['sourceId'] == 'dr-ali'
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 4 · source-reviewed (Q1–Q90; 27 holds excluded)'
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_sha = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
manifest = '03583c819afa67bc9541e6ad61ff1ac7dd3c3b10'
key_sha = '3ca16a65eae6edd3609071f3c6d45b78d7d8ab7ec3b3e8933b966c7603f7053b'
source_pages = dict(zip(range(62,74), [
    '8996130c3cc687f132f3b0038105de224b32d6f2ff9d3dee9355fcf9e81d2a88',
    'cd4c0361d87894fdba2199163d6337b6935ce469914055bce6fced02689d2bd6',
    'f4ded80bd0e05bfc3bba555e4225e5d2e92f7df688c9e0cbdfb301e3e3f050c7',
    'a83754ef98d9831c467ffa31096a22d73c441c3bc4fe03cc838470396064e3b3',
    '0ec65ddffbb6932eca2506d3ae1a60da06275fe403b61a7bf7d7d35e283f4a09',
    '210ce832e6c64a5f42a69ab7b63a98cb9d7a6deabfd94e92e2f978ce62bd2cb8',
    '7ab0695bd75f3ad34bcdc98f0edef23bca102185e7eaa41cfdb22f72a41fd28a',
    '78c53246608cf652f370bd504581c4374420060b524f8059ff6984dfbc7598b6',
    '1f6b7f76af7fc3e48fca71345ab062b5d4bc3c3eb0e95e6e70a9c4157fd168b3',
    '67284d04128aa254f81f4552f9347f0ff1eaa6d9631ae40c9be31b496c8fed1f',
    '47b0490a21fc0dd3dece5621618fc7242a85a867d4ea1f90d3ab222b34de39ec',
    key_sha,
]))
figure_specs = {
    46: (67, [320,1950,2220,2430], '79c625a608ec8664b9fa4f07b851bcf8761fb9f0370f98cf587dc5b6ada2493b'),
    65: (70, [720,900,2050,1810], 'fad18046000ba31295a6517a736bad396aa3ef927f4f7910712c8f4491ba24ce'),
    75: (72, [840,370,1610,1000], 'e5aa04b1c6a77583d6bd31f22eb8734c9e2430b1eab5ac13e6156354ece6b768'),
}
specs = [
    ('1-17', 1, 17, 'ccdadcbbbcdacacbb', [1,2,3,4,6,9], '13a940aef83ff75bd9dbe63462f0f34051f424800e303cfb05083c3d5bf4f911'),
    ('18-37', 18, 37, 'ccccdbacaacdbbaacaab', [24,29,36,37], '4acde4d7ff1de149de5582c3fd87ee406e34068b73a5af8309940e10bbaf0190'),
    ('38-54', 38, 54, 'bcdbabbaccbbadccd', [42,44], '4a1dc23a800e761791220347fc0f7f5d72232d7bd31d540c43857cc6aed09017'),
    ('55-73', 55, 73, 'ddcdcdbdaacacdcbbcd', [58,63,64,66,67,68,69,70,72,73], '482fe854c7022e5755f876c81e6016029069e8f90ca0c3d3b4a79ae9b1ec9021'),
    ('74-90', 74, 90, 'dcbbcbdccaaddabcd', [74,80,83,84,89], '23dd8f7bf3acf6bd4403e91200015e09642ac8e5298ff36d8eef9e9322b49cce'),
]
seen = set()
held = set()
for suffix, first, last, key_letters, holds, digest in specs:
    audit = json.loads((ROOT / 'review-data' / f'biology-reproductive-health-dr-ali-v2-q{suffix}.json').read_text())
    assert len(key_letters) == last-first+1, suffix
    assert audit['source_pdf'] == bank['sourcePdf'] == source
    assert audit['source_sha256'] == source_sha
    assert audit['source_render_manifest_git_blob_sha'] == manifest
    assert audit['printed_key_pdf_page'] == 73 and audit['printed_key_render_sha256'] == key_sha
    assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
    assert audit['source_question_span'] == [first,last]
    assert audit['verified_printed_keys'] == dict(zip(map(str,range(first,last+1)),key_letters))
    assert sorted(map(int,audit['numbered_holds'])) == holds
    assert all(audit['numbered_holds'].values())
    assert [row['printed_question'] for row in audit['published']] == [n for n in range(first,last+1) if n not in holds]
    assert sha(canon([q for q in questions if first <= q['no'] <= last])) == audit['batch_questions_sha256'] == digest
    assert audit['source_pdf_pages'] == list(map(int,audit['source_page_render_sha256']))
    assert audit['source_page_render_sha256'] == {str(p): source_pages[p] for p in audit['source_pdf_pages']}
    held.update(holds)
    seen.update(range(first,last+1))
    for page,d in audit['source_page_render_sha256'].items():
        render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-62-77/pdf-page-{int(page):04}.jpg'
        if render.exists():
            assert sha(render.read_bytes()) == d
    for row in audit['published']:
        n = row['printed_question']
        q = by_no[n]
        assert q['id'] == q['qKey'] == row['id'] == f'rh-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(key_letters[n-first])-96
        assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
        assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
        assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] in audit['source_pdf_pages']
        assert q['sourcePages'] == row['pdf_pages'] and all(p in audit['source_pdf_pages'] for p in row['pdf_pages'])
        assert q['img'] == ([audit['figures'][str(n)]['ref']] if str(n) in audit['figures'] else [])
        assert q['optionImages'] == [[],[],[],[]]
        assert len(q['o']) == 4 and all(q['o']) and q['q'] and q['s']
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for key,figure in audit['figures'].items():
        n = int(key)
        assert n in by_no and figure['printed_question'] == n
        assert figure['source_page'] == by_no[n]['sourcePage'] == figure_specs[n][0]
        assert figure['source_crop_xyxy'] == figure_specs[n][1]
        assert figure['sha256'] == figure_specs[n][2]
        ref = figure['ref']
        raw = (ROOT / 'images' / ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == figure['sha256']
        assert figure['source_crop_xyxy'] and ref.startswith('pdf-figures/biology-reproductive-health-dr-ali-v2-')
assert seen == set(range(1,91))
assert len(held) == 27 and set(by_no) == seen - held
key_render = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-62-77/pdf-page-0073.jpg'
if key_render.exists():
    assert sha(key_render.read_bytes()) == key_sha
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(name) == 1
assert catalog['chapterCounts']['Biology|Reproductive Health'] == 154
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 4 Reproductive Health Q1–Q90: 63' in report
print('PASS Dr. Ali Reproductive Health Q1–Q90: 63 source-reviewed cards, 27 numbered holds; held cells excluded')
