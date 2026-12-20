#!/usr/bin/env python3
"""Pin the Chapter 13 source, printed key, ordered cards and numbered holds."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
name='biology-organisms-and-populations-dr-ali-ex1.json'
bank=json.loads((R/'data'/name).read_text())
a=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q1-22.json').read_text())
source='DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
assert bank['chapter']==a['chapter']=='Organisms and Populations' and bank['subject']=='Biology'
assert bank['sourceId']=='dr-ali' and bank['sourcePdf']==a['source_pdf']==source
assert bank['exerciseLabel']=='Volume 2 · Chapter 13 · source-reviewed (Q1–Q60; 12 holds excluded)'
assert a['status']=='PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_sha256']=='2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert a['source_render_manifest_git_blob_shas']=={'270-272':'49b98ba8879ccf7a79dd4bfa1cbfccf17f090d4a','273-288':'428d608854bc2f4a96dedffa5b2534fcef243220'}
assert a['key_render_manifest_git_blob_sha']=='bed28625b88a77f902e3acee793cce48096ea474'
assert a['source_question_span']==[1,22] and a['source_pdf_pages']==[272,273]
assert a['source_page_render_sha256']=={'272':'2eceb3decb41eb0e0b19505831e4835180b85d138d8eb61fc8e16f2920749c25','273':'539ddf8f9d8a3a324a6c6a501775880f0b269e89530e0f4e5579f102e60fc92f'}
assert a['printed_key_pdf_page']==291 and a['printed_key_render_sha256']=='d1f248c65b3e5a35b15e36fb28cf20f67db8ce14bb48e0474cf0ce45a938a204'
keys='cdcdcdadbaccadacbdaddd'
assert len(keys)==22 and a['verified_printed_keys']==dict(zip(map(str,range(1,23)),keys))
assert a['bank_file']==name and a['figures']=={}
assert list(a['numbered_holds'])==['3','4','18','21'] and all(a['numbered_holds'].values())
qs=[q for q in bank['questions'] if q['no']<=22]
assert [q['no'] for q in qs]==[n for n in range(1,23) if str(n) not in a['numbered_holds']]
assert a['batch_questions_sha256']=='bf52baea9cc489f7c94918331e195b232cddd99541d26a5608f3cc84f1d0c9db'==sha(canon(qs))
assert [r['printed_question'] for r in a['published']]==[q['no'] for q in qs]
for q,row in zip(qs,a['published']):
 n=q['no'];page=272 if n<=11 else 273
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a['source_page_render_sha256'].items():
 directory='270-272' if page=='272' else '273-288'
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-{directory}/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
keyrender=R/'source-pdfs/dr-ali-review/volume-2-review-289-304/pdf-page-0291.jpg'
if keyrender.exists():assert sha(keyrender.read_bytes())==a['printed_key_render_sha256']
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Organisms and Populations']==129
a2=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q23-42.json').read_text())
assert a2['status']==a['status'] and a2['source_pdf']==source and a2['source_sha256']==a['source_sha256']
assert a2['chapter']==bank['chapter'] and a2['bank_file']==name
assert a2['source_render_manifest_git_blob_shas']=={'273-288':'428d608854bc2f4a96dedffa5b2534fcef243220'}
assert a2['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a2['source_question_span']==[23,42] and a2['source_pdf_pages']==[274,275]
assert a2['source_page_render_sha256']=={'274':'04b0d86613c178f033e1852da69bdef356e87bad3217d3ccbea4ec1f94a4575c','275':'1550672bc50a7bfd6831a72803ba9c1d1ea71d5064c0e9339842c10106b04d32'}
assert a2['printed_key_pdf_page']==291 and a2['printed_key_render_sha256']==a['printed_key_render_sha256']
keys2='cdabcdacdddabddcbdbd'
assert len(keys2)==20 and a2['verified_printed_keys']==dict(zip(map(str,range(23,43)),keys2))
assert list(a2['numbered_holds'])==list(map(str,[26,28,30,31,37,39,41])) and all(a2['numbered_holds'].values())
qs2=[q for q in bank['questions'] if 23<=q['no']<=42]
assert [q['no'] for q in qs2]==[n for n in range(23,43) if str(n) not in a2['numbered_holds']]
assert a2['batch_questions_sha256']=='29e62485de20a336beffd91fb53264b45a893583859152161deee55c3da8ceca'==sha(canon(qs2))
assert a2['figures']=={} and [r['printed_question'] for r in a2['published']]==[q['no'] for q in qs2]
for q,row in zip(qs2,a2['published']):
 n=q['no'];page=274 if n<=33 else 275
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys2[n-23])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a2['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a3=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q43-60.json').read_text())
assert a3['status']==a['status'] and a3['source_pdf']==source and a3['source_sha256']==a['source_sha256']
assert a3['chapter']==bank['chapter'] and a3['bank_file']==name
assert a3['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a3['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a3['source_question_span']==[43,60] and a3['source_pdf_pages']==[276,277]
assert a3['source_page_render_sha256']=={'276':'404b7a53c2ffb4a6b4c800388fb7784cfbe0a4e56a55f12f98e2ed4fdfef0c24','277':'2d79948503a93a2acb56cb9bd99912d668b0835af480677b3d907dff35d3c596'}
assert a3['printed_key_pdf_page']==291 and a3['printed_key_render_sha256']==a['printed_key_render_sha256']
keys3='dcbdacccbbadabdaaa'
assert len(keys3)==18 and a3['verified_printed_keys']==dict(zip(map(str,range(43,61)),keys3))
assert list(a3['numbered_holds'])==['53'] and all(a3['numbered_holds'].values())
qs3=[q for q in bank['questions'] if 43<=q['no']<=60]
assert [q['no'] for q in qs3]==[n for n in range(43,61) if str(n) not in a3['numbered_holds']]
assert a3['batch_questions_sha256']=='6e58137aba7c9ec5d1169e0055b5d1ddc66b51aee2b2c575846e04a55a09f19c'==sha(canon(qs3))
assert [r['printed_question'] for r in a3['published']]==[q['no'] for q in qs3]
fig='pdf-figures/biology-organisms-dr-ali-v2-q049-age-pyramids.png'
assert a3['figures']=={fig:{'sha256':'9ee66c159aa22305c734117a5ea4da55ebbc1c50f8219d64b4fce5b2688b792f','source_pdf_page':276,'crop_box_144dpi':[330,2820,2280,3235]}}
assert sha((R/'images'/fig).read_bytes())==a3['figures'][fig]['sha256']
for q,row in zip(qs3,a3['published']):
 n=q['no'];page=276 if n<=49 else 277;pages=[276,277] if n==49 else [page]
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys3[n-43])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==([fig] if n==49 else []) and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a3['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
assert len(bank['questions'])==48 and {q['no'] for q in bank['questions']}|{*map(int,a['numbered_holds']),*map(int,a2['numbered_holds']),*map(int,a3['numbered_holds'])}==set(range(1,61))
print('PASS Dr. Ali Organisms and Populations Q1–Q60: 48 source/key-reviewed cards, 12 numbered holds; later cells unreviewed')
