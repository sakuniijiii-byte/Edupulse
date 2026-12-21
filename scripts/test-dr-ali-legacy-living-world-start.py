#!/usr/bin/env python3
"""Guard bounded legacy Living World source audits and numbered unsafe holds."""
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
assert len(b['qs'])==b['meta']['total']==691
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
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
print('PASS legacy Living World Q1–Q27: 21 retained source-checked, 6 withdrawn/held; next ledger checked separately')

third=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q28-48.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert third[field]==d[field]
assert third['source_question_span']==[28,48] and third['source_pdf_pages']==[4,5]
assert third['source_page_render_sha256']=={
    '4':'2d27b624af20973e1a589ebb12790ae2f5dcd1555eca7ce29bf308995d6f29a8',
    '5':'63565463c812ef628f49a9a2bd1115233cd1d448b89eb9b295647ae39daad59d'}
third_keys='ddbccabacbcddbadcbdaa'
assert third['verified_printed_keys']=={str(n):third_keys[n-28] for n in range(28,49)}
assert set(third['numbered_holds'])=={'33','46'}
assert sha(canon(third['numbered_holds']))=='28ec6d7bd3842621c208181bebc01a3a6c4f349bbd54cd3d453e4f4f4e006cd5'
assert all(h['printed_key']==third_keys[int(n)-28] and h['reason'] and h['source_pdf_pages']==[4 if int(n)<=38 else 5] for n,h in third['numbered_holds'].items())
assert not any(q['id'] in {'lw33','lw46'} for q in b['qs'])
third_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 28<=int(q['id'][2:])<=48]
assert len(third_cards)==19 and [int(q['id'][2:]) for q in third_cards]==[n for n in range(28,49) if n not in (33,46)]
assert sha(canon(third_cards))==third['bank_third_batch_sha256']
assert 'Herbarium' in next(q['q'] for q in third_cards if q['id']=='lw43')
for q,row in zip(third_cards,third['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n
    assert row['pdf_page']==(4 if n<=38 else 5)
    assert q['a']==ord(third_keys[n-28])-96 and row['printed_key']==third_keys[n-28]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in third['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards]+[11,13,14,15,19,27,33,46])==list(range(1,49))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Living World Q1–Q48: 40 retained source-checked, 8 withdrawn/held; next ledger checked separately')

fourth=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q49-73.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert fourth[field]==d[field]
assert fourth['source_question_span']==[49,73] and fourth['source_pdf_pages']==[6,7]
assert fourth['source_page_render_sha256']=={
    '6':'e74a2e546d2054a870e2aa9ee0d321f344220ffa1112c24b5a5074fbf502b8d5',
    '7':'0b63c3e180e74f28fb787e4c8b22fc62862963e6e32fc9d1addde53c9eb60ffa'}
fourth_keys='dcddbdddcdbcddbbacbababca'
assert fourth['verified_printed_keys']=={str(n):fourth_keys[n-49] for n in range(49,74)}
assert set(fourth['numbered_holds'])=={'49','69'}
assert sha(canon(fourth['numbered_holds']))=='a740ec1efc6d68d3f3a567cdf41f3068cdd30898b24d5190a096181605ae0ccf'
assert all(h['printed_key']==fourth_keys[int(n)-49] and h['reason'] and h['source_pdf_pages']==[6 if int(n)<=61 else 7] for n,h in fourth['numbered_holds'].items())
assert not any(q['id'] in {'lw49','lw69'} for q in b['qs'])
fourth_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 49<=int(q['id'][2:])<=73]
assert len(fourth_cards)==23 and [int(q['id'][2:]) for q in fourth_cards]==[n for n in range(49,74) if n not in (49,69)]
assert sha(canon(fourth_cards))==fourth['bank_batch_sha256']
assert 'Monocotyledonae; ii — Poales; Family — iii' in next(q['q'] for q in fourth_cards if q['id']=='lw59')
for q,row in zip(fourth_cards,fourth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n
    assert row['pdf_page']==(6 if n<=61 else 7)
    assert q['a']==ord(fourth_keys[n-49])-96 and row['printed_key']==fourth_keys[n-49]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fourth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards]+[11,13,14,15,19,27,33,46,49,69])==list(range(1,74))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Living World Q1–Q73: 63 retained source-checked, 10 withdrawn/held; next ledger checked separately')

