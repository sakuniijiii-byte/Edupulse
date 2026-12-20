#!/usr/bin/env python3
"""Pin the source-reviewed Human Health and Disease start, key, and unscored holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-human-health-and-disease-dr-ali-ex1.json'
bank = json.loads((R/'data'/name).read_text())
audit = json.loads((R/'review-data/biology-human-health-and-disease-dr-ali-v2-q1-29.json').read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_hash = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
page_hashes = {'178': '13b2e81b12e0a8871b7bafe053fb2a49052b0a9079983ece55c12c8e0bbc35a1',
               '179': 'a9bb1f2d12c96744dccbc8c590a4c70f3af4dbe545cf50a45082c56c6b2763c0'}
keys = dict(zip(map(str, range(1, 30)), 'acbbbbabddbaacbddbba'+'aabdbbdcc'))
held = (3, 6, 9, 10, 17)
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Human Health and Disease'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 8 · source-reviewed (Q1–Q29; 5 holds excluded)'
q = bank['questions']
assert len(q) == 24 and [x['no'] for x in q] == [n for n in range(1, 30) if n not in held]
assert len({x['id'] for x in q}) == 24 and all(x['no'] not in held for x in q)
assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert (audit['source_pdf'], audit['source_sha256'], audit['source_render_manifest_git_blob_sha'], audit['key_render_manifest_git_blob_sha']) == (source, source_hash, '13e8a3a4b21abfad0483759fc755c30619540515', 'd0ef70ce27e6d71feb903bac85b285bfc0e62c06')
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_question_span'] == [1, 29] and audit['source_pdf_pages'] == [178, 179]
assert audit['source_page_render_sha256'] == page_hashes
assert audit['printed_key_pdf_page'] == 199 and audit['printed_key_render_sha256'] == '63a6427caebb679ddcafeeff0ef5981eba222bf43b501d24ec6ee542d6e1e920'
assert audit['verified_printed_keys'] == keys
assert list(audit['numbered_holds']) == list(map(str, held)) and all(audit['numbered_holds'].values())
assert audit['batch_questions_sha256'] == '4b3fe12f2de0ed86985e721c79d2f38d30aa9f993c4ddbdd074ddc59c124fc1f' == sha(canon(q))
assert audit['figures'] == {} and [r['printed_question'] for r in audit['published']] == [x['no'] for x in q]
for x, row in zip(q, audit['published']):
    n = x['no']
    page = 178 if n <= 15 else 179
    assert x['id'] == x['qKey'] == row['id'] == f'hhd-dr-ali-v2-q{n:03}'
    assert x['a'] == row['printed_key'] == ord(keys[str(n)])-96
    assert x['acceptedCorrect'] == [x['a']-1] and x['lockOrder'] is True
    assert x['c'] == bank['chapter'] and x['source'] == 'dr-ali' and x['section'] == 'ex1'
    assert x['sourcePdf'] == source and x['sourcePage'] == row['pdf_page'] == page
    assert x['sourcePages'] == row['pdf_pages'] == [page]
    assert x['img'] == [] and x['optionImages'] == [[], [], [], []]
    assert x['q'] and x['s'] and len(x['o']) == 4 and all(x['o'])
    assert sha(x['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in x['o']] == row['ordered_choices_sha256']
for page in (178, 179, 199):
    folder = 'volume-2-review-198-199' if page == 199 else 'volume-2-review-166-181'
    render = R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == ('63a6427caebb679ddcafeeff0ef5981eba222bf43b501d24ec6ee542d6e1e920' if page == 199 else page_hashes[str(page)])
index = json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Human Health and Disease'] == 201
print('PASS Dr. Ali Human Health and Disease Q1–Q29: 24 source/key-reviewed cards, 5 individually numbered holds; later questions unreviewed')
