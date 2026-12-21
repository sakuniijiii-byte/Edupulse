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
assert len(b['qs'])==b['meta']['total']==640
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
print('PASS legacy Plant Kingdom Q1–Q136: 121 source-checked, 15 numbered holds; next ledger checked separately')

# Independently rechecked the actual page renders: p.55 begins Q160,
# p.56 begins Q164, p.57 begins Q168 and p.58 begins Q181.
# Earlier Q164–Q180 page pointers were reversed; keep visual boundaries pinned.
review_specs=(
 ('137-159',137,159,'dcdbabcbddccadbadbbacca',{143,144,153},
  {53:'42906d23ad8724d2cc7deafbd08c6e4ad272d9ed256c7fa761640e2b18d917f4',
   54:'04a3f249b34133ab77f3beb6d7baa110626d564c87ec382708ef78f6b8733fff'},
  '80c2c25ec09cf8e11d12847d03396fdd41857c306f47da1e00860d8803ca652c',
  '10f941120abfaabf58b146d49f7c13f1b0fe2674ad87e1c33a505eb33ca40f03',
  {142:'diversity-in-the-living-world-dr-ali-ex1-q579.png'}),
 ('160-187',160,187,'bdadaabaacbabababdabbbdabbdd',{160,186},
  {55:'d2f0f1b72036fc8f01be9804de4ea69822124f9edfb1798ad3fb368d51e6c867',
   56:'5df80fa207fc633eec4405249bb9d708393def7062e16344bfedb0fdd93b7d4b',
   57:'7b63701e14ed9b2dc194446eb0ac7bbac1ba7a6bf24b3c6cfd7ed2f7ab5a6f59',
   58:'f65676d589dc05431d0351a23abc81e48c009cab8585dbc5afb881d6c6475477'},
  '10aa866e2c049c12236c070219697914344add496ef10d56754a5f048a1991e0',
  '11be7cfa833f59d31d8186ee777a18dae12d34c030a5919e5b5ff627c9cae36e',
  {161:'diversity-in-the-living-world-dr-ali-ex1-q598.png',
   164:'diversity-in-the-living-world-dr-ali-ex1-q601.png',
   165:'diversity-in-the-living-world-dr-ali-ex1-q602.png'}),
 ('188-225',188,225,'dbbadcddbcdbcbbcdcdcacdbbcdaddddcdddcb',
  {189,191,193,195,203,218},
  {58:'f65676d589dc05431d0351a23abc81e48c009cab8585dbc5afb881d6c6475477',
   59:'a55c33a325c303e0a16eb91d207eb69ea1c15f3ed82b59df12edf726a5456335',
   60:'4dd8559a6d20f3efda3bf20f096ba5833ff0ab1d078054ee073c08ad7b635974',
   61:'e05c6c50d07b326944f681522262c6ec05771765ec8b2b944d2f4e5954b9e587'},
  '249075ff4cc2cb840fcbab1ee0cb6b78edd6c034adbd7f0f99dd4c58d4d7dc89',
  'c1ba233cfc78dec7a7da0787ea79db728b080910ae05f1c91f8e9c2ed09fa7f4',{}))

def expected_page(n):
 if n<=147:return 53
 if n<=159:return 54
 if n<=163:return 55
 if n<=167:return 56
 if n<=180:return 57
 if n<=191:return 58
 if n<=202:return 59
 if n<=215:return 60
 return 61

