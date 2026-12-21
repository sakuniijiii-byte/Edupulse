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
assert len(b['qs'])==b['meta']['total']==686
assert set(d['numbered_holds'])=={'1','15','21'}
assert sha(canon(d['numbered_holds']))=='ba56d48021c6178210fb1553a46773fc3f61d395c53476f368eba4db6db4f26c'
assert all(h['printed_key']==keys[int(n)-1] and h['reason'] and h['source_pdf_pages'] for n,h in d['numbered_holds'].items())
assert d['resolved_previous_holds']['29']['previous_hold']['source_pdf_pages']==[19,20]
assert set(d['cross_page_notes'])=={'12','29'}
assert not any(q['id'] in {'bc1','bc15','bc21'} for q in b['qs'])
cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 1<=int(q['id'][2:])<=29]
assert len(cards)==26 and [int(q['id'][2:]) for q in cards]==[n for n in range(1,30) if n not in (1,15,21)]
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
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q29: 26 source-checked, 3 withdrawn/held; next ledger checked separately')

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
assert sorted([int(q['id'][2:]) for q in cards+second_cards]+[1,15,21])==list(range(1,40))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q39: 36 source-checked, 3 withdrawn/held; next ledger checked separately')

third=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q40-55.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert third[field]==d[field]
assert third['source_question_span']==[40,55] and third['source_pdf_pages']==[21]
assert third['source_page_render_sha256']=={'21':'7df198b150fbb5a29532eab3fdf1ebd89a7b27e3bf50bed2960d61b999c70860'}
third_keys='addaadabaaaccaab'
assert third['verified_printed_keys']=={str(n):third_keys[n-40] for n in range(40,56)}
assert set(third['numbered_holds'])=={'51'}
assert sha(canon(third['numbered_holds']))=='99bcc7910652fbd80eb3ccbaf6df06597bc3a94e2dcd3f933dbe8d243a36a9db'
assert third['numbered_holds']['51']['printed_key']=='c' and third['numbered_holds']['51']['source_pdf_pages']==[21]
assert not any(q['id']=='bc51' for q in b['qs'])
mirror=third['duplicate_scored_source_withdrawn']
assert mirror=={
    'file':'biology-diversity-in-the-living-world-ncertlbl-ex1.json',
    'id':'bc-ex1-q53','no':131,'source':'ncertlbl','stem':'Red tide is caused by –',
    'ordered_choices':['Ceretium','Noctiluca','Gonyaulax','All of these'],
    'previously_scored_option':3,
    'row_sha256':'7008ab15e5364f1fa125bb7d7e7acc95d169ee205aa29427df1cfdd97e34bcf9'}
other=json.loads((R/'data'/mirror['file']).read_text())
assert len(other['questions'])==353
assert not any(q['id']==mirror['id'] for q in other['questions'])

third_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 40<=int(q['id'][2:])<=55]
assert len(third_cards)==15 and [int(q['id'][2:]) for q in third_cards]==[n for n in range(40,56) if n!=51]
assert sha(canon(third_cards))==third['bank_batch_sha256']
for q,row in zip(third_cards,third['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164 and row['pdf_page']==21
    assert q['a']==ord(third_keys[n-40])-96 and row['printed_key']==third_keys[n-40]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards]+[1,15,21,51])==list(range(1,56))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q55: 51 source-checked, 4 numbered holds; next ledger checked separately')

fourth=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q56-68.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert fourth[field]==d[field]
assert fourth['source_question_span']==[56,68] and fourth['source_pdf_pages']==[21,22]
assert fourth['source_page_render_sha256']=={
    '21':'7df198b150fbb5a29532eab3fdf1ebd89a7b27e3bf50bed2960d61b999c70860',
    '22':'8cf59e5c2df000c9c1383097c4f4b07ca0545b34da246c182382ce79605f08b0'}
fourth_keys='aaddaabdcbccc'
assert fourth['verified_printed_keys']=={str(n):fourth_keys[n-56] for n in range(56,69)}
assert set(fourth['numbered_holds'])=={'58','67'}
assert sha(canon(fourth['numbered_holds']))=='90806fe63da885f92f62140cba1b20286f80c63a03c9d429508a2c9a9ba4588c'
assert all(h['printed_key']==fourth_keys[int(n)-56] and h['reason'] and h['source_pdf_pages']==[22] for n,h in fourth['numbered_holds'].items())
assert set(fourth['cross_page_notes'])=={'56'}
assert not any(q['id'] in {'bc58','bc67'} for q in b['qs'])
mirrors=fourth['duplicate_scored_sources_withdrawn']
assert [(row['id'],row['no'],row['previously_scored_option'],row['row_sha256']) for row in mirrors]==[
 ('bc-ex1-q60',138,4,'5020bf64b8920ad0d79afe972a491c344df3fc3680cb2d6b323e675731d09908'),
 ('bc-ex1-q69',147,3,'a4761692001f6c2aa621ed509b4b802a295e322a2b0635df12b6eb7b65c1beb2')]
