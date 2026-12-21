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
assert len(b['qs'])==b['meta']['total']==660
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5536
print('PASS legacy Plant Kingdom Q1–Q21: 19 source-checked, 2 numbered holds; next ledger checked separately')

second=json.loads((R/'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q22-43.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
 assert second[field]==d[field]
assert second['source_question_span']==[22,43] and second['source_pdf_pages']==[44,45,46]
assert second['source_page_render_sha256']=={
 '44':'3cce746e47f3f87c158f528f72b38baf102090af2451dba46908c6cb7f5f1f2c',
 '45':'c52a3c73aa9ea1d675c716ea7f633d3cd33ba2ab6ebff98c06ed08ec7842feb8',
 '46':'3fb1c6d4a794cbf63cd499e923a5984b4806b08efc84e847690abcb081763f39'}
keys2='ccadccbbcdbadcdddacbaa'
assert second['verified_printed_keys']=={str(n):keys2[n-22] for n in range(22,44)}
assert set(second['numbered_holds'])=={'29','36','37'}
assert sha(canon(second['numbered_holds']))=='0ef25c3fa90519ba97b93fc4fb5dfee77b3204681114957ec69b5fd5c9f87364'
assert all(h['printed_key']==keys2[int(n)-22] and h['reason'] and h['source_pdf_pages'] for n,h in second['numbered_holds'].items())
assert set(second['cross_page_notes'])=={'36','43'}
assert not any(q['id'] in {'pk29','pk36','pk37'} for q in b['qs'])
second_cards=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit() and 22<=int(q['id'][2:])<=43]
assert len(second_cards)==19 and [int(q['id'][2:]) for q in second_cards]==[n for n in range(22,44) if n not in (29,36,37)]
assert sha(canon(second_cards))==second['bank_batch_sha256']
for q,row in zip(second_cards,second['approved']):
 n=row['printed_question']
 assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
 assert row['pdf_page']==(44 if n<=36 else 45)
 assert q['a']==ord(keys2[n-22])-96 and row['printed_key']==keys2[n-22]
 assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
 assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
 if n==43:
  assert q['needsImage'] is True and q['img']=='diversity-in-the-living-world-dr-ali-ex1-q480.png'
  assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
for pg,digest in second['source_page_render_sha256'].items():
 image=R/f'source-pdfs/dr-ali-review/volume-1-review-34-49/pdf-page-{int(pg):04}.jpg'
 if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards]+[4,12,29,36,37])==list(range(1,44))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5536
print('PASS legacy Plant Kingdom Q1–Q43: 38 source-checked, 5 numbered holds; next ledger checked separately')

third=json.loads((R/'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q44-67.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
 assert third[field]==d[field]
assert third['source_question_span']==[44,67] and third['source_pdf_pages']==[46,47]
assert third['source_page_render_sha256']=={
 '46':'3fb1c6d4a794cbf63cd499e923a5984b4806b08efc84e847690abcb081763f39',
 '47':'6bef61a3defd6624329a35a5b82e141294ce943d8ef50344c6477e4da800927c'}
keys3='dcbccbddabdddabcbabbcaad'
assert third['verified_printed_keys']=={str(n):keys3[n-44] for n in range(44,68)}
assert set(third['numbered_holds'])=={'51','56'}
assert sha(canon(third['numbered_holds']))=='565257f0342810b67d8fc89df9144b4446ba45e3d810be90a3c0690c294355b1'
assert all(h['printed_key']==keys3[int(n)-44] and h['reason'] and h['source_pdf_pages'] for n,h in third['numbered_holds'].items())
assert set(third['cross_page_notes'])=={'54'}
assert not any(q['id'] in {'pk51','pk56'} for q in b['qs'])
third_cards=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit() and 44<=int(q['id'][2:])<=67]
assert len(third_cards)==22 and [int(q['id'][2:]) for q in third_cards]==[n for n in range(44,68) if n not in (51,56)]
assert sha(canon(third_cards))==third['bank_batch_sha256']
for q,row in zip(third_cards,third['approved']):
 n=row['printed_question']
 assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
 assert row['pdf_page']==(46 if n<=54 else 47)
 assert q['a']==ord(keys3[n-44])-96 and row['printed_key']==keys3[n-44]
 assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
 assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in third['source_page_render_sha256'].items():
 image=R/f'source-pdfs/dr-ali-review/volume-1-review-34-49/pdf-page-{int(pg):04}.jpg'
 if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards]+[4,12,29,36,37,51,56])==list(range(1,68))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5536