fifth=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q74-93.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert fifth[field]==d[field]
assert fifth['source_question_span']==[74,93] and fifth['source_pdf_pages']==[8,9]
assert fifth['source_page_render_sha256']=={
    '8':'c1d12fdb75b332c542d6bf0dc7b594c7e5ff45b01e090317a8a7bd677449d3eb',
    '9':'e31d01ced811c7883236b118b86589260506d6a25fbcee0261ef3251bef43694'}
fifth_keys='aacccddbaccaccbdacac'
assert fifth['verified_printed_keys']=={str(n):fifth_keys[n-74] for n in range(74,94)}
assert set(fifth['numbered_holds'])=={'78','84','85','86'}
assert sha(canon(fifth['numbered_holds']))=='6b82b08dd687d3e8a124f30312cee28eceac4c1a9fe910d399cefb1b1c74d00a'
assert all(h['printed_key']==fifth_keys[int(n)-74] and h['reason'] and h['source_pdf_pages']==[8 if int(n)<=83 else 9] for n,h in fifth['numbered_holds'].items())
assert not any(q['id'] in {'lw78','lw84','lw85','lw86'} for q in b['qs'])
fifth_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 74<=int(q['id'][2:])<=93]
assert len(fifth_cards)==16 and [int(q['id'][2:]) for q in fifth_cards]==[n for n in range(74,94) if n not in (78,84,85,86)]
assert sha(canon(fifth_cards))==fifth['bank_batch_sha256']
assert 'self perpetuation from generation to generation without DNA duplication' in next(q['o'][2] for q in fifth_cards if q['id']=='lw83')
for q,row in zip(fifth_cards,fifth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n
    assert row['pdf_page']==(8 if n<=83 else 9)
    assert q['a']==ord(fifth_keys[n-74])-96 and row['printed_key']==fifth_keys[n-74]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fifth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards]+[11,13,14,15,19,27,33,46,49,69,78,84,85,86])==list(range(1,94))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Living World Q1–Q93: 79 retained source-checked, 14 withdrawn/held; next ledger checked separately')

sixth=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q94-107.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert sixth[field]==d[field]
assert sixth['source_question_span']==[94,107] and sixth['source_pdf_pages']==[10]
assert sixth['source_page_render_sha256']=={'10':'fdeef6f20d8ad28a2ff96bc8bee0deafb4cdde7eb7b8e8a1ca2e6ab994375163'}
sixth_keys='dddbcabccbcbdc'
assert sixth['verified_printed_keys']=={str(n):sixth_keys[n-94] for n in range(94,108)}
assert set(sixth['numbered_holds'])=={'104'}
assert sha(canon(sixth['numbered_holds']))=='489362d3021fc6171a051cd8f8dd7c83f6a16a5a95a872a055f0b8ea9f63de7e'
assert all(h['printed_key']==sixth_keys[int(n)-94] and h['reason'] and h['source_pdf_pages']==[10] for n,h in sixth['numbered_holds'].items())
assert not any(q['id'] in {'lw104'} for q in b['qs'])
sixth_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 94<=int(q['id'][2:])<=107]
assert len(sixth_cards)==13 and [int(q['id'][2:]) for q in sixth_cards]==[n for n in range(94,108) if n not in (104,)]
assert sha(canon(sixth_cards))==sixth['bank_batch_sha256']
assert '(in italics)' in next(q['o'][3] for q in sixth_cards if q['id']=='lw95')
for q,row in zip(sixth_cards,sixth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n and row['pdf_page']==10
    assert q['a']==ord(sixth_keys[n-94])-96 and row['printed_key']==sixth_keys[n-94]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in sixth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards]+[11,13,14,15,19,27,33,46,49,69,78,84,85,86,104])==list(range(1,108))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Living World Q1–Q107: 92 retained source-checked, 15 withdrawn/held; next ledger checked separately')

seventh=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q108-128.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert seventh[field]==d[field]
assert seventh['source_question_span']==[108,128] and seventh['source_pdf_pages']==[11,12]
assert seventh['source_page_render_sha256']=={
    '11':'9b9dc14b0abbbb0a0427261cd49d03495f2e0edca3863b323ff68f783db3c71d',
    '12':'332acf8f33c2b8adeef8b3155cf0c931c714c8148ea083d58349a78bf0606502'}