assert all(row['file']=='biology-diversity-in-the-living-world-ncertlbl-ex1.json' and row['stem'] and len(row['ordered_choices'])==4 for row in mirrors)
assert not any(q['id'] in {'bc-ex1-q60','bc-ex1-q69'} for q in other['questions'])
fourth_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 56<=int(q['id'][2:])<=68]
assert len(fourth_cards)==11 and [int(q['id'][2:]) for q in fourth_cards]==[n for n in range(56,69) if n not in (58,67)]
assert sha(canon(fourth_cards))==fourth['bank_batch_sha256']
for q,row in zip(fourth_cards,fourth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164 and row['pdf_page']==(21 if n==56 else 22)
    assert q['a']==ord(fourth_keys[n-56])-96 and row['printed_key']==fourth_keys[n-56]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards]+[1,15,21,51,58,67])==list(range(1,69))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q68: 62 source-checked, 6 numbered holds; next ledger checked separately')

fifth=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q69-87.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert fifth[field]==d[field]
assert fifth['source_question_span']==[69,87] and fifth['source_pdf_pages']==[22,23]
assert fifth['source_page_render_sha256']=={
    '22':'8cf59e5c2df000c9c1383097c4f4b07ca0545b34da246c182382ce79605f08b0',
    '23':'be1134ff50c0c0d9fd016c825ab91c7022208306c8026cb048fa918bfe7d7942'}
fifth_keys='ddacdccabcdcbdddcab'
assert fifth['verified_printed_keys']=={str(n):fifth_keys[n-69] for n in range(69,88)}
assert set(fifth['numbered_holds'])=={'77','85'}
assert sha(canon(fifth['numbered_holds']))=='9a1e287f2ee45366d2976e86f68d571254c94a417f253f81cd46433f9e7a4cc3'
assert all(h['printed_key']==fifth_keys[int(n)-69] and h['reason'] and h['source_pdf_pages']==[23] for n,h in fifth['numbered_holds'].items())
assert set(fifth['cross_page_notes'])=={'69'}
assert not any(q['id'] in {'bc77','bc85'} for q in b['qs'])
mirrors=fifth['duplicate_scored_sources_withdrawn']
assert [(row['id'],row['no'],row['previously_scored_option'],row['row_sha256']) for row in mirrors]==[
 ('bc-ex1-q79',157,4,'c5a2ea21bc8d47903e351955496ca504fbe52a87923695ee3b5644e91a91aee3'),
 ('bc-ex1-q87',165,3,'e426aab3d60e4878af60b5094f0316ab55d527b184053c51dbfdd0a27ed35d2f')]
assert all(row['file']=='biology-diversity-in-the-living-world-ncertlbl-ex1.json' and row['stem'] and len(row['ordered_choices'])==4 for row in mirrors)
assert not any(q['id'] in {'bc-ex1-q79','bc-ex1-q87'} for q in other['questions'])
fifth_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 69<=int(q['id'][2:])<=87]
assert len(fifth_cards)==17 and [int(q['id'][2:]) for q in fifth_cards]==[n for n in range(69,88) if n not in (77,85)]
assert sha(canon(fifth_cards))==fifth['bank_batch_sha256']
for q,row in zip(fifth_cards,fifth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164 and row['pdf_page']==23
    assert q['a']==ord(fifth_keys[n-69])-96 and row['printed_key']==fifth_keys[n-69]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards]+[1,15,21,51,58,67,77,85])==list(range(1,88))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q87: 79 source-checked, 8 numbered holds; next ledger checked separately')

for n in (5,29):
    resolution=d['resolved_previous_holds'][str(n)]
    q=next(q for q in b['qs'] if q['id']==f'bc{n}')
    row=next(row for row in d['approved'] if row['bank_id']==q['id'])
    assert resolution['previous_hold']['reason'] and resolution['figure_sha256']==row['figure_sha256']
    assert q['needsImage'] is True and q['img']==f'diversity-in-the-living-world-dr-ali-ex1-q{q["no"]}.png'
    assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']

