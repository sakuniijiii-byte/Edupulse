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
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 22 · source-reviewed Q1–Q26; 4 holds excluded'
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
assert [q['no'] for q in bank['questions']] == [n for n in range(1, 27) if str(n) not in d['numbered_holds']]
assert sha(canon(bank['questions'])) == d['batch_questions_sha256'] == '95e76467e4543b8de278376f06199bad102ea01d64224b12ed6565ed6e793ca8'
assert [row['printed_question'] for row in d['published']] == [q['no'] for q in bank['questions']]
for q, row in zip(bank['questions'], d['published']):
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
assert len(bank['questions']) == 22
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Chemical Coordination and Integration'] == 180
print('PASS Volume 1 Chemical Coordination Q1–Q26: 22 scored, 4 holds; Q27–Q202 unreviewed')
