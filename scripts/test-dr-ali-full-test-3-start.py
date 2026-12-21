#!/usr/bin/env python3
"""Guard source/key reviewed XI Test III Q1–Q16; the figure hold is unscored."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda x:hashlib.sha256(x).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-diversity-in-the-living-world-dr-ali-v1-full-test3-q1-16.json'
d=json.loads((R/'review-data/biology-full-test-3-dr-ali-v1-q1-16.json').read_text())
b=json.loads((R/'data'/name).read_text())
assert d['status']=='PARTIAL TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert d['source_pdf']==b['sourcePdf']=='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['source_render_manifest_git_blob']=='a04884a515c45868bb3e689b5cd4366e0bcebf76'
assert d['section']=='XI Full Syllabus Test III' and d['source_question_span']==[1,16]
assert d['source_pdf_pages']==[590,591] and d['source_page_render_sha256']=={
    '590':'28d2136c325c38d9afd141faf3fae4821e720385fcf68e03c6f1a511d02aa8b6',
    '591':'c7144e7d64dd805d74ff97a82bf1cf01b03cf078fe4dac4d7da8feb70ead0333'}
assert d['printed_key_pdf_page']==597 and d['printed_key_render_sha256']=='724a3ed36348d11afae7acf4daf4973d750f5a786a0832327141bf26a7f6ecd3'
keys='ccdcaadcccbbccba'
assert d['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,17)}
assert set(d['numbered_holds'])=={'16'} and d['numbered_holds']['16']['printed_key']=='a'
assert sha(canon(d['numbered_holds']))=='c9e209589ebde0eda6ee68e3268bbc371ea664a165ce5396af1df2dc23e95905'
assert d['figures']=={} and d['numbered_holds']['16']['reason']
assert b['sourceId']=='dr-ali' and b['exercise']=='full-test-3' and b['subject']=='Biology'
assert b['chapter']=='Diversity in the Living World'
assert b['exerciseLabel']=='Volume 1 · XI Full Syllabus Test III · source-reviewed Q1–Q26; 3 holds excluded'
assert d['bank_files']=={name:sha(canon(b['questions']))}
assert [q['no'] for q in b['questions']]==list(range(1,16))
assert [r['printed_question'] for r in d['published']]==list(range(1,16))
for q,row in zip(b['questions'],d['published']):
    n=q['no']
    assert row['bank_file']==name and row['chapter']==q['c']==q['topic']==b['chapter']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test3-q{n:03d}'
    assert q['a']==ord(row['printed_key'])-96==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-3' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==590 and q['sourcePages']==row['pdf_pages']==[590]
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in (*d['source_page_render_sha256'].items(),('597',d['printed_key_render_sha256'])):
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-587-597/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['files'].count(name)==1 and idx['chapterCounts']['Biology|Diversity in the Living World']==5590
print('PASS Volume 1 XI Test III Q1–Q16: 15 routed scored, 1 figure hold; next ledger checked separately')

second=json.loads((R/'review-data/biology-full-test-3-dr-ali-v1-q17-26.json').read_text())
for field in ('status','source_pdf','source_sha256','source_render_manifest_git_blob','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert second[field]==d[field]
assert second['source_question_span']==[17,26] and second['source_pdf_pages']==[591]
assert second['source_page_render_sha256']=={'591':'c7144e7d64dd805d74ff97a82bf1cf01b03cf078fe4dac4d7da8feb70ead0333'}
second_keys='dbcccdbdad'
assert second['verified_printed_keys']=={str(n):second_keys[n-17] for n in range(17,27)}
assert set(second['numbered_holds'])=={'17','20'}
assert sha(canon(second['numbered_holds']))=='86c8848cf9869b419f7b1b13aff9c3f2c064d48540311ad779dadb9ced721e74'
assert second['figures']=={}
assert all(h['printed_key']==second_keys[int(n)-17] and h['reason'] and h['source_pdf_pages']==[591] for n,h in second['numbered_holds'].items())
assert [row['printed_question'] for row in second['published']]==[18,19,21,22,23,24,25,26]
second_cards={}
for fn,digest in second['bank_files'].items():
    bank=json.loads((R/'data'/fn).read_text())
    assert bank['sourceId']=='dr-ali' and bank['exercise']=='full-test-3' and bank['sourcePdf']==d['source_pdf']
    assert bank['subject']=='Biology' and bank['exerciseLabel']=='Volume 1 · XI Full Syllabus Test III · source-reviewed Q1–Q26; 3 holds excluded'
    assert sha(canon(bank['questions']))==digest and idx['files'].count(fn)==1
    for q in bank['questions']:
        assert q['no'] not in second_cards and q['c']==q['topic']==bank['chapter']
        second_cards[q['no']]=(fn,q)
assert sorted(second_cards)==[r['printed_question'] for r in second['published']]
for row in second['published']:
    n=row['printed_question'];fn,q=second_cards[n]
    assert row['bank_file']==fn and row['chapter']==q['c']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test3-q{n:03d}'
    assert q['a']==ord(row['printed_key'])-96==ord(second_keys[n-17])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-3' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==591 and q['sourcePages']==row['pdf_pages']==[591]
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([q['no'] for q in b['questions']]+list(second_cards)+[int(n) for batch in (d,second) for n in batch['numbered_holds']])==list(range(1,27))
assert idx['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants']==665
assert idx['chapterCounts']['Biology|Structural Organisation in Animals']==498
assert idx['chapterCounts']['Biology|Principles of Inheritance and Variation']==596
print('PASS Volume 1 XI Test III Q1–Q26: 23 routed scored, 3 held; Q27–Q90 unreviewed')
