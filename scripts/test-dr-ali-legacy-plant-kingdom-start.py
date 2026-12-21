#!/usr/bin/env python3
"""Guard bounded legacy Plant Kingdom source/key, figures and unscored holds."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
d=json.loads((R/'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q1-21.json').read_text())
b=json.loads((R/'data'/d['bank_file']).read_text())
assert d['status']=='PARTIAL LEGACY-BANK SOURCE REVIEW / PRODUCTION UNVERIFIED'
assert d['source_pdf']=='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['render_manifest_git_blob']=='775a9da8f8591120df157acc5b25bc4cc5f51007'
assert d['printed_key_render_manifest_git_blob']=='f92cc90952dcc3d46e45dd3508f00c3aae56a621'
assert d['section']=='Plant Kingdom (legacy Diversity bank)'
assert d['source_question_span']==[1,21] and d['source_pdf_pages']==[42,43]
assert d['source_page_render_sha256']=={
 '42':'539586b7a4fa3836aad721c01bcf08994fe57c9740699ff2faf50cbc2bcbac00',
 '43':'5b150e4df555145511b8625e25791a0a56caed5350b22ee214e2967b66f2ef62'}
assert d['printed_key_pdf_page']==68 and d['printed_key_render_sha256']=='c6bb8aa4874121373973da6d4366db29449286fd0d2fbfcb5f2447d340c7f1e8'
keys='aacdbbdccdacacadcdcdb'
assert d['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,22)}
assert len(b['qs'])==b['meta']['total']==673
assert set(d['numbered_holds'])=={'4','12'}
assert sha(canon(d['numbered_holds']))=='0853562b5219151514f7121332dfcba4518f06f30296cf2092035cc29371ebbd'
assert all(h['printed_key']==keys[int(n)-1] and h['reason'] and h['source_pdf_pages'] for n,h in d['numbered_holds'].items())
assert set(d['transcription_corrections'])=={'11','13'}
assert not any(q['id'] in {'pk4','pk12'} for q in b['qs'])
cards=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit() and 1<=int(q['id'][2:])<=21]
assert len(cards)==19 and [int(q['id'][2:]) for q in cards]==[n for n in range(1,22) if n not in (4,12)]
assert sha(canon(cards))==d['bank_batch_sha256']
for q,row in zip(cards,d['approved']):
 n=row['printed_question']
 assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
 assert row['pdf_page']==(42 if n<=10 else 43)
 assert q['a']==ord(keys[n-1])-96 and row['printed_key']==keys[n-1]
 assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
 assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
 if n==1:
  assert q['needsImage'] is True and q['img']=='diversity-in-the-living-world-dr-ali-ex1-q438.png'
  assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
for n in (11,13):assert 'Column I:' in next(q['q'] for q in cards if q['id']==f'pk{n}')
for pg,digest in d['source_page_render_sha256'].items():
 image=R/f'source-pdfs/dr-ali-review/volume-1-review-34-49/pdf-page-{int(pg):04}.jpg'
 if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-66-68/pdf-page-0068.jpg'
if image.exists():assert sha(image.read_bytes())==d['printed_key_render_sha256']
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5549
print('PASS legacy Plant Kingdom Q1–Q21: 19 source-checked, 2 numbered holds; Q22–Q285 unaudited')
