#!/usr/bin/env python3
"""Check every published Q1–Q6 cell of Dr. Ali Volume 2 chapter 2; never certify the rest."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda o: json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
bank_name = 'biology-sexual-reproduction-in-flowering-plants-dr-ali-ex1.json'
audit = json.loads((ROOT / 'review-data/biology-sexual-reproduction-dr-ali-v2-q1-6.json').read_text())
bank = json.loads((ROOT / 'data' / bank_name).read_text())
assert audit['source_pdf'] == bank['sourcePdf'] == source
assert audit['source_sha256'] == '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert audit['source_render_manifest_git_blob_sha'] == 'd6d6a0304b43b477a4356786ba00d93e1da567b8'
assert audit['key_render_manifest_git_blob_sha'] == 'a75c0d7f7b8c1a469c76e3cf970841770e718dc6'
assert audit['chapter'] == bank['chapter'] == 'Sexual Reproduction in Flowering Plants'
assert audit['bank_file'] == bank_name and audit['source_question_span'] == [1, 6]
assert audit['source_pdf_page'] == 9 and audit['printed_key_pdf_page'] == 31
assert audit['verified_printed_keys'] == dict(zip(map(str, range(1,7)), 'aacddc'))
assert audit['numbered_holds'] == {} and len(audit['published']) == 6
qs = bank['questions']
assert [q['no'] for q in qs] == list(range(1,7))
assert sha(canon(qs)) == audit['batch_questions_sha256']
assert bank['sourceId'] == 'dr-ali' and bank['subject'] == 'Biology' and bank['exercise'] == 'ex1'
for q, row in zip(qs, audit['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question'] == n and q['a'] == row['printed_key'] == ord('aacddc'[n-1])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 9
    assert q['sourcePages'] == [9] and len(q['o']) == 4 and all(q['o'])
    assert q['optionImages'] == [[], [], [], []]
    assert q['img'] == ([audit['figure']['ref']] if n == 4 else [])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
fig = audit['figure']
assert fig['printed_question'] == 4 and fig['source_page'] == 9
assert fig['source_crop_xyxy'] == [700,1310,1800,2220]
raw = (ROOT / 'images' / fig['ref']).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for directory, number, digest in [('volume-2-review-9-20', 9, audit['source_page_render_sha256']),
                                  ('volume-2-review-21-31', 31, audit['printed_key_render_sha256'])]:
    path = ROOT / 'source-pdfs/dr-ali-review' / directory / f'pdf-page-{number:04}.jpg'
    if path.exists():
        assert sha(path.read_bytes()) == digest
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(bank_name) == 1
assert catalog['chapterCounts']['Biology|Sexual Reproduction in Flowering Plants'] == 203
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 2 Sexual Reproduction Q1–Q6: 6' in report
print('PASS Dr. Ali Volume 2 chapter 2 Q1–Q6: 6 ordered, printed-key-reviewed cards; source figure SHA pinned; PDF incomplete')
