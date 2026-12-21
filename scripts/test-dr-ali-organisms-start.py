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
assert bank['exerciseLabel']=='Volume 2 · Chapter 13 · source-reviewed (Q1–Q190; 55 holds excluded)'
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
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Organisms and Populations']==217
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
a4=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q61-72.json').read_text())
assert a4['status']==a['status'] and a4['source_pdf']==source and a4['source_sha256']==a['source_sha256']
assert a4['chapter']==bank['chapter'] and a4['bank_file']==name
assert a4['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a4['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a4['source_question_span']==[61,72] and a4['source_pdf_pages']==[278,279]
assert a4['source_page_render_sha256']=={'278':'4219b2d106ad3d88e55d88555a52c92de3ddb8762e59ef34f94bea0d8a913429','279':'4b3d97f6c5a5ad0bf03b64c3c0bd9d35a3d20d2b3254f8d76a894b4eb490b4c5'}
assert a4['printed_key_pdf_page']==291 and a4['printed_key_render_sha256']==a['printed_key_render_sha256']
keys4='acddbddbadcc'
assert len(keys4)==12 and a4['verified_printed_keys']==dict(zip(map(str,range(61,73)),keys4))
assert list(a4['numbered_holds'])==['61','64','70'] and all(a4['numbered_holds'].values())
qs4=[q for q in bank['questions'] if 61<=q['no']<=72]
assert [q['no'] for q in qs4]==[n for n in range(61,73) if str(n) not in a4['numbered_holds']]
assert a4['batch_questions_sha256']=='44c59a225089355bd6e64205997ebdb2dcc341e676e4eb8e1613a35a84f965ba'==sha(canon(qs4))
assert [r['printed_question'] for r in a4['published']]==[q['no'] for q in qs4]
fig4='pdf-figures/biology-organisms-dr-ali-v2-q072-population-flows.png'
assert a4['figures']=={fig4:{'sha256':'285c2b6d675543feba4c7c9ff3d41cedd37b2cab47dbb10df47a41ea58e523ff','source_pdf_page':278,'crop_box_144dpi':[325,2560,2260,3230]}}
assert sha((R/'images'/fig4).read_bytes())==a4['figures'][fig4]['sha256']
for q,row in zip(qs4,a4['published']):
 n=q['no'];pages=[278,279] if n==72 else [278]
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys4[n-61])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==278 and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==([fig4] if n==72 else []) and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a4['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a5=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q73-92.json').read_text())
assert a5['status']==a['status'] and a5['source_pdf']==source and a5['source_sha256']==a['source_sha256']
assert a5['chapter']==bank['chapter'] and a5['bank_file']==name
assert a5['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a5['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a5['source_question_span']==[73,92] and a5['source_pdf_pages']==[279,280]
assert a5['source_page_render_sha256']=={'279':'4b3d97f6c5a5ad0bf03b64c3c0bd9d35a3d20d2b3254f8d76a894b4eb490b4c5','280':'74ee5a32fa2e30751d4d9c7221b5d23a3b841bc6cee8b21ad0875c1263e4b026'}
assert a5['printed_key_pdf_page']==291 and a5['printed_key_render_sha256']==a['printed_key_render_sha256']
keys5='dabadaccddcdaacacdad'
assert len(keys5)==20 and a5['verified_printed_keys']==dict(zip(map(str,range(73,93)),keys5))
assert list(a5['numbered_holds'])==['73','76'] and all(a5['numbered_holds'].values())
qs5=[q for q in bank['questions'] if 73<=q['no']<=92]
assert [q['no'] for q in qs5]==[n for n in range(73,93) if str(n) not in a5['numbered_holds']]
assert a5['batch_questions_sha256']=='c0115cb30c8599903e7ec29025737187b10654a1e678a8bd482f99e1768a683d'==sha(canon(qs5))
assert a5['figures']=={} and [r['printed_question'] for r in a5['published']]==[q['no'] for q in qs5]
for q,row in zip(qs5,a5['published']):
 n=q['no'];page=279 if n<=79 else 280
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys5[n-73])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a5['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a6=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q93-104.json').read_text())
assert a6['status']==a['status'] and a6['source_pdf']==source and a6['source_sha256']==a['source_sha256']
assert a6['chapter']==bank['chapter'] and a6['bank_file']==name
assert a6['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a6['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a6['source_question_span']==[93,104] and a6['source_pdf_pages']==[281,282]
assert a6['source_page_render_sha256']=={'281':'15f0a646ee879c3ea7dedc77874781fb2928544bedd5becf6273d27f5c6f0cc6','282':'6ad652f758f4119fd72cc3e2820949f6bf43b2e859f9cd9c978da06697a65700'}
assert a6['printed_key_pdf_page']==291 and a6['printed_key_render_sha256']==a['printed_key_render_sha256']
keys6='addddbaaabca'
assert len(keys6)==12 and a6['verified_printed_keys']==dict(zip(map(str,range(93,105)),keys6))
assert list(a6['numbered_holds'])==list(map(str,[93,95,97,98,99])) and all(a6['numbered_holds'].values())
qs6=[q for q in bank['questions'] if 93<=q['no']<=104]
assert [q['no'] for q in qs6]==[n for n in range(93,105) if str(n) not in a6['numbered_holds']]
assert a6['batch_questions_sha256']=='c926a8c92ec90f0f1d3d5b9895106f9eccac9464947aec9cca5275724b4c9f3b'==sha(canon(qs6))
assert a6['figures']=={} and [r['printed_question'] for r in a6['published']]==[q['no'] for q in qs6]
for q,row in zip(qs6,a6['published']):
 n=q['no'];page=281 if n<=98 else 282
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys6[n-93])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a6['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a7=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q105-127.json').read_text())
assert a7['status']==a['status'] and a7['source_pdf']==source and a7['source_sha256']==a['source_sha256']
assert a7['chapter']==bank['chapter'] and a7['bank_file']==name
assert a7['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a7['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a7['source_question_span']==[105,127] and a7['source_pdf_pages']==[283,284]
assert a7['source_page_render_sha256']=={'283':'1a5bb561631e101fabf902fab046eb526d80815757a955bfabb279279643e097','284':'e85a47a6c05e41be18d5f89d77222c78b9bb069e0344364663034a6ae77cbf9e'}
assert a7['printed_key_pdf_page']==291 and a7['printed_key_render_sha256']==a['printed_key_render_sha256']
keys7='dccbbddcbadbacbbccddbab'
assert len(keys7)==23 and a7['verified_printed_keys']==dict(zip(map(str,range(105,128)),keys7))
assert list(a7['numbered_holds'])==list(map(str,[106,107,108,111,112,114,124,125])) and all(a7['numbered_holds'].values())
qs7=[q for q in bank['questions'] if 105<=q['no']<=127]
assert [q['no'] for q in qs7]==[n for n in range(105,128) if str(n) not in a7['numbered_holds']]
assert a7['batch_questions_sha256']=='4840bc14cd00790bc3c7e942781fb4d58b6631b58009204fe7eb581741e450fb'==sha(canon(qs7))
assert a7['figures']=={} and [r['printed_question'] for r in a7['published']]==[q['no'] for q in qs7]
for q,row in zip(qs7,a7['published']):
 n=q['no'];page=283 if n<=115 else 284
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys7[n-105])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a7['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a8=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q128-143.json').read_text())
assert a8['status']==a['status'] and a8['source_pdf']==source and a8['source_sha256']==a['source_sha256']
assert a8['chapter']==bank['chapter'] and a8['bank_file']==name
assert a8['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a8['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a8['source_question_span']==[128,143] and a8['source_pdf_pages']==[285,286]
assert a8['source_page_render_sha256']=={'285':'c8ecd5af97f7c81a1968b99e14c98ed18d8164b8c7cbeef28bec95b7768eca6f','286':'d158bc901cdf8a8b6ad007ff3af8a605d3d090576f6713eea1de936471b7ef25'}
assert a8['printed_key_pdf_page']==291 and a8['printed_key_render_sha256']==a['printed_key_render_sha256']
keys8='babcbcbbbabddcca'
assert len(keys8)==16 and a8['verified_printed_keys']==dict(zip(map(str,range(128,144)),keys8))
assert list(a8['numbered_holds'])==list(map(str,[129,131,134,135,139,140,142])) and all(a8['numbered_holds'].values())
qs8=[q for q in bank['questions'] if 128<=q['no']<=143]
assert [q['no'] for q in qs8]==[n for n in range(128,144) if str(n) not in a8['numbered_holds']]
assert a8['batch_questions_sha256']=='0bba0260f02b53bbe2d660b08b5350d5fc13239bbb37fc586c55477b7a942fb8'==sha(canon(qs8))
assert [r['printed_question'] for r in a8['published']]==[q['no'] for q in qs8]
fig8='pdf-figures/biology-organisms-dr-ali-v2-q128-interactions-table.png'
assert a8['figures']=={fig8:{'sha256':'872f6ea70fae7f06b71199c9cc7dbfbddd82a929bb646cc83ab1a399a3dc9138','source_pdf_page':285,'crop_box_144dpi':[650,315,2150,775]}}
assert sha((R/'images'/fig8).read_bytes())==a8['figures'][fig8]['sha256']
for q,row in zip(qs8,a8['published']):
 n=q['no'];page=285 if n<=136 else 286
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys8[n-128])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==([fig8] if n==128 else []) and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a8['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a9=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q144-165.json').read_text())
assert a9['status']==a['status'] and a9['source_pdf']==source and a9['source_sha256']==a['source_sha256']
assert a9['chapter']==bank['chapter'] and a9['bank_file']==name
assert a9['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a9['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a9['source_question_span']==[144,165] and a9['source_pdf_pages']==[287,288]
assert a9['source_page_render_sha256']=={'287':'41cf27fbe2f53b4128f7ec8184ec7c0792129fe73c1ec10d167e9b108e4ea3d8','288':'40fdae4670ff5576b84289a9ead960dccec3fb07722d2d4c8519b10635e37891'}
assert a9['printed_key_pdf_page']==291 and a9['printed_key_render_sha256']==a['printed_key_render_sha256']
keys9='bdcbdbcbcbbddaddcbdcda'
assert len(keys9)==22 and a9['verified_printed_keys']==dict(zip(map(str,range(144,166)),keys9))
assert list(a9['numbered_holds'])==list(map(str,[145,146,148,156,159,163,164])) and all(a9['numbered_holds'].values())
qs9=[q for q in bank['questions'] if 144<=q['no']<=165]
assert [q['no'] for q in qs9]==[n for n in range(144,166) if str(n) not in a9['numbered_holds']]
assert a9['batch_questions_sha256']=='4a97bd7dd4222110ad1dfa5b81359925a61a7d720be4b42328cbd481c24ab816'==sha(canon(qs9))
assert a9['figures']=={} and [r['printed_question'] for r in a9['published']]==[q['no'] for q in qs9]
for q,row in zip(qs9,a9['published']):
 n=q['no'];page=287 if n<=155 else 288
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys9[n-144])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a9['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-273-288/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a10=json.loads((R/'review-data/biology-organisms-dr-ali-v2-q166-190.json').read_text())
assert a10['status']==a['status'] and a10['source_pdf']==source and a10['source_sha256']==a['source_sha256']
assert a10['chapter']==bank['chapter'] and a10['bank_file']==name
assert a10['source_render_manifest_git_blob_shas']=={'289-304':'bed28625b88a77f902e3acee793cce48096ea474'}
assert a10['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a10['source_question_span']==[166,190] and a10['source_pdf_pages']==[289,290,291]
assert a10['source_page_render_sha256']=={'289':'f004f2b86b7ebd95eb81599bef827f519bf13007f696bbb0a31333995194a63a','290':'81c61dfdc63009fa8a0ed2f500f661dae7ab5d36f54f7690f6100c52b6a1f13d','291':'d1f248c65b3e5a35b15e36fb28cf20f67db8ce14bb48e0474cf0ce45a938a204'}
assert a10['printed_key_pdf_page']==291 and a10['printed_key_render_sha256']==a['printed_key_render_sha256']
keys10='dbddbcadcadaddbdcdaaaaccb'
assert len(keys10)==25 and a10['verified_printed_keys']==dict(zip(map(str,range(166,191)),keys10))
assert list(a10['numbered_holds'])==list(map(str,[166,167,168,170,176,177,180,181,185,186,190])) and all(a10['numbered_holds'].values())
qs10=[q for q in bank['questions'] if 166<=q['no']<=190]
assert [q['no'] for q in qs10]==[n for n in range(166,191) if str(n) not in a10['numbered_holds']]
assert a10['batch_questions_sha256']=='9dc3ad259cb0a88482b9acb0a0d804fb0b5aa4eeb4f7b7141b0709330cd45255'==sha(canon(qs10))
assert [r['printed_question'] for r in a10['published']]==[q['no'] for q in qs10]
figprefix='pdf-figures/biology-organisms-dr-ali-v2-'
figures={169:('q169-rates-table.png','bed61c53e4854fdfeca2748216d361d710a40c6a09f1d24c8125e71d7953fcb8',289,[325,1280,1640,1695]),171:('q171-biome-graph.png','00ee18fafdcafdf0e3a04733a309fd5b4965aab7b8a2f0e6eeca9384f803f44a',289,[740,2190,1980,3140]),175:('q175-respiration-curves.png','07adb27398550c9be49ec8c5be379d213b20de273d7559d78d18d7ebe3a8df2e',290,[330,945,2100,1980]),178:('q178-age-pyramid.png','33ddf9a52f8cdc87a09660f1daf484e6498db3785d0092a78a5a4f9621be76d0',290,[1000,2700,1820,3060])}
assert a10['figures']=={figprefix+name:{'sha256':digest,'source_pdf_page':page,'crop_box_144dpi':box} for name,digest,page,box in figures.values()}
for name,digest,page,box in figures.values(): assert sha((R/'images'/(figprefix+name)).read_bytes())==digest
for q,row in zip(qs10,a10['published']):
 n=q['no'];page=289 if n<=171 else 290 if n<=179 else 291
 assert q['id']==q['qKey']==row['id']==f'organisms-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys10[n-166])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==([figprefix+figures[n][0]] if n in figures else []) and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a10['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-289-304/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
assert len(bank['questions'])==135 and {q['no'] for q in bank['questions']}|{*map(int,a['numbered_holds']),*map(int,a2['numbered_holds']),*map(int,a3['numbered_holds']),*map(int,a4['numbered_holds']),*map(int,a5['numbered_holds']),*map(int,a6['numbered_holds']),*map(int,a7['numbered_holds']),*map(int,a8['numbered_holds']),*map(int,a9['numbered_holds']),*map(int,a10['numbered_holds'])}==set(range(1,191))
print('PASS Dr. Ali Organisms and Populations Q1–Q190: 135 source/key-reviewed cards, 55 numbered holds; complete chapter numbering')
