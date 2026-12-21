#!/usr/bin/env python3
"""Guard first legacy Living World source audit and withdrawal of unsafe Q11."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
d=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q1-11.json').read_text())
b=json.loads((R/'data'/d['bank_file']).read_text())
assert d['status']=='PARTIAL LEGACY-BANK SOURCE REVIEW / PRODUCTION UNVERIFIED'
assert d['source_pdf']=='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['render_manifest_git_blob']=='46c97608abff58d280d875b4eab86646d0e82791'
assert d['source_question_span']==[1,11] and d['source_pdf_pages']==[2]
assert d['source_page_render_sha256']=={'2':'16f8a6789e3e581d240b8105c890d8dbaa3b54f2822b4be091768d1d0bd67850'}
assert d['printed_key_pdf_page']==17 and d['printed_key_render_sha256']=='8d521466febc1b7264c9d99d3f55f62e7dc06c2aff4ca0376ee02f35a866b138'
keys='dabbccccbcd'
assert d['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,12)}
assert len(b['qs'])==b['meta']['total']==716
assert set(d['numbered_holds'])=={'11'} and d['numbered_holds']['11']['printed_key']=='d'
assert sha(canon(d['numbered_holds']))=='61b47f86eebda8164d5b9b04adf167c83e6c958d67e39a51661d3aa50296dee0'
assert not any(q['id']=='lw11' for q in b['qs'])
cards=[q for q in b['qs'] if q['id'] in {f'lw{n}' for n in range(1,12)}]
assert len(cards)==10 and [q['id'] for q in cards]==[f'lw{n}' for n in range(1,11)]
assert sha(canon(cards))==d['bank_first_batch_sha256']
assert 'Column I' in cards[3]['q'] and 'Column II' in cards[3]['q'] and 'Linnaeus' in cards[3]['q']
for n,(q,row) in enumerate(zip(cards,d['approved']),1):
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==row['printed_question']==n
    assert q['a']==ord(keys[n-1])-96 and row['printed_key']==keys[n-1]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in (*d['source_page_render_sha256'].items(),('17',d['printed_key_render_sha256'])):
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5585
print('PASS legacy Living World Q1–Q11: 10 previously scored cards source-checked, Q4 table restored, Q11 withdrawn; next ledger checked separately')

second=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q12-27.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert second[field]==d[field]
assert second['source_question_span']==[12,27] and second['source_pdf_pages']==[2,3]
assert second['source_page_render_sha256']=={
    '2':'16f8a6789e3e581d240b8105c890d8dbaa3b54f2822b4be091768d1d0bd67850',
    '3':'70a733a133188a8232ed6060cf073d2364b264cb3416a80ef58292f8ce57e55d'}
second_keys='badacdcadbaccabd'
assert second['verified_printed_keys']=={str(n):second_keys[n-12] for n in range(12,28)}
assert set(second['numbered_holds'])=={'13','14','15','19','27'}
assert sha(canon(second['numbered_holds']))=='743a02995a7abe345a46fb77ef1f3042d4c6e9474c173d092638d0fe32536259'
assert all(h['printed_key']==second_keys[int(n)-12] and h['reason'] and h['source_pdf_pages']==[3]
           for n,h in second['numbered_holds'].items())
assert not any(q['id'] in {f'lw{n}' for n in (11,13,14,15,19,27)} for q in b['qs'])
second_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 12<=int(q['id'][2:])<=27]
assert [int(q['id'][2:]) for q in second_cards]==[12,16,17,18,20,21,22,23,24,25,26]
assert sha(canon(second_cards))==second['bank_second_batch_sha256']
assert [row['printed_question'] for row in second['approved']]==[int(q['id'][2:]) for q in second_cards]
for q,row in zip(second_cards,second['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n
    assert q['a']==ord(second_keys[n-12])-96 and row['printed_key']==second_keys[n-12]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
image=R/'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-0003.jpg'
if image.exists():assert sha(image.read_bytes())==second['source_page_render_sha256']['3']
assert sorted([int(q['id'][2:]) for q in cards+second_cards]+[11,13,14,15,19,27])==list(range(1,28))
print('PASS legacy Living World Q1–Q27: 21 retained source-checked, 6 withdrawn/held; Q28–Q164 and Chapters 2–3 unaudited')
