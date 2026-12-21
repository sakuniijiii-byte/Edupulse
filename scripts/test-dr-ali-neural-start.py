#!/usr/bin/env python3
"""Guard source-reviewed Neural Control Q1–Q54 with numbered unscored holds."""
import hashlib
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-neural-control-and-coordination-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Neural Control and Coordination'
bank = json.loads((R / 'data' / name).read_text())
assert bank['sourceId'] == 'dr-ali' and bank['sourceLabel'] == 'Dr. Ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 21 · source-reviewed Q1–Q54; 11 holds excluded'
assert bank['subject'] == 'Biology' and bank['sourcePdf'] == source and bank['chapter'] == chapter
batches = [
    (1, 22, 'dcdcadaddbbcbbdcbcacab', {4, 5, 8, 12, 17, 18, 19, 22},
     'b52549383b55ebfe407dd82ae757686732b62351da7cf83a8c11132d83b62928',
     '0ee57767151deb33a42f40f47ae734f2f048d39d743468cc7b76cf87ecf0b9a7',
     {'522': '719d91887369639c4dd7802b894b8a9ac1d386c81e55c68ddca2a8d5f2592e8d',
      '523': '054b41aa7bd56afe35c0e4862a52e13a2a10cec4cc3cb184635c5549e4e41fea',
      '524': 'f4696814754e32df652bb4b46b457e1b5fe6f0d5bc3990d8807b7db8d4dc2554',
      '525': '18d3a9ba46d4fc03a66a2f1168e5dea188677e53b88162dd3003650e12a8d2a6'}),
    (23, 54, 'bcbacaadaabdabbddccaacdabcbbcbac', {26, 40, 42},
     '60b6d21b2d5d2fb5a1340fbd1fd23e1ebba5014b61df5c274a503857f1556fbb',
     '77deb46542be14197d881073392821720a5fe3f9f17431dd3f26966134263663',
     {'526': '2bbfa2b2f892d69c5d694e3cb2de1b08e952ee20d7cf48741969a31f3fc6998e',
      '527': 'ff723e763846a2b51f8a0f5527159470cb0bb429f99affae079d173e87189421',
      '528': 'd15adfc72b27ec01c6c5972d61f338615f849672bfba3fa53b05b9a69aea2608'}),
]
for first, last, letters, held, cards_sha, holds_sha, hashes in batches:
    d = json.loads((R / f'review-data/biology-neural-dr-ali-v1-q{first}-{last}.json').read_text())
    assert d['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert d['source_pdf'] == source and d['chapter'] == chapter and d['bank_file'] == name
    assert d['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
    assert d['source_render_manifest_git_blob_shas'] == {
        '522-537': '4186897e7db29a30c02e4e4774bfc7f90c901bfc',
        '538-548': '1c212ff1776d42ca26f2b8e7a3f976fe0d29fa19'}
    assert d['printed_key_pdf_page'] == 548
    assert d['printed_key_render_sha256'] == 'df0f8168f738445db8e0bfecea0338f59687a1cc5ec6d70687b04ad264af786f'
    assert d['source_question_span'] == [first, last]
    assert d['source_pdf_pages'] == list(map(int, hashes)) and d['source_page_render_sha256'] == hashes
    assert len(letters) == last-first+1
    keys = dict(zip(range(first, last+1), letters))
    assert d['verified_printed_keys'] == {str(n): keys[n] for n in range(first, last+1)}
    assert set(map(int, d['numbered_holds'])) == held and sha(canon(d['numbered_holds'])) == holds_sha
    assert d['figures'] == {}
    assert all(h['printed_key'] == keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= set(map(int, hashes))
               for n, h in d['numbered_holds'].items())
    selected = [q for q in bank['questions'] if first <= q['no'] <= last]
    assert [q['no'] for q in selected] == [n for n in range(first, last+1) if n not in held]
    assert sha(canon(selected)) == d['batch_questions_sha256'] == cards_sha
    assert [row['printed_question'] for row in d['published']] == [q['no'] for q in selected]
    for q, row in zip(selected, d['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'neural-dr-ali-v1-q{n:03d}'
        assert q['a'] == row['printed_key'] == ord(keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
        if n <= 5: expected = [522]
        elif n <= 16: expected = [523]
        elif n <= 19: expected = [524]
        elif n <= 22: expected = [525]
        elif n <= 35: expected = [526]
        elif n == 36: expected = [526, 527]
        elif n <= 42: expected = [527]
        else: expected = [528]
        assert q['sourcePage'] == row['pdf_page'] == expected[0]
        assert q['sourcePages'] == row['pdf_pages'] == expected
        assert set(expected) <= set(map(int, hashes))
        assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
        assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
    for pg, digest in hashes.items():
        image = R / f'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-{int(pg):04}.jpg'
        if image.exists():
            assert sha(image.read_bytes()) == digest
image = R / 'source-pdfs/dr-ali-review/volume-1-review-538-548/pdf-page-0548.jpg'
if image.exists():
    assert sha(image.read_bytes()) == 'df0f8168f738445db8e0bfecea0338f59687a1cc5ec6d70687b04ad264af786f'
assert len(bank['questions']) == 43
assert sorted([q['no'] for q in bank['questions']] + list(batches[0][3] | batches[1][3])) == list(range(1, 55))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Neural Control and Coordination'] == 162
print('PASS Volume 1 Neural Q1–Q54: 43 scored, 11 holds; Q55–Q237 unreviewed; production unverified')
