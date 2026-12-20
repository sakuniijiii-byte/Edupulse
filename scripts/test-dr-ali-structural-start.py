#!/usr/bin/env python3
"""Guard Volume 1 Chapter 7 source/key-checked starting cells without certifying the PDF."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-structural-organisation-in-animals-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
bank = json.loads((R / 'data' / name).read_text())
audit = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q1-15.json').read_text())
assert bank['sourceId'] == 'dr-ali' and bank['sourceLabel'] == 'Dr. Ali'
assert bank['exercise'] == 'ex1b' and bank['exerciseLabel'] == 'Volume 1 · Chapter 7 · source-reviewed (Q1–Q15)'
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Structural Organisation in Animals'
assert bank['sourcePdf'] == audit['source_pdf'] == source
assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert audit['source_render_manifest_git_blob_shas'] == {'137-152': 'b52e0c0d36b84b81f7b1f132b8500891477a65b6', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert audit['source_question_span'] == [1, 15] and audit['source_pdf_pages'] == [147, 148]
assert audit['source_page_render_sha256'] == {'147': '40d36d726baffa0900cdaa9ac7d9c2ac2f0dad57228297a8d9dbd1494a3c3b03', '148': 'c4bbe9c3eafb1437a882d3f754eeb6ffc57adb5d9d42338ee08038cbb2166105'}
assert audit['printed_key_pdf_page'] == 182 and audit['printed_key_render_sha256'] == 'c3cc56ee97c63e7554d87476ab99b616901d9b978f6057320f701a96cecd0dab'
keys = 'babdddbbbbccdcd'
assert audit['verified_printed_keys'] == {str(n): keys[n-1] for n in range(1, 16)}
assert audit['numbered_holds'] == {} and audit['figures'] == {}
qs = bank['questions']
assert len(qs) == 15 and [q['no'] for q in qs] == list(range(1, 16))
assert audit['batch_questions_sha256'] == sha(canon(qs)) == 'ed2a83dfb243384f4acfc9195a94e2bf5860288afadc4bbe05dad8a97125d2cb'
assert [row['printed_question'] for row in audit['published']] == list(range(1, 16))
for q, row in zip(qs, audit['published']):
    n = q['no'];page = 148 if n >= 13 else 147
    pages = [147, 148] if n == 13 else [page]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in {**audit['source_page_render_sha256'], '182': audit['printed_key_render_sha256']}.items():
    folder = 'volume-1-review-137-152' if int(page) <= 152 else 'volume-1-review-169-184'
    render = R / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Structural Organisation in Animals'] == 148
print('PASS Volume 1 Structural Organisation in Animals Q1–Q15: 15 cards, zero holds, source pp.147–148 and printed key p.182; PDF incomplete')