print('PASS legacy Plant Kingdom Q1–Q67: 60 source-checked, 7 numbered holds; next ledger checked separately')

fourth=json.loads((R/'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q68-90.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
 assert fourth[field]==d[field]
assert fourth['source_question_span']==[68,90] and fourth['source_pdf_pages']==[48,49]
assert fourth['source_page_render_sha256']=={
 '48':'1456b200cd9c852e1e4dcf03fb8e84678fbf93457839db025b9d3e95df4d9c41',
 '49':'de4f0da1eb82d62ae8f92e117e9cfdc047540a157a71f3c2e986f83ef798d386'}
keys4='aabdabdddbbcdcbbdcabddb'
assert fourth['verified_printed_keys']=={str(n):keys4[n-68] for n in range(68,91)}
assert set(fourth['numbered_holds'])=={'68'}
assert sha(canon(fourth['numbered_holds']))=='2db80857e1f409312051727b9853114c835a12deae31195649666fed37a04a5d'
assert fourth['numbered_holds']['68']['printed_key']=='a' and fourth['numbered_holds']['68']['source_pdf_pages']==[48]
assert set(fourth['cross_page_notes'])=={'82'}
assert not any(q['id']=='pk68' for q in b['qs'])
fourth_cards=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit() and 68<=int(q['id'][2:])<=90]
assert len(fourth_cards)==22 and [int(q['id'][2:]) for q in fourth_cards]==list(range(69,91))
assert sha(canon(fourth_cards))==fourth['bank_batch_sha256']
for q,row in zip(fourth_cards,fourth['approved']):
 n=row['printed_question']
 assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
 assert row['pdf_page']==(48 if n<=82 else 49)
 assert q['a']==ord(keys4[n-68])-96 and row['printed_key']==keys4[n-68]
 assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
 assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
 if n==82:
  assert q['needsImage'] is True and q['img']=='diversity-in-the-living-world-dr-ali-ex1-q519.png'
  assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
for pg,digest in fourth['source_page_render_sha256'].items():
 image=R/f'source-pdfs/dr-ali-review/volume-1-review-34-49/pdf-page-{int(pg):04}.jpg'
 if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards]+[4,12,29,36,37,51,56,68])==list(range(1,91))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5536
print('PASS legacy Plant Kingdom Q1–Q90: 82 source-checked, 8 numbered holds; next ledger checked separately')

fifth=json.loads((R/'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q91-118.json').read_text())
for field in ('status','source_pdf','source_sha256','printed_key_render_manifest_git_blob',
              'section','bank_file','printed_key_pdf_page','printed_key_render_sha256'):
 assert fifth[field]==d[field]
assert fifth['render_manifest_git_blob']=='e42c8331d27372d34115830c116e3354b35eb0cf'
assert fifth['source_question_span']==[91,118] and fifth['source_pdf_pages']==[50,51]
assert fifth['source_page_render_sha256']=={
 '50':'3df411794ca3c24517bc893dd30572515a8f1b59d7d50d4ad72f29133eb23ff7',
 '51':'89e55bcbef53e26762b64e67798f68b21823c2539ac86c9eaf83851b3c57a526'}
