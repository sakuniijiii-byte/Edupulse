#!/usr/bin/env python3
"""Guard source-verified start of XI Full Syllabus Test II (numeric 1–4 key)."""
import hashlib
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-diversity-in-the-living-world-dr-ali-v1-full-test2-q1-10.json'
d = json.loads((R/'review-data/biology-full-test-2-dr-ali-v1-q1-10.json').read_text())
bank = json.loads((R/'data'/name).read_text())
assert d['status'] == 'PARTIAL TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert d['source_pdf'] == bank['sourcePdf'] == 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['source_render_manifest_git_blobs'] == {'571-586':'50146eac87a06db763e8d0549fe04bd32027eae0',
                                                '587-597':'a04884a515c45868bb3e689b5cd4366e0bcebf76'}
assert d['section'] == 'XI Full Syllabus Test II' and d['source_question_span'] == [1,10]
assert d['source_pdf_pages'] == [580,581] and d['source_page_render_sha256'] == {
    '580':'2a7373a7cec0c28028a41da6899ebd30e3358967aa5c26e02c1c007baa365913',
    '581':'f910f5965c9e82aacfbbd2c4392e42a2dc288eb0f4df4bbb94542ef2fd66f3e2'}
assert d['printed_key_pdf_page'] == 589 and d['printed_key_render_sha256'] == 'f6dcb49511ee43540f7b37d3319c90fa87f941bdbc3bbc21f0d8706dd5886fd2'
keys = '2434224141'
assert d['verified_printed_keys'] == {str(n):keys[n-1] for n in range(1,11)}
assert set(d['numbered_holds']) == {'6','7','10'}
assert sha(canon(d['numbered_holds'])) == '1b38d672c5a22bac98b1062c2a445bf7d508f24eb04a1485b828056981507ffb'
assert all(h['printed_key'] == keys[int(n)-1] and h['reason'] and set(h['source_pdf_pages']) <= {580,581}
           for n,h in d['numbered_holds'].items())
assert d['figures'] == {}
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'full-test-2'
assert bank['exerciseLabel'] == 'Volume 1 · XI Full Syllabus Test II · source-reviewed Q1–Q10; 3 holds excluded'
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Diversity in the Living World'
assert [q['no'] for q in bank['questions']] == [1,2,3,4,5,8,9]
assert d['bank_files'] == {name:sha(canon(bank['questions']))}
assert sha(canon(bank['questions'])) == '4fcb8fc650dd0719b8b53240302b327fa507661dbe09445c626734b2b337fc93'
assert [row['printed_question'] for row in d['published']] == [q['no'] for q in bank['questions']]
for q,row in zip(bank['questions'],d['published']):
    n=q['no']
    assert row['bank_file'] == name and row['chapter'] == bank['chapter'] == q['c'] == q['topic']
    assert q['id'] == q['qKey'] == row['id'] == f'v1-full-test2-q{n:03d}'
    assert q['a'] == row['printed_key'] == int(keys[n-1]) and q['acceptedCorrect'] == [q['a']-1]
    assert q['source'] == 'dr-ali' and q['section'] == 'full-test-2' and q['lockOrder'] is True
    assert q['sourcePage'] == row['pdf_page'] == 580 and q['sourcePages'] == row['pdf_pages'] == [580]
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg,digest in (*d['source_page_render_sha256'].items(),('589',d['printed_key_render_sha256'])):
    folder = '571-586' if int(pg)<=586 else '587-597'
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes()) == digest
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Diversity in the Living World']==5574
print('PASS Volume 1 XI Test II Q1–Q10: 7 routed scored, 3 held; Q11–Q90 unreviewed')
