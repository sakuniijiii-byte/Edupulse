#!/usr/bin/env python3
"""Guard bounded Volume 1 Body Fluids Q1–Q43, not the whole chapter."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-body-fluids-and-circulation-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Body Fluids and Circulation'
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-body-fluids-dr-ali-v1-q1-23.json').read_text())
assert ledger['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf'] == bank['sourcePdf'] == source
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {
    '447-462': 'cbb605b6100ef1684153bc891bdc2f215d5d4546',
    '463-477': 'd3fc4df7ee97741845133d7da830ce99d48d6fa7'}
assert ledger['chapter'] == bank['chapter'] == chapter and bank['subject'] == 'Biology'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 18 · source-reviewed Q1–Q43; 8 holds excluded'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 23]
assert ledger['source_pdf_pages'] == [447, 448] and ledger['printed_key_pdf_page'] == 477
assert ledger['source_page_render_sha256'] == {
    '447': '35e4c8bf900caccaeed7a1d84d4f9de4cfbd77a29aeaa81cecfdceda721c27ad',
    '448': 'e0b97b75dccfa2c69c3684fecfe7032f8bf4cd215dff493dc5fe3b21a10ddae3'}
assert ledger['printed_key_render_sha256'] == '27fb3742df98f0b0d4b81c7fa5a47fec11ba39cd64ed774eff19057143346559'
keys = dict(enumerate('cdabbaaacccddcadcadadbc', 1))
assert len(keys) == 23 and ledger['verified_printed_keys'] == {str(k): v for k, v in keys.items()}
assert set(ledger['numbered_holds']) == {'21', '23'}
assert sha(canon(ledger['numbered_holds'])) == '93d17b987103cf41fc57d456a9e1a4c0c3af274a92d8b3a392df6555d04ab454'
assert all(ledger['numbered_holds'][str(n)]['printed_key'] == keys[n] for n in (21, 23))
assert ledger['figures'] == {}
cards = [q for q in bank['questions'] if q['no'] <= 23]
assert len(cards) == 21 and [q['no'] for q in cards] == [n for n in range(1, 24) if n not in (21, 23)]
assert sha(canon(cards)) == ledger['batch_questions_sha256'] == '266d149efd28ebd4dad9dd42c4798ef59755d7683ba65c3000e657ceb8da9e0c'
assert [p['printed_question'] for p in ledger['published']] == [q['no'] for q in cards]
for q, row in zip(cards, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'body-fluids-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n]) - 96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (447 if n <= 13 else 448)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True and q['img'] == row['figure_refs'] == []
    assert q['optionImages'] == [[], [], [], []] and q['s'] and len(q['o']) == 4
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest, folder in [(447, ledger['source_page_render_sha256']['447'], '447-462'),
                             (448, ledger['source_page_render_sha256']['448'], '447-462'),
                             (477, ledger['printed_key_render_sha256'], '463-477')]:
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{page:04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
index = json.loads((R / 'data/practice-bank-index.json').read_text())
# The second bounded batch uses the same source/key render manifests but does
# not revise the first batch's source/key/card fingerprints.
next_batch = json.loads((R / 'review-data/biology-body-fluids-dr-ali-v1-q24-43.json').read_text())
assert next_batch['status'] == ledger['status']
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert next_batch[field] == ledger[field]
assert next_batch['source_question_span'] == [24, 43] and next_batch['source_pdf_pages'] == [449, 450]
assert next_batch['source_page_render_sha256'] == {
    '449': '5698761a898916f1953748a141b16aa0e78f0b5e6b7dceaaad25187364c9f239',
    '450': 'b9a14b0c79fc09b66c600840eaea186ac2bc0a448a2c59a5881b73224b1d0435'}
next_keys = dict(zip(range(24, 44), 'cbabacccdbcaaadadcdc'))
assert next_batch['verified_printed_keys'] == {str(k): v for k, v in next_keys.items()}
assert set(map(int, next_batch['numbered_holds'])) == {27, 28, 31, 32, 35, 37}
assert sha(canon(next_batch['numbered_holds'])) == '2043c50f79d22f3ca51ef9efe4c81964d6ec0b72919c7adecda8865d925e65d1'
for n, hold in next_batch['numbered_holds'].items():
    assert hold['reason'] and hold['printed_key'] == next_keys[int(n)]
assert next_batch['figures'] == {}
more = [q for q in bank['questions'] if 24 <= q['no'] <= 43]
assert len(more) == 14 and [q['no'] for q in more] == [n for n in range(24, 44) if n not in (27, 28, 31, 32, 35, 37)]
assert sha(canon(more)) == next_batch['batch_questions_sha256'] == '7b714ee9ff648c92b142a27cf0b367a000de78894bd917dfaef835b974b74c3e'
for q, row in zip(more, next_batch['published']):
    n = q['no']
    assert row['printed_question'] == n and q['id'] == q['qKey'] == row['id'] == f'body-fluids-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(next_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (449 if n <= 34 else 450)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['lockOrder'] and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in next_batch['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-447-462/pdf-page-{int(page):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert len(bank['questions']) == 35 and sorted([q['no'] for q in bank['questions']] + [21, 23, 27, 28, 31, 32, 35, 37]) == list(range(1, 44))
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Body Fluids and Circulation'] == 290
print('PASS Volume 1 Body Fluids Q1–Q43: 35 scored, 8 numbered holds; Q44–Q283 unreviewed')