all_approved=cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards
all_held={4,12,29,36,37,51,56,68,99,101,113,127,130,133,135}
for slug,first,last,keys,holds,pages,batch_digest,hold_digest,figures in review_specs:
 ledger=json.loads((R/f'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q{slug}.json').read_text())
 for field in ('status','source_pdf','source_sha256','printed_key_render_manifest_git_blob',
               'section','bank_file','printed_key_pdf_page','printed_key_render_sha256'):
  assert ledger[field]==fifth[field],(slug,field)
 assert ledger['render_manifest_git_blob']==fifth['render_manifest_git_blob']
 assert ledger['source_question_span']==[first,last]
 if slug=='160-187':assert 'Seventeen scored Q164–Q180 page pointers corrected' in ledger['page_attribution_recheck']
 assert ledger['source_pdf_pages']==sorted(pages)
 assert ledger['source_page_render_sha256']=={str(n):digest for n,digest in pages.items()}
 assert ledger['verified_printed_keys']=={str(n):keys[n-first] for n in range(first,last+1)}
 assert set(map(int,ledger['numbered_holds']))==holds
 assert sha(canon(ledger['numbered_holds']))==hold_digest
 assert len(ledger['approved'])==last-first+1-len(holds)
 assert [row['printed_question'] for row in ledger['approved']]==[n for n in range(first,last+1) if n not in holds]
 assert all(h['printed_key']==keys[int(n)-first] and h['reason'] and
            h['source_pdf_pages']==[expected_page(int(n))]
            for n,h in ledger['numbered_holds'].items())
 part=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit()
       and first<=int(q['id'][2:])<=last]
 assert [int(q['id'][2:]) for q in part]==[n for n in range(first,last+1) if n not in holds]
 assert sha(canon(part))==ledger['bank_batch_sha256']==batch_digest
 for q,row in zip(part,ledger['approved']):
  n=row['printed_question']
  assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
  assert q['a']==ord(keys[n-first])-96 and row['printed_key']==keys[n-first]
  assert row['pdf_page']==expected_page(n)
  assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
  assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
  if n in figures:
   assert q['needsImage'] is True and q['img']==figures[n]
   assert row['figure_sha256']==sha((R/'images'/q['img']).read_bytes())
  else:assert 'figure_sha256' not in row
 for pg,digest in pages.items():
  image=R/f'source-pdfs/dr-ali-review/volume-1-review-50-65/pdf-page-{pg:04}.jpg'
  if image.exists():assert sha(image.read_bytes())==digest
 all_approved+=part
 all_held|=holds
assert sorted([int(q['id'][2:]) for q in all_approved]+list(all_held))==list(range(1,226))
assert len(all_approved)==199 and len(all_held)==26
assert 'Column I:' in next(q['q'] for q in b['qs'] if q['id']=='pk208')
for n in (162,174,181):
 assert 'Column II:' in next(q['q'] for q in b['qs'] if q['id']==f'pk{n}')
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
print('PASS legacy Plant Kingdom Q1–Q225: 199 source-checked, 26 numbered holds; next ledger checked separately')

# Final Plant Kingdom PDF pp.62–67 (the p.66–67 render manifest is shared
# with the p.68 printed-key render). No cells outside the reviewed span pass.
final_specs=(
 ('226-255',226,255,'bdcbadccabdbcabadbadcbaabdbcda',{230,232,237,238,242},
  {62:'2d84401b8c2656180a9135832286b22a46243fd06e5d0b44f3cafcb697755452',
   63:'2e17bd910e271e8aa2bab2a9251e555ee6713c41ad04c3d50e05d17256cb2741',
   64:'fa81815d5b05ecdcbbd957eec713f77f1e048f928e18d07b5c57d94d8b9611c1'},
  'd927b2230c6626cfefaedf763ddfcd061d4fcddd2405ea6a81a207427c145642',
  'e1cc720f310045578f1337170b9e573ccdba974af4aba749766f77c0b342217d',{}),
 ('256-267',256,267,'dcbbaacbdcaa',set(),
  {65:'8ff625db83709b5347b382b0d8320036b542741feb010a273ab559064a42c81c'},
  '9a778991fcc908823543be2b19599af5c83be7d86380e8f7384016ddbb771160',
  '44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
  {266:'diversity-in-the-living-world-dr-ali-ex1-q703.png'}),
 ('268-285',268,285,'dcaddabcaaadcaabcc',{269,275,281,283},
  {66:'c71430ce503c4edacfce721b71534cc3d7f5379ecb2d71f198834fb47587946b',
   67:'b1b2fe45af2a63a0ee98dbcad26cef45367fc7c930c245f16829c1f7777a8d15'},
  '94c822c8c8e741c8766bd258378d1b97900292071144b35e99258fc548dcf143',
  'ad7e893ef1d8b6491f63b507639e6b6eadbd7f64e54ca223feb2ba201d93d3b8',
  {280:'diversity-in-the-living-world-dr-ali-ex1-q717.png'}))

