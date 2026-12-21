#!/usr/bin/env python3
"""Guard bounded Volume 1 Excretory Products Q1–Q32; rest of chapter unreviewed."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-excretory-products-and-their-elimination-dr-ali-ex1b.json'
chapter = 'Excretory Products and their Elimination'
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q1-22.json').read_text())
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert ledger['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf'] == bank['sourcePdf'] == source
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {
    '478-493': 'fc57763d889acff71db8b5c25c54805eb76f0bd6',
    '494-503': '07d5079e5a040fe066eee543944167e72b0d2c7e'}
assert ledger['chapter'] == bank['chapter'] == chapter and bank['subject'] == 'Biology'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 19 · source-reviewed Q1–Q32; 4 holds excluded'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 22]
assert ledger['source_pdf_pages'] == [478, 479] and ledger['printed_key_pdf_page'] == 501
assert ledger['source_page_render_sha256'] == {
    '478': 'fd8808f322f8794cd0926e859939386ecf2a59a83bb344a2c09effe1b96702af',
    '479': 'd4ebeeaacb2079a75ad8b7fab5b1b51407cf8a3ac864bee0fbc98116d1d90e4b'}
assert ledger['printed_key_render_sha256'] == '772aaf0c8d310d6f3624868b522e61c47b41e2a07cba23444f35316f7fc673d9'
letters = 'bcd cdd bdbd acbb ddcc aacd'.replace(' ', '')
assert len(letters) == 22
keys = dict(zip(range(1, 23), letters))
assert ledger['verified_printed_keys'] == {str(n): k for n, k in keys.items()}
assert set(ledger['numbered_holds']) == {'6', '8'}
assert sha(canon(ledger['numbered_holds'])) == 'ad972149725d62d248470d8bd707d659479c7744071ef9c7ce36a78c01fbaa05'
assert all(h['printed_key'] == keys[int(n)] and h['reason'] and h['source_pdf_pages'] == [478]
           for n, h in ledger['numbered_holds'].items())
assert ledger['figures'] == {}
cards = [q for q in bank['questions'] if q['no'] <= 22]
assert len(cards) == 20 and [q['no'] for q in cards] == [n for n in range(1, 23) if n not in (6, 8)]
assert sha(canon(cards)) == ledger['batch_questions_sha256'] == '2ae5843e3977a97f671008a5f15bf7dac2372b6d9635e228b75fbb70edd373e9'
assert [row['printed_question'] for row in ledger['published']] == [q['no'] for q in cards]
for q, row in zip(cards, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (478 if n <= 15 else 479)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
for pg, digest, folder in [(478, ledger['source_page_render_sha256']['478'], '478-493'),
                           (479, ledger['source_page_render_sha256']['479'], '478-493'),
                           (501, ledger['printed_key_render_sha256'], '494-503')]:
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{pg:04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest

second = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q23-32.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert second[field] == ledger[field]
assert second['source_question_span'] == [23, 32] and second['source_pdf_pages'] == [479, 480]
assert second['source_page_render_sha256'] == {
    '479': 'd4ebeeaacb2079a75ad8b7fab5b1b51407cf8a3ac864bee0fbc98116d1d90e4b',
    '480': '96473ab759f4f9e977614cfc9e5861619c932ada079207e44a031868cefcf3ca'}
second_keys = dict(zip(range(23, 33), 'cbbdbbcacd'))
assert second['verified_printed_keys'] == {str(n): k for n, k in second_keys.items()}
assert set(second['numbered_holds']) == {'23', '24'}
assert sha(canon(second['numbered_holds'])) == '66e3e0dc9c11cfb61cfdd59e87b33ff37ddcd3b253ae4b893a1f0dbe569456c7'
assert all(h['printed_key'] == second_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {479, 480}
           for n, h in second['numbered_holds'].items())
assert second['figures'] == {}
more = [q for q in bank['questions'] if 23 <= q['no'] <= 32]
assert len(more) == 8 and [q['no'] for q in more] == list(range(25, 33))
assert sha(canon(more)) == second['batch_questions_sha256'] == '3252e0c8367b829c2ba09e2944602b7c1a4616845d2e41a533ea6f06fca54afa'
assert [r['printed_question'] for r in second['published']] == [q['no'] for q in more]
for q, row in zip(more, second['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(second_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 480 and q['sourcePages'] == row['pdf_pages'] == [480]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
image = R / 'source-pdfs/dr-ali-review/volume-1-review-478-493/pdf-page-0480.jpg'
if image.exists():
    assert sha(image.read_bytes()) == second['source_page_render_sha256']['480']
assert len(bank['questions']) == 28
assert sorted([q['no'] for q in bank['questions']] + [6, 8, 23, 24]) == list(range(1, 33))

index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1
assert index['chapterCounts']['Biology|Excretory Products and their Elimination'] == 189
print('PASS Volume 1 Excretion Q1–Q32: 28 scored, 4 numbered holds; Q33–Q257 unreviewed')
