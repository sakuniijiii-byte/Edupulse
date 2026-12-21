#!/usr/bin/env python3
"""Guard bounded Biological Classification source/key audit and unscored holds."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
d=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q1-29.json').read_text())
b=json.loads((R/'data'/d['bank_file']).read_text())
assert d['status']=='PARTIAL LEGACY-BANK SOURCE REVIEW / PRODUCTION UNVERIFIED'
assert d['source_pdf']=='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['render_manifest_git_blob']=='4a2da4d7fdd5b1f3783889ba0b9120f309ce4918'
assert d['printed_key_render_manifest_git_blob']=='775a9da8f8591120df157acc5b25bc4cc5f51007'
assert d['source_question_span']==[1,29] and d['source_pdf_pages']==[18,19,20]
assert d['source_page_render_sha256']=={
    '18':'46e214ef4f156aab08abd02387e03da5ac9b3bfbbffe3116b904d7690490a301',
    '19':'39d05b02f81cfdbb8065422efc01abcc1b04e600104e9dba050693729adfd1d9',
    '20':'d083433c23dc39a27ade829657c9778568ae56093d8d5324945116e656ba97b2'}
assert d['printed_key_pdf_page']==41 and d['printed_key_render_sha256']=='b1376a592527a811fd3f920dc985ab52cfbf62bc5ef714d7968298af4f7ccbac'
keys='adcbadccdbccbcaddabcbaacdaacb'
assert d['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,30)}
assert len(b['qs'])==b['meta']['total']==694
assert set(d['numbered_holds'])=={'1','5','15','21','29'}
assert sha(canon(d['numbered_holds']))=='cff1a60271a4b9a41c1985176cfdcb2098ea568b2b81b5992992adf084a5132e'
assert all(h['printed_key']==keys[int(n)-1] and h['reason'] and h['source_pdf_pages'] for n,h in d['numbered_holds'].items())
assert d['numbered_holds']['29']['source_pdf_pages']==[19,20]
assert set(d['cross_page_notes'])=={'12','29'}
assert not any(q['id'] in {'bc1','bc5','bc15','bc21','bc29'} for q in b['qs'])
cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 1<=int(q['id'][2:])<=29]
assert len(cards)==24 and [int(q['id'][2:]) for q in cards]==[n for n in range(1,30) if n not in (1,5,15,21,29)]
assert sha(canon(cards))==d['bank_batch_sha256']
for q,row in zip(cards,d['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164
    assert row['pdf_page']==(18 if n<=12 else 19)
    assert q['a']==ord(keys[n-1])-96 and row['printed_key']==keys[n-1]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in d['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-18-33/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-34-49/pdf-page-0041.jpg'
if image.exists():assert sha(image.read_bytes())==d['printed_key_render_sha256']
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5563
print('PASS legacy Biological Classification Q1–Q29: 24 source-checked, 5 withdrawn/held; next ledger checked separately')

second=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q30-39.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert second[field]==d[field]
assert second['source_question_span']==[30,39] and second['source_pdf_pages']==[20]
assert second['source_page_render_sha256']=={'20':'d083433c23dc39a27ade829657c9778568ae56093d8d5324945116e656ba97b2'}
second_keys='cbbcadaddd'
assert second['verified_printed_keys']=={str(n):second_keys[n-30] for n in range(30,40)}
assert second['numbered_holds']=={}
second_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 30<=int(q['id'][2:])<=39]
assert len(second_cards)==10 and [int(q['id'][2:]) for q in second_cards]==list(range(30,40))
assert sha(canon(second_cards))==second['bank_batch_sha256']
for q,row in zip(second_cards,second['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164 and row['pdf_page']==20
    assert q['a']==ord(second_keys[n-30])-96 and row['printed_key']==second_keys[n-30]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([int(q['id'][2:]) for q in cards+second_cards]+[1,5,15,21,29])==list(range(1,40))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5563
print('PASS legacy Biological Classification Q1–Q39: 34 source-checked, 5 withdrawn/held; Q40–Q273 and Plant Kingdom unaudited')