def final_page(n):
 if n<=233:return 62
 if n<=242:return 63
 if n<=255:return 64
 if n<=267:return 65
 if n<=279:return 66
 return 67

for slug,first,last,keys,holds,pages,batch_digest,hold_digest,figures in final_specs:
 ledger=json.loads((R/f'review-data/biology-legacy-plant-kingdom-dr-ali-v1-q{slug}.json').read_text())
 for field in ('status','source_pdf','source_sha256','printed_key_render_manifest_git_blob',
               'section','bank_file','printed_key_pdf_page','printed_key_render_sha256'):
  assert ledger[field]==fifth[field],(slug,field)
 assert ledger['render_manifest_git_blob']==('e42c8331d27372d34115830c116e3354b35eb0cf'
                                              if last<=267 else 'f92cc90952dcc3d46e45dd3508f00c3aae56a621')
 assert ledger['source_question_span']==[first,last]
 if slug=='160-187':assert 'Seventeen scored Q164–Q180 page pointers corrected' in ledger['page_attribution_recheck']
 assert ledger['source_pdf_pages']==sorted(pages)
 assert ledger['source_page_render_sha256']=={str(n):digest for n,digest in pages.items()}
 assert len(keys)==last-first+1
 assert ledger['verified_printed_keys']=={str(n):keys[n-first] for n in range(first,last+1)}
 assert set(map(int,ledger['numbered_holds']))==holds
 assert sha(canon(ledger['numbered_holds']))==hold_digest
 assert [row['printed_question'] for row in ledger['approved']]==[n for n in range(first,last+1) if n not in holds]
 assert all(h['printed_key']==keys[int(n)-first] and h['reason'] and
            h['source_pdf_pages']==[final_page(int(n))]
            for n,h in ledger['numbered_holds'].items())
 part=[q for q in b['qs'] if q['id'].startswith('pk') and q['id'][2:].isdigit()
       and first<=int(q['id'][2:])<=last]
 assert [int(q['id'][2:]) for q in part]==[n for n in range(first,last+1) if n not in holds]
 assert sha(canon(part))==ledger['bank_batch_sha256']==batch_digest
 for q,row in zip(part,ledger['approved']):
  n=row['printed_question']
  assert q['id']==row['bank_id']==f'pk{n}' and q['no']==n+437
  assert q['a']==ord(keys[n-first])-96 and row['printed_key']==keys[n-first]
  assert row['pdf_page']==final_page(n)
  assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
  assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
  if n in figures:
   assert q['needsImage'] is True and q['type']=='diagram' and q['img']==figures[n]
   assert row['figure_sha256']==sha((R/'images'/q['img']).read_bytes())
  else:assert 'figure_sha256' not in row
 for pg,digest in pages.items():
  folder='volume-1-review-50-65' if pg<=65 else 'volume-1-review-66-68'
  image=R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{pg:04}.jpg'
  if image.exists():assert sha(image.read_bytes())==digest
 all_approved+=part
 all_held|=holds
assert sorted([int(q['id'][2:]) for q in all_approved]+list(all_held))==list(range(1,286))
assert len(all_approved)==250 and len(all_held)==35
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5519
image=R/'source-pdfs/dr-ali-review/volume-1-review-66-68/pdf-page-0068.jpg'
if image.exists():assert sha(image.read_bytes())==fifth['printed_key_render_sha256']
print('PASS legacy Plant Kingdom Q1–Q285: 250 source-checked, 35 numbered holds; chapter completely dispositioned, production unverified')
