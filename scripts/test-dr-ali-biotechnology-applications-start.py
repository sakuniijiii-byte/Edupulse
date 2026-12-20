#!/usr/bin/env python3
"""Guard Dr. Ali Volume 2 applications source, conflicting heading, key, cards and holds."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
name='biology-biotechnology-and-its-applications-dr-ali-ex1.json'
bank=json.loads((R/'data'/name).read_text())
a=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q1-12.json').read_text())
source='DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
assert bank['chapter']==a['chapter']=='Biotechnology and its Applications' and bank['subject']=='Biology'
assert bank['sourceId']=='dr-ali' and bank['sourcePdf']==a['source_pdf']==source
assert bank['exerciseLabel']=='Volume 2 · next biotechnology chapter · source-reviewed (Q1–Q12; 3 holds excluded)'
assert a['status']=='PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_sha256']=='2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert a['source_render_manifest_git_blob_shas']=={'247-253':'6e816eadeb0e5e36045ef7c9860c98e46b3266ea'}
assert a['key_render_manifest_git_blob_sha']=='49b98ba8879ccf7a79dd4bfa1cbfccf17f090d4a'
assert a['source_question_span']==[1,12] and a['source_pdf_pages']==[253]
assert a['source_page_render_sha256']=={'253':'e2a27c7b87062e30dc622d6ec55beb6650268086f329f3f2c46d08a117c96219'}
assert a['printed_key_pdf_page']==271 and a['printed_key_render_sha256']=='9847807b6ab8fdec20ee86924a686731e90cb7d762e2253da53d6c7dbf40bd67'
keys='bdddcbdadcda';assert a['verified_printed_keys']==dict(zip(map(str,range(1,13)),keys))
assert a['bank_file']==name and a['figures']=={}
assert list(a['numbered_holds'])==['5','8','11'] and all(a['numbered_holds'].values())
assert 'heading' in a['note'] and 'Chapter 13' in a['note']
qs=bank['questions'];assert [q['no'] for q in qs]==[1,2,3,4,6,7,9,10,12]
assert a['batch_questions_sha256']=='fbbdf3b2a63cdb534b2263c2e8d2db249c66ed4b10c09a81d4251d775b105a52'==sha(canon(qs))
assert [r['printed_question'] for r in a['published']]==[q['no'] for q in qs]
for q,row in zip(qs,a['published']):
 n=q['no'];assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==253 and q['sourcePages']==row['pdf_pages']==[253]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for path,digest in [(R/'source-pdfs/dr-ali-review/volume-2-review-247-253/pdf-page-0253.jpg',a['source_page_render_sha256']['253']),(R/'source-pdfs/dr-ali-review/volume-2-review-270-272/pdf-page-0271.jpg',a['printed_key_render_sha256'])]:
 if path.exists():assert sha(path.read_bytes())==digest
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Biotechnology and its Applications']==137
print('PASS Dr. Ali Biotechnology Applications Q1–Q12: 9 source/key-reviewed cards, 3 numbered holds; duplicated chapter heading recorded')