sixth=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q88-110.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert sixth[field]==d[field]
assert sixth['source_question_span']==[88,110] and sixth['source_pdf_pages']==[23,24,25]
assert sixth['source_page_render_sha256']=={
    '23':'be1134ff50c0c0d9fd016c825ab91c7022208306c8026cb048fa918bfe7d7942',
    '24':'1cff78fa9cf33f48fa6d9e4af12cde44e2e15c93e7c9c3adfe3570e8a14c3ae8',
    '25':'8c8721bdcb4948dd5d79d9285ab5729a1144255dc7e6077d6b13719a8db26e46'}
sixth_keys='cdccbddbadcccaacbccbcab'
assert sixth['verified_printed_keys']=={str(n):sixth_keys[n-88] for n in range(88,111)}
assert set(sixth['numbered_holds'])=={'91'}
assert sha(canon(sixth['numbered_holds']))=='14495bdfcf14ce647a2e4448b0e4cc10dfb93f616776ff4e7656e67ebcf6715f'
assert sixth['numbered_holds']['91']['printed_key']=='c' and sixth['numbered_holds']['91']['source_pdf_pages']==[24]
assert set(sixth['cross_page_notes'])=={'88','97'}
assert not any(q['id']=='bc91' for q in b['qs'])
sixth_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 88<=int(q['id'][2:])<=110]
assert len(sixth_cards)==22 and [int(q['id'][2:]) for q in sixth_cards]==[n for n in range(88,111) if n!=91]
assert sha(canon(sixth_cards))==sixth['bank_batch_sha256']
assert 'Phycomycetes' in next(q['q'] for q in sixth_cards if q['id']=='bc96')
assert 'Morels + Truffles' in next(q['o'][2] for q in sixth_cards if q['id']=='bc105')
for q,row in zip(sixth_cards,sixth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164
    assert row['pdf_page']==(23 if n==88 else 24 if n<=97 else 25)
    assert q['a']==ord(sixth_keys[n-88])-96 and row['printed_key']==sixth_keys[n-88]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
q=next(q for q in sixth_cards if q['id']=='bc90')
row=next(row for row in sixth['approved'] if row['bank_id']=='bc90')
assert q['img']=='diversity-in-the-living-world-dr-ali-ex1-q254.png' and q['needsImage'] is True
assert row['figure_sha256']=='18c21008a902a630ef6c25bebc550f24a52ced22018ff2dec93eb969c9ef9a34'
assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards]+[1,15,21,51,58,67,77,85,91])==list(range(1,111))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q110: 101 source-checked, 9 numbered holds; next ledger checked separately')

seventh=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q111-121.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert seventh[field]==d[field]
assert seventh['source_question_span']==[111,121] and seventh['source_pdf_pages']==[26]
assert seventh['source_page_render_sha256']=={'26':'b2e480fbaf4a112d3f7525b65315cb6f9981b40e93170f491c089b4611efd9b8'}
seventh_keys='bbacdadbcdd'
assert seventh['verified_printed_keys']=={str(n):seventh_keys[n-111] for n in range(111,122)}
assert set(seventh['numbered_holds'])=={'112','120'}
assert sha(canon(seventh['numbered_holds']))=='69e5ac18a71a6d9e1ea6b2f3eccf5873f71a90270c1a618f4d2a2fd3d5c91f13'
assert all(h['printed_key']==seventh_keys[int(n)-111] and h['reason'] and h['source_pdf_pages']==[26] for n,h in seventh['numbered_holds'].items())
assert not any(q['id'] in {'bc112','bc120'} for q in b['qs'])
seventh_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 111<=int(q['id'][2:])<=121]
assert len(seventh_cards)==9 and [int(q['id'][2:]) for q in seventh_cards]==[n for n in range(111,122) if n not in (112,120)]
assert sha(canon(seventh_cards))==seventh['bank_batch_sha256']
for q,row in zip(seventh_cards,seventh['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164 and row['pdf_page']==26
    assert q['a']==ord(seventh_keys[n-111])-96 and row['printed_key']==seventh_keys[n-111]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards+seventh_cards]+[1,15,21,51,58,67,77,85,91,112,120])==list(range(1,122))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q121: 110 source-checked, 11 numbered holds; next ledger checked separately')


eighth=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q122-146.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert eighth[field]==d[field]
assert eighth['source_question_span']==[122,146] and eighth['source_pdf_pages']==[26,27,28,29]
assert eighth['source_page_render_sha256']=={
    '26':'b2e480fbaf4a112d3f7525b65315cb6f9981b40e93170f491c089b4611efd9b8',
    '27':'6bdabdbab98ed160aa9ff63a7b00a66cafd9ab2384f72686a75d730490571fcf',
    '28':'d596ec226a15044f8dc4a428a6f43fa5b281ee0100f50f84bca5d32f52ce0887',
    '29':'62756081ac25376cc4c5c489198e807eeb8f56c534b64cdcb5aef2363287ce23'}