keys5='dacccbcdbbdadabbcdaccadcdbca'
assert fifth['verified_printed_keys']=={str(n):keys5[n-91] for n in range(91,119)}
assert set(fifth['numbered_holds'])=={'99','101','113'}
assert sha(canon(fifth['numbered_holds']))=='cfa6520c90363889b3034b60a9160f197efe52505781f5cca405e40712413356'
assert all(h['printed_key']==keys5[int(n)-91] and h['reason'] and h['source_pdf_pages'] for n,h in fifth['numbered_holds'].items())
assert set(fifth['transcription_corrections'])=={'102'}
assert not any(q['id'] in {'pk99','pk101','pk113'} for q in b['qs'])
fifth_cards=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit() and 91<=int(q['id'][2:])<=118]
assert len(fifth_cards)==25 and [int(q['id'][2:]) for q in fifth_cards]==[n for n in range(91,119) if n not in (99,101,113)]
assert sha(canon(fifth_cards))==fifth['bank_batch_sha256']
assert 'Column I: A. Psilotopsida' in next(q['q'] for q in fifth_cards if q['id']=='pk102')
for q,row in zip(fifth_cards,fifth['approved']):
 n=row['printed_question']
 assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
 assert row['pdf_page']==(50 if n<=102 else 51)
 assert q['a']==ord(keys5[n-91])-96 and row['printed_key']==keys5[n-91]
 assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
 assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fifth['source_page_render_sha256'].items():
 image=R/f'source-pdfs/dr-ali-review/volume-1-review-50-65/pdf-page-{int(pg):04}.jpg'
 if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards]+[4,12,29,36,37,51,56,68,99,101,113])==list(range(1,119))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5536
print('PASS legacy Plant Kingdom Q1–Q118: 107 source-checked, 11 numbered holds; next ledger checked separately')

sixth=json.loads((R/'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q119-136.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
 assert sixth[field]==fifth[field]
assert sixth['source_question_span']==[119,136] and sixth['source_pdf_pages']==[52]
assert sixth['source_page_render_sha256']=={'52':'0cc3fc2440477278682e9bf4fcd2e8b92dc36364ef5fbf327e55174cf165b601'}
keys6='cbabcdbdcbcaddaaba'
assert sixth['verified_printed_keys']=={str(n):keys6[n-119] for n in range(119,137)}
assert set(sixth['numbered_holds'])=={'127','130','133','135'}
assert sha(canon(sixth['numbered_holds']))=='b0a3621a72bdf5b44c537c569283b435037d9e8ed8d7716ba0c537a213597689'
assert all(h['printed_key']==keys6[int(n)-119] and h['reason'] and h['source_pdf_pages']==[52] for n,h in sixth['numbered_holds'].items())
assert set(sixth['answer_corrections'])=={'126'}
assert not any(q['id'] in {'pk127','pk130','pk133','pk135'} for q in b['qs'])
sixth_cards=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit() and 119<=int(q['id'][2:])<=136]
assert len(sixth_cards)==14 and [int(q['id'][2:]) for q in sixth_cards]==[n for n in range(119,137) if n not in (127,130,133,135)]
assert sha(canon(sixth_cards))==sixth['bank_batch_sha256']
assert next(q for q in sixth_cards if q['id']=='pk126')['a']==4
assert 'not inside an ovary' in next(q for q in sixth_cards if q['id']=='pk126')['s']
for q,row in zip(sixth_cards,sixth['approved']):
 n=row['printed_question']
 assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437 and row['pdf_page']==52
 assert q['a']==ord(keys6[n-119])-96 and row['printed_key']==keys6[n-119]
 assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
 assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
image=R/'source-pdfs/dr-ali-review/volume-1-review-50-65/pdf-page-0052.jpg'
if image.exists():assert sha(image.read_bytes())==sixth['source_page_render_sha256']['52']
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards]+[4,12,29,36,37,51,56,68,99,101,113,127,130,133,135])==list(range(1,137))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5536
print('PASS legacy Plant Kingdom Q1–Q136: 121 source-checked, 15 numbered holds; Q137–Q285 unaudited')