seventh_keys='bcdcdcdcbddadcdbaddbd'
assert seventh['verified_printed_keys']=={str(n):seventh_keys[n-108] for n in range(108,129)}
assert set(seventh['numbered_holds'])=={'128'}
assert sha(canon(seventh['numbered_holds']))=='c0bccb4b5d777b2f09fc07349d6624f6001e7587527a07d8c5661233849e21b9'
assert all(h['printed_key']==seventh_keys[int(n)-108] and h['reason'] and h['source_pdf_pages']==[11 if int(n)<=116 else 12] for n,h in seventh['numbered_holds'].items())
assert not any(q['id'] in {'lw128'} for q in b['qs'])
seventh_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 108<=int(q['id'][2:])<=128]
assert len(seventh_cards)==20 and [int(q['id'][2:]) for q in seventh_cards]==[n for n in range(108,129) if n not in (128,)]
assert sha(canon(seventh_cards))==seventh['bank_batch_sha256']
for q,row in zip(seventh_cards,seventh['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n and row['pdf_page']==(11 if n<=116 else 12)
    assert q['a']==ord(seventh_keys[n-108])-96 and row['printed_key']==seventh_keys[n-108]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in seventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards+seventh_cards]+[11,13,14,15,19,27,33,46,49,69,78,84,85,86,104,128])==list(range(1,129))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Living World Q1–Q128: 112 retained source-checked, 16 withdrawn/held; next ledger checked separately')

last=json.loads((R/'review-data/biology-legacy-living-world-dr-ali-v1-q129-164.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert last[field]==d[field]
assert last['source_question_span']==[129,164] and last['source_pdf_pages']==[13,14,15,16]
assert last['source_page_render_sha256']=={
    '13':'677bde5e946416f08f00f879eba454f0bed6af18b67b2148bb429eb2d94cf23d',
    '14':'f96af2ee6d1d47627c2f78760a5a8006075f0eae39cd8883a663e8e6aa1f1735',
    '15':'742140ae657c2c3a5976c1903f0d36512be30d312fadeb07132e7c33df4b3184',
    '16':'f667bb7d75565b36396ebab1e26a6ccc57719e784fe304e74fae17c5f464f1c5'}
last_keys='acadbcddbbcccccadacdcbcbbadccdaababc'
assert last['verified_printed_keys']=={str(n):last_keys[n-129] for n in range(129,165)}
assert set(last['numbered_holds'])=={'142','143','151','158'}
assert sha(canon(last['numbered_holds']))=='e2ee41d90ecf89e5640841c1b1899037af2c768f36f85ba5f7499292271775e5'
def page(n):return 13 if n<=140 else 14 if n<=149 else 15 if n<=158 else 16
assert all(h['printed_key']==last_keys[int(n)-129] and h['reason'] and h['source_pdf_pages']==[page(int(n))] for n,h in last['numbered_holds'].items())
assert not any(q['id'] in {f'lw{n}' for n in (142,143,151,158)} for q in b['qs'])
last_cards=[q for q in b['qs'] if q['id'].startswith('lw') and q['id'][2:].isdigit() and 129<=int(q['id'][2:])<=164]
assert len(last_cards)==32 and [int(q['id'][2:]) for q in last_cards]==[n for n in range(129,165) if n not in (142,143,151,158)]
assert sha(canon(last_cards))==last['bank_batch_sha256']
assert 'Systema Naturae' in next(q['q'] for q in last_cards if q['id']=='lw150')
assert 'Julian Huxley' in next(q['q'] for q in last_cards if q['id']=='lw150')
for q,row in zip(last_cards,last['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'lw{n}' and q['no']==n and row['pdf_page']==page(n)
    assert q['a']==ord(last_keys[n-129])-96 and row['printed_key']==last_keys[n-129]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in last['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-2-17/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
all_cards=cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards+seventh_cards+last_cards
holds=[int(n) for batch in (d,second,third,fourth,fifth,sixth,seventh,last) for n in batch['numbered_holds']]
assert len(all_cards)==144 and len(holds)==20
assert sorted([int(q['id'][2:]) for q in all_cards]+holds)==list(range(1,165))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Living World Q1–Q164: 144 retained source-checked, 20 withdrawn/held; classification Q30–Q273 and Plant Kingdom unaudited')

# The old figureless holds were resolved only after finding and visually comparing
# the already-deployed source crops. Lock their bytes and force the UI to load them.
for batch, n in ((sixth,97),(seventh,116),(last,144)):
    resolution=batch['resolved_previous_holds'][str(n)]
    q=next(q for q in b['qs'] if q['id']==f'lw{n}')
    row=next(row for row in batch['approved'] if row['bank_id']==q['id'])
    assert resolution['previous_hold']['reason'] and resolution['figure_sha256']==row['figure_sha256']
    assert q['needsImage'] is True and q['img']==f'diversity-in-the-living-world-dr-ali-ex1-q{n}.png'
    assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
