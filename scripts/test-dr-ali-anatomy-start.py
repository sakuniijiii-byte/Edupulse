#!/usr/bin/env python3
"""Pin initial Volume 1 Anatomy cells against the source page, key and hold."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
keys = 'dadbbdccdabcd'
assert len(keys) == 13
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q1-13.json').read_text())
assert bank['subject'] == 'Biology' and bank['chapter'] == ledger['chapter'] == 'Morphology and Anatomy of Flowering Plants'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['sourcePdf'] == ledger['source_pdf'] == source
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 6 · source-reviewed (Q1–Q13; 1 hold excluded)'
assert ledger['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 13]
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {'121-136': 'f983281c316f068e5d46a79416972e028340a248', '137-152': 'b52e0c0d36b84b81f7b1f132b8500891477a65b6'}
assert ledger['source_pdf_pages'] == [121] and ledger['source_page_render_sha256'] == {'121': '660a5c081e8a16a201b433ba4fc891467dfd000e812045f4626d91cade7814eb'}
assert ledger['printed_key_pdf_page'] == 146 and ledger['printed_key_render_sha256'] == '5cba6925136d1044b225312c0e2ac282109a0cc765c53fa46659c07e189b00d3'
assert ledger['verified_printed_keys'] == {str(n): keys[n-1] for n in range(1, 14)}
assert sha(canon(ledger['numbered_holds'])) == '2d669faa0ab5aa425e58e9f7f60b6ebbe4e3ac35887cf3433b6c8f2047db93b6'
assert list(ledger['numbered_holds']) == ['2']
qs = bank['questions']
assert len(qs) == 12 and [q['no'] for q in qs] == [n for n in range(1, 14) if n != 2]
assert ledger['batch_questions_sha256'] == sha(canon(qs)) == 'c9e6369b2b0409ff32287faad0ee49cae6807bd80b98ccc9bfe29473a565dff2'
assert [row['printed_question'] for row in ledger['published']] == [q['no'] for q in qs]
for q, row in zip(qs, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 121 and q['sourcePages'] == row['pdf_pages'] == [121]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for folder, page, digest in [('volume-1-review-121-136', 121, ledger['source_page_render_sha256']['121']), ('volume-1-review-137-152', 146, ledger['printed_key_render_sha256'])]:
    render = R / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants'] == 441
print('PASS Volume 1 Anatomy Q1–Q13: 12 cards, Q2 held, source p.121 and printed key p.146')