assert set(eighth['cross_page_notes'])=={'122','141'}
eighth_keys=''.join('aab cdbdcb bccda dcadd cbdcaa'.split())
assert len(eighth_keys)==25
assert eighth['verified_printed_keys']=={str(n):eighth_keys[n-122] for n in range(122,147)}
assert eighth['numbered_holds']=={}
eighth_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 122<=int(q['id'][2:])<=146]
assert len(eighth_cards)==25 and [int(q['id'][2:]) for q in eighth_cards]==list(range(122,147))
assert sha(canon(eighth_cards))==eighth['bank_batch_sha256']
for q,row in zip(eighth_cards,eighth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164
    assert row['pdf_page']==(26 if n==122 else 27 if n<=141 else 28 if n<=145 else 29)
    assert q['a']==ord(eighth_keys[n-122])-96 and row['printed_key']==eighth_keys[n-122]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    if n in (144,145,146):
        assert q['needsImage'] is True and q['img']==f'diversity-in-the-living-world-dr-ali-ex1-q{q["no"]}.png'
        assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
for pg,digest in eighth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-18-33/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards+seventh_cards+eighth_cards]+[1,15,21,51,58,67,77,85,91,112,120])==list(range(1,147))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q146: 135 source-checked, 11 numbered holds; next ledger checked separately')


ninth=json.loads((R/'review-data/biology-legacy-classification-dr-ali-v1-q147-180.json').read_text())
for field in ('status','source_pdf','source_sha256','render_manifest_git_blob',
              'printed_key_render_manifest_git_blob','section','bank_file',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert ninth[field]==d[field]
assert ninth['source_question_span']==[147,180] and ninth['source_pdf_pages']==[29,30,31]
assert ninth['source_page_render_sha256']=={
    '29':'62756081ac25376cc4c5c489198e807eeb8f56c534b64cdcb5aef2363287ce23',
    '30':'f16459cc12ba98fcc6b25a8ab07f4485435d051dbcd5b17686fe1a1abaae7d45',
    '31':'7f6e577d6669cfccbf53f57dfc68ba93c7dd4d5680fef9203e0df5c065634c0b'}
assert set(ninth['cross_page_notes'])=={'156'}
ninth_keys=''.join(ninth['verified_printed_keys'][str(n)] for n in range(147,181))
assert ninth_keys=='cacaacdadbdcdbbbcbababcbaadcadaaca'
assert set(ninth['numbered_holds'])=={'156','157','164','167','175'}
assert sha(canon(ninth['numbered_holds']))=='9b70aa87d05e10125eb2aabf92b0779bc555c472dc3ade3ab7269e5cd9beb3e0'
assert all(h['printed_key']==ninth_keys[int(n)-147] and h['reason'] and h['source_pdf_pages'] for n,h in ninth['numbered_holds'].items())
assert not any(q['id'] in {'bc156','bc157','bc164','bc167','bc175'} for q in b['qs'])
ninth_cards=[q for q in b['qs'] if q['id'].startswith('bc') and q['id'][2:].isdigit() and 147<=int(q['id'][2:])<=180]
assert len(ninth_cards)==29 and [int(q['id'][2:]) for q in ninth_cards]==[n for n in range(147,181) if n not in (156,157,164,167,175)]
assert sha(canon(ninth_cards))==ninth['bank_batch_sha256']
for q,row in zip(ninth_cards,ninth['approved']):
    n=row['printed_question']
    assert q['id']==row['bank_id']==f'bc{n}' and q['no']==n+164
    assert row['pdf_page']==(29 if n<=156 else 30 if n<=171 else 31)
    assert q['a']==ord(ninth_keys[n-147])-96 and row['printed_key']==ninth_keys[n-147]
    assert len(q['o'])==4 and sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    if n==180:
        assert q['needsImage'] is True and q['img']=='diversity-in-the-living-world-dr-ali-ex1-q344.png'
        assert sha((R/'images'/q['img']).read_bytes())==row['figure_sha256']
for pg,digest in ninth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-18-33/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted([int(q['id'][2:]) for q in cards+second_cards+third_cards+fourth_cards+fifth_cards+sixth_cards+seventh_cards+eighth_cards+ninth_cards]+[1,15,21,51,58,67,77,85,91,112,120,156,157,164,167,175])==list(range(1,181))
assert idx['chapterCounts']['Biology|Diversity in the Living World']==5560
print('PASS legacy Biological Classification Q1–Q180: 164 source-checked, 16 numbered holds; Q181–Q273 and Plant Kingdom unaudited')
