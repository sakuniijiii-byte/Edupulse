#!/usr/bin/env python3
"""Check source-reviewed Dr. Ali Volume 2 chapter 2 cells; never certify the rest."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda o: json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
bank_name = 'biology-sexual-reproduction-in-flowering-plants-dr-ali-ex1.json'
audit = json.loads((ROOT / 'review-data/biology-sexual-reproduction-dr-ali-v2-q1-6.json').read_text())
bank = json.loads((ROOT / 'data' / bank_name).read_text())
assert audit['source_pdf'] == bank['sourcePdf'] == source
assert audit['source_sha256'] == '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert audit['source_render_manifest_git_blob_sha'] == 'd6d6a0304b43b477a4356786ba00d93e1da567b8'
assert audit['key_render_manifest_git_blob_sha'] == 'a75c0d7f7b8c1a469c76e3cf970841770e718dc6'
assert audit['chapter'] == bank['chapter'] == 'Sexual Reproduction in Flowering Plants'
assert audit['bank_file'] == bank_name and audit['source_question_span'] == [1, 6]
assert audit['source_pdf_page'] == 9 and audit['printed_key_pdf_page'] == 31
assert audit['verified_printed_keys'] == dict(zip(map(str, range(1,7)), 'aacddc'))
assert audit['numbered_holds'] == {} and len(audit['published']) == 6
qs = bank['questions']
assert [q['no'] for q in qs] == [n for n in range(1,187) if n not in (21,25,48,55,61,65,69,75,76,78,92,96,97,108,114,123,127,134,138,141,152,156,160,165,168,173,174,176)]
assert sha(canon(qs[:6])) == audit['batch_questions_sha256']
assert bank['sourceId'] == 'dr-ali' and bank['subject'] == 'Biology' and bank['exercise'] == 'ex1'
for q, row in zip(qs[:6], audit['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question'] == n and q['a'] == row['printed_key'] == ord('aacddc'[n-1])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 9
    assert q['sourcePages'] == [9] and len(q['o']) == 4 and all(q['o'])
    assert q['optionImages'] == [[], [], [], []]
    assert q['img'] == ([audit['figure']['ref']] if n == 4 else [])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
second = json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q7-12.json').read_text())
assert second['source_pdf'] == source and second['source_sha256'] == audit['source_sha256']
assert second['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert second['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert second['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert second['chapter'] == bank['chapter'] and second['bank_file'] == bank_name
assert second['source_question_span'] == [7,12] and second['source_pdf_page'] == 10
assert second['verified_printed_keys'] == dict(zip(map(str,range(7,13)),'cabbdc'))
assert second['numbered_holds'] == {} and len(second['published']) == 6
assert sha(canon(qs[6:12])) == second['batch_questions_sha256']
for q,row in zip(qs[6:12],second['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('cabbdc'[n-7])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==10
    assert q['sourcePages']==[10] and len(q['o'])==4 and all(q['o'])
    assert q['optionImages']==[[],[],[],[]]
    assert q['img']==([second['figures'][str(n)]['ref']] if n in (7,8) else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((7,[850,270,1590,830]),(8,[980,1005,1940,1430])):
    f=second['figures'][str(n)]
    assert f['source_page']==10 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
third = json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q13-19.json').read_text())
assert third['source_pdf']==source and third['source_sha256']==audit['source_sha256']
assert third['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert third['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert third['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert third['chapter']==bank['chapter'] and third['bank_file']==bank_name
assert third['source_question_span']==[13,19] and third['source_pdf_page']==11
assert third['preceding_page']==10 and third['preceding_page_render_sha256']==second['source_page_render_sha256']
assert third['verified_printed_keys']==dict(zip(map(str,range(13,20)),'baababc'))
assert third['numbered_holds']=={} and len(third['published'])==7
assert sha(canon(qs[12:19]))==third['batch_questions_sha256']
for q,row in zip(qs[12:19],third['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('baababc'[n-13])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']
    assert q['sourcePages']==row['pdf_pages']==([10,11] if n==13 else [11])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([third['figures'][str(n)]['ref']] if n in (16,19) else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((16,[875,630,1320,1180]),(19,[225,2120,2090,2540])):
    f=third['figures'][str(n)]
    assert f['source_page']==11 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
fourth = json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q20-27.json').read_text())
assert fourth['source_pdf']==source and fourth['source_sha256']==audit['source_sha256']
assert fourth['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert fourth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert fourth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fourth['chapter']==bank['chapter'] and fourth['bank_file']==bank_name
assert fourth['source_question_span']==[20,27] and fourth['source_pdf_page']==12
assert fourth['preceding_page']==11 and fourth['preceding_page_render_sha256']==third['source_page_render_sha256']
assert fourth['verified_printed_keys']==dict(zip(map(str,range(20,28)),'bbddcbcc'))
assert sorted(map(int,fourth['numbered_holds']))==[21,25] and all(fourth['numbered_holds'].values())
assert [r['printed_question'] for r in fourth['published']]==[20,22,23,24,26,27]
assert set(map(int,fourth['numbered_holds'])) | {r['printed_question'] for r in fourth['published']}==set(range(20,28))
assert sha(canon(qs[19:25]))==fourth['batch_questions_sha256']
for q,row in zip(qs[19:25],fourth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('bbddcbcc'[n-20])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']
    assert q['sourcePages']==row['pdf_pages']==([11,12] if n==20 else [12])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([fourth['figures'][str(n)]['ref']] if n in (23,26) else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((23,[870,1140,1900,1700]),(26,[1050,2460,1770,2735])):
    f=fourth['figures'][str(n)]
    assert f['source_page']==12 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
fifth = json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q28-35.json').read_text())
assert fifth['source_pdf']==source and fifth['source_sha256']==audit['source_sha256']
assert fifth['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert fifth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert fifth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fifth['chapter']==bank['chapter'] and fifth['bank_file']==bank_name
assert fifth['source_question_span']==[28,35] and fifth['source_pdf_page']==13
assert fifth['verified_printed_keys']==dict(zip(map(str,range(28,36)),'bacabacd'))
assert fifth['numbered_holds']=={} and [r['printed_question'] for r in fifth['published']]==list(range(28,36))
assert sha(canon(qs[25:33]))==fifth['batch_questions_sha256']
for q,row in zip(qs[25:33],fifth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('bacabacd'[n-28])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==13
    assert q['sourcePages']==[13] and len(q['o'])==4 and all(q['o'])
    assert q['optionImages']==[[],[],[],[]]
    assert q['img']==([fifth['figures'][str(n)]['ref']] if n in (31,33) else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((31,[825,1020,1930,1415]),(33,[960,1800,1790,2540])):
    f=fifth['figures'][str(n)]
    assert f['source_page']==13 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
sixth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q36-48.json').read_text())
assert sixth['source_pdf']==source and sixth['source_sha256']==audit['source_sha256']
assert sixth['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert sixth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert sixth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert sixth['chapter']==bank['chapter'] and sixth['bank_file']==bank_name
assert sixth['source_question_span']==[36,48] and sixth['source_pdf_page']==14
assert sixth['verified_printed_keys']==dict(zip(map(str,range(36,49)),'dabbbbadbbccd'))
assert sorted(map(int,sixth['numbered_holds']))==[48] and all(sixth['numbered_holds'].values())
assert [r['printed_question'] for r in sixth['published']]==list(range(36,48))
assert set(map(int,sixth['numbered_holds'])) | {r['printed_question'] for r in sixth['published']}==set(range(36,49))
assert sha(canon(qs[33:45]))==sixth['batch_questions_sha256']
for q,row in zip(qs[33:45],sixth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('dabbbbadbbccd'[n-36])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==14
    assert q['sourcePages']==[14] and len(q['o'])==4 and all(q['o'])
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
seventh=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q49-65.json').read_text())
assert seventh['source_pdf']==source and seventh['source_sha256']==audit['source_sha256']
assert seventh['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert seventh['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert seventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert seventh['chapter']==bank['chapter'] and seventh['bank_file']==bank_name
assert seventh['source_question_span']==[49,65] and seventh['source_pdf_page']==15
assert seventh['verified_printed_keys']==dict(zip(map(str,range(49,66)),'bcddcdcbbabaaabcd'))
assert sorted(map(int,seventh['numbered_holds']))==[55,61,65] and all(seventh['numbered_holds'].values())
assert [r['printed_question'] for r in seventh['published']]==[n for n in range(49,66) if n not in (55,61,65)]
assert set(map(int,seventh['numbered_holds'])) | {r['printed_question'] for r in seventh['published']}==set(range(49,66))
assert sha(canon(qs[45:59]))==seventh['batch_questions_sha256']
for q,row in zip(qs[45:59],seventh['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('bcddcdcbbabaaabcd'[n-49])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==15
    assert q['sourcePages']==[15] and len(q['o'])==4 and all(q['o'])
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
eighth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q66-80.json').read_text())
assert eighth['source_pdf']==source and eighth['source_sha256']==audit['source_sha256']
assert eighth['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert eighth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert eighth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eighth['chapter']==bank['chapter'] and eighth['bank_file']==bank_name
assert eighth['source_question_span']==[66,80] and eighth['source_pdf_pages']==[15,16,17]
keys80={66:'c',67:'d',68:'c',69:'c',70:'d',71:'c',72:'d',73:'d',74:'d',75:None,76:'a',77:'a',78:'c',79:'d',80:'c'}
assert eighth['verified_printed_keys']=={str(n):key for n,key in keys80.items()}
assert sorted(map(int,eighth['numbered_holds']))==[69,75,76,78] and all(eighth['numbered_holds'].values())
assert [r['printed_question'] for r in eighth['published']]==[n for n in range(66,81) if n not in (69,75,76,78)]
assert set(map(int,eighth['numbered_holds'])) | {r['printed_question'] for r in eighth['published']}==set(range(66,81))
assert sha(canon(qs[59:70]))==eighth['batch_questions_sha256']
for q,row in zip(qs[59:70],eighth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord(keys80[n])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(15 if n==66 else 16 if n<=71 else 17)
    assert q['sourcePages']==row['pdf_pages']==([15,16] if n==66 else [16,17] if n==71 else [q['sourcePage']])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([eighth['figures'][str(n)]['ref']] if str(n) in eighth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((66,[875,195,1880,820]),(68,[865,1330,1860,1830])):
    f=eighth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==16 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
ninth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q81-88.json').read_text())
assert ninth['source_pdf']==source and ninth['source_sha256']==audit['source_sha256']
assert ninth['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert ninth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert ninth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert ninth['chapter']==bank['chapter'] and ninth['bank_file']==bank_name
assert ninth['source_question_span']==[81,88] and ninth['source_pdf_page']==18
assert ninth['verified_printed_keys']==dict(zip(map(str,range(81,89)),'cbcdaddc'))
assert ninth['numbered_holds']=={} and [r['printed_question'] for r in ninth['published']]==list(range(81,89))
assert sha(canon(qs[70:78]))==ninth['batch_questions_sha256']
for q,row in zip(qs[70:78],ninth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('cbcdaddc'[n-81])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==18 and q['sourcePages']==[18]
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([ninth['figures'][str(n)]['ref']] if str(n) in ninth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((81,[285,385,1910,1200]),(88,[1580,2390,2210,3220])):
    f=ninth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==18 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
tenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q89-99.json').read_text())
assert tenth['source_pdf']==source and tenth['source_sha256']==audit['source_sha256']
assert tenth['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert tenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert tenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert tenth['chapter']==bank['chapter'] and tenth['bank_file']==bank_name
assert tenth['source_question_span']==[89,99] and tenth['source_pdf_pages']==[18,19]
assert tenth['verified_printed_keys']==dict(zip(map(str,range(89,100)),'abccaadbdbb'))
assert sorted(map(int,tenth['numbered_holds']))==[92,96,97] and all(tenth['numbered_holds'].values())
assert [r['printed_question'] for r in tenth['published']]==[n for n in range(89,100) if n not in (92,96,97)]
assert set(map(int,tenth['numbered_holds'])) | {r['printed_question'] for r in tenth['published']}==set(range(89,100))
assert sha(canon(qs[78:86]))==tenth['batch_questions_sha256']
for q,row in zip(qs[78:86],tenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('abccaadbdbb'[n-89])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(18 if n==89 else 19)
    assert q['sourcePages']==row['pdf_pages']==([18,19] if n==89 else [19])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([tenth['figure']['ref']] if n==98 else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
f=tenth['figure']
assert f['printed_question']==98 and f['source_page']==19 and f['source_crop_xyxy']==[330,2080,2540,3170]
raw=(ROOT/'images'/f['ref']).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
eleventh=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q100-107.json').read_text())
assert eleventh['source_pdf']==source and eleventh['source_sha256']==audit['source_sha256']
assert eleventh['source_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert eleventh['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert eleventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eleventh['chapter']==bank['chapter'] and eleventh['bank_file']==bank_name
assert eleventh['source_question_span']==[100,107] and eleventh['source_pdf_page']==20
assert eleventh['verified_printed_keys']==dict(zip(map(str,range(100,108)),'abddccbb'))
assert eleventh['numbered_holds']=={} and [r['printed_question'] for r in eleventh['published']]==list(range(100,108))
assert sha(canon(qs[86:94]))==eleventh['batch_questions_sha256']
for q,row in zip(qs[86:94],eleventh['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('abddccbb'[n-100])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==20 and q['sourcePages']==[20]
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([eleventh['figure']['ref']] if n==100 else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
f=eleventh['figure']
assert f['printed_question']==100 and f['source_page']==20 and f['source_crop_xyxy']==[800,505,1640,900]
raw=(ROOT/'images'/f['ref']).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
twelfth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q108-121.json').read_text())
assert twelfth['source_pdf']==source and twelfth['source_sha256']==audit['source_sha256']
assert twelfth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert twelfth['preceding_render_manifest_git_blob_sha']==audit['source_render_manifest_git_blob_sha']
assert twelfth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert twelfth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert twelfth['chapter']==bank['chapter'] and twelfth['bank_file']==bank_name
assert twelfth['source_question_span']==[108,121] and twelfth['source_pdf_pages']==[20,21,22]
assert twelfth['verified_printed_keys']==dict(zip(map(str,range(108,122)),'babbcdbddbcaba'))
assert sorted(map(int,twelfth['numbered_holds']))==[108,114] and all(twelfth['numbered_holds'].values())
assert [r['printed_question'] for r in twelfth['published']]==[n for n in range(108,122) if n not in (108,114)]
assert set(map(int,twelfth['numbered_holds'])) | {r['printed_question'] for r in twelfth['published']}==set(range(108,122))
assert sha(canon(qs[94:106]))==twelfth['batch_questions_sha256']
for q,row in zip(qs[94:106],twelfth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('babbcdbddbcaba'[n-108])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(21 if n<=111 else 22)
    assert q['sourcePages']==row['pdf_pages']==([21,22] if n==111 else [q['sourcePage']])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([twelfth['figures'][str(n)]['ref']] if str(n) in twelfth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,page,box in ((109,21,[950,760,1860,1870]),(110,21,[925,2450,1400,2900]),
                   (116,22,[360,1250,2350,1740]),(117,22,[855,1800,1790,2390])):
    f=twelfth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==page and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
# Visual recheck against SHA-pinned source pp.21–22: Q109 shows the
# pollen tube in the ovary; Q117 shows X (integuments) and Y (ovary).
# All four published crops matched the corresponding source region pixel for pixel.
assert 'ovary-and-pollen-tube' in next(q for q in qs if q['no']==109)['q']
assert 'pericarp and seed coat' in next(q for q in qs if q['no']==117)['q']
assert twelfth['figures']['109']['ref'].endswith('q109-pollen-ovule.png')
assert twelfth['figures']['117']['ref'].endswith('q117-ovary-seed-coat.png')
thirteenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q122-128.json').read_text())
assert thirteenth['source_pdf']==source and thirteenth['source_sha256']==audit['source_sha256']
assert thirteenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert thirteenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert thirteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert thirteenth['chapter']==bank['chapter'] and thirteenth['bank_file']==bank_name
assert thirteenth['source_question_span']==[122,128] and thirteenth['source_pdf_pages']==[22,23]
assert thirteenth['verified_printed_keys']==dict(zip(map(str,range(122,129)),'aaabbab'))
assert sorted(map(int,thirteenth['numbered_holds']))==[123,127] and all(thirteenth['numbered_holds'].values())
assert [r['printed_question'] for r in thirteenth['published']]==[122,124,125,126,128]
assert set(map(int,thirteenth['numbered_holds'])) | {r['printed_question'] for r in thirteenth['published']}==set(range(122,129))
assert sha(canon(qs[106:111]))==thirteenth['batch_questions_sha256']
for q,row in zip(qs[106:111],thirteenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('aaabbab'[n-122])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(22 if n==122 else 23)
    assert q['sourcePages']==row['pdf_pages']==([22,23] if n==122 else [23])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([thirteenth['figures'][str(n)]['ref']] if str(n) in thirteenth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((125,[1100,915,1700,1430]),(126,[865,1960,1880,2380])):
    f=thirteenth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==23 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
fourteenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q129-135.json').read_text())
assert fourteenth['source_pdf']==source and fourteenth['source_sha256']==audit['source_sha256']
assert fourteenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert fourteenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert fourteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fourteenth['chapter']==bank['chapter'] and fourteenth['bank_file']==bank_name
assert fourteenth['source_question_span']==[129,135] and fourteenth['source_pdf_pages']==[23,24]
assert fourteenth['verified_printed_keys']==dict(zip(map(str,range(129,136)),'caaaabd'))
assert sorted(map(int,fourteenth['numbered_holds']))==[134] and all(fourteenth['numbered_holds'].values())
assert [r['printed_question'] for r in fourteenth['published']]==[129,130,131,132,133,135]
assert set(map(int,fourteenth['numbered_holds'])) | {r['printed_question'] for r in fourteenth['published']}==set(range(129,136))
assert sha(canon(qs[111:117]))==fourteenth['batch_questions_sha256']
for q,row in zip(qs[111:117],fourteenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('caaaabd'[n-129])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(23 if n==129 else 24)
    assert q['sourcePages']==row['pdf_pages']==([23,24] if n==129 else [24])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([fourteenth['figures'][str(n)]['ref']] if str(n) in fourteenth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((132,[1130,1010,1600,1390]),(133,[1050,1640,1920,2350])):
    f=fourteenth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==24 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
fifteenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q136-146.json').read_text())
assert fifteenth['source_pdf']==source and fifteenth['source_sha256']==audit['source_sha256']
assert fifteenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert fifteenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert fifteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fifteenth['chapter']==bank['chapter'] and fifteenth['bank_file']==bank_name
assert fifteenth['source_question_span']==[136,146] and fifteenth['source_pdf_pages']==[25]
assert fifteenth['verified_printed_keys']==dict(zip(map(str,range(136,147)),'bdbaaadbbcb'))
assert sorted(map(int,fifteenth['numbered_holds']))==[138,141] and all(fifteenth['numbered_holds'].values())
assert [r['printed_question'] for r in fifteenth['published']]==[136,137,139,140,142,143,144,145,146]
assert set(map(int,fifteenth['numbered_holds'])) | {r['printed_question'] for r in fifteenth['published']}==set(range(136,147))
assert sha(canon(qs[117:126]))==fifteenth['batch_questions_sha256']
for q,row in zip(qs[117:126],fifteenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('bdbaaadbbcb'[n-136])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==25
    assert q['sourcePages']==row['pdf_pages']==[25]
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]] and q['img']==[]
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert next(q for q in qs if q['no']==139)['o'][2]=='A–I, B–III, C–II, D–IV, E–V'
sixteenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q147-155.json').read_text())
assert sixteenth['source_pdf']==source and sixteenth['source_sha256']==audit['source_sha256']
assert sixteenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert sixteenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert sixteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert sixteenth['chapter']==bank['chapter'] and sixteenth['bank_file']==bank_name
assert sixteenth['source_question_span']==[147,155] and sixteenth['source_pdf_pages']==[26]
assert sixteenth['verified_printed_keys']==dict(zip(map(str,range(147,156)),'acaaaaabc'))
assert sorted(map(int,sixteenth['numbered_holds']))==[152] and all(sixteenth['numbered_holds'].values())
assert [r['printed_question'] for r in sixteenth['published']]==[147,148,149,150,151,153,154,155]
assert set(map(int,sixteenth['numbered_holds'])) | {r['printed_question'] for r in sixteenth['published']}==set(range(147,156))
assert sha(canon(qs[126:134]))==sixteenth['batch_questions_sha256']
for q,row in zip(qs[126:134],sixteenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('acaaaaabc'[n-147])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==26
    assert q['sourcePages']==row['pdf_pages']==[26]
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([sixteenth['figures']['150']['ref']] if n==150 else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
f=sixteenth['figures']['150']
assert f['printed_question']==150 and f['source_page']==26 and f['source_crop_xyxy']==[530,1110,2200,1920]
raw=(ROOT/'images'/f['ref']).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
seventeenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q156-165.json').read_text())
assert seventeenth['source_pdf']==source and seventeenth['source_sha256']==audit['source_sha256']
assert seventeenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert seventeenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert seventeenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert seventeenth['chapter']==bank['chapter'] and seventeenth['bank_file']==bank_name
assert seventeenth['source_question_span']==[156,165] and seventeenth['source_pdf_pages']==[26,27]
assert seventeenth['verified_printed_keys']==dict(zip(map(str,range(156,166)),'ddddccbdac'))
assert sorted(map(int,seventeenth['numbered_holds']))==[156,160,165] and all(seventeenth['numbered_holds'].values())
assert [r['printed_question'] for r in seventeenth['published']]==[157,158,159,161,162,163,164]
assert set(map(int,seventeenth['numbered_holds'])) | {r['printed_question'] for r in seventeenth['published']}==set(range(156,166))
assert sha(canon(qs[134:141]))==seventeenth['batch_questions_sha256']
for q,row in zip(qs[134:141],seventeenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('ddddccbdac'[n-156])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==27
    assert q['sourcePages']==row['pdf_pages']==[27]
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]] and q['img']==[]
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
eighteenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q166-173.json').read_text())
assert eighteenth['source_pdf']==source and eighteenth['source_sha256']==audit['source_sha256']
assert eighteenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert eighteenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert eighteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eighteenth['chapter']==bank['chapter'] and eighteenth['bank_file']==bank_name
assert eighteenth['source_question_span']==[166,173] and eighteenth['source_pdf_pages']==[27,28]
assert eighteenth['verified_printed_keys']==dict(zip(map(str,range(166,174)),'bbdcadcc'))
assert sorted(map(int,eighteenth['numbered_holds']))==[168,173] and all(eighteenth['numbered_holds'].values())
assert [r['printed_question'] for r in eighteenth['published']]==[166,167,169,170,171,172]
assert set(map(int,eighteenth['numbered_holds'])) | {r['printed_question'] for r in eighteenth['published']}==set(range(166,174))
assert sha(canon(qs[141:147]))==eighteenth['batch_questions_sha256']
for q,row in zip(qs[141:147],eighteenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('bbdcadcc'[n-166])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(27 if n==166 else 28)
    assert q['sourcePages']==row['pdf_pages']==([27,28] if n==166 else [28])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([eighteenth['figures'][str(n)]['ref']] if str(n) in eighteenth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((166,[850,185,2030,790]),(171,[860,2000,1860,2550])):
    f=eighteenth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==28 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
nineteenth=json.loads((ROOT/'review-data/biology-sexual-reproduction-dr-ali-v2-q174-186.json').read_text())
assert nineteenth['source_pdf']==source and nineteenth['source_sha256']==audit['source_sha256']
assert nineteenth['source_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert nineteenth['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert nineteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert nineteenth['chapter']==bank['chapter'] and nineteenth['bank_file']==bank_name
assert nineteenth['source_question_span']==[174,186] and nineteenth['source_pdf_pages']==[28,29,30]
assert nineteenth['verified_printed_keys']==dict(zip(map(str,range(174,187)),'dcdbcadabcadd'))
assert sorted(map(int,nineteenth['numbered_holds']))==[174,176] and all(nineteenth['numbered_holds'].values())
assert [r['printed_question'] for r in nineteenth['published']]==[175,177,178,179,180,181,182,183,184,185,186]
assert set(map(int,nineteenth['numbered_holds'])) | {r['printed_question'] for r in nineteenth['published']}==set(range(174,187))
assert sha(canon(qs[147:]))==nineteenth['batch_questions_sha256']
for q,row in zip(qs[147:],nineteenth['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'srfp-dr-ali-v2-q{n:03}'
    assert row['printed_question']==n and q['a']==row['printed_key']==ord('dcdbcadabcadd'[n-174])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
    assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==(29 if n<185 else 30)
    assert q['sourcePages']==row['pdf_pages']==([29,30] if n==184 else [q['sourcePage']])
    assert len(q['o'])==4 and all(q['o']) and q['optionImages']==[[],[],[],[]]
    assert q['img']==([nineteenth['figures'][str(n)]['ref']] if str(n) in nineteenth['figures'] else [])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for n,box in ((177,[2280,465,2610,1210]),(179,[345,1175,1770,1330]),(184,[1150,2460,1720,3230])):
    f=nineteenth['figures'][str(n)]
    assert f['printed_question']==n and f['source_page']==29 and f['source_crop_xyxy']==box
    raw=(ROOT/'images'/f['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
fig = audit['figure']
assert fig['printed_question'] == 4 and fig['source_page'] == 9
assert fig['source_crop_xyxy'] == [700,1310,1800,2220]
raw = (ROOT / 'images' / fig['ref']).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for directory, number, digest in [('volume-2-review-21-31', 29, nineteenth['source_page_render_sha256']['29']),
                                  ('volume-2-review-21-31', 30, nineteenth['source_page_render_sha256']['30']),
                                  ('volume-2-review-21-31', 28, eighteenth['source_page_render_sha256']['28']),
                                  ('volume-2-review-21-31', 27, seventeenth['source_page_render_sha256']['27']),
                                  ('volume-2-review-21-31', 26, sixteenth['source_page_render_sha256']['26']),
                                  ('volume-2-review-21-31', 25, fifteenth['source_page_render_sha256']['25']),
                                  ('volume-2-review-21-31', 24, fourteenth['source_page_render_sha256']['24']),
                                  ('volume-2-review-21-31', 23, thirteenth['source_page_render_sha256']['23']),
                                  ('volume-2-review-21-31', 21, twelfth['source_page_render_sha256']['21']),
                                  ('volume-2-review-21-31', 22, twelfth['source_page_render_sha256']['22']),
                                  ('volume-2-review-9-20', 20, eleventh['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 19, tenth['source_page_render_sha256']['19']),
                                  ('volume-2-review-9-20', 18, ninth['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 16, eighth['source_page_render_sha256']['16']),
                                  ('volume-2-review-9-20', 17, eighth['source_page_render_sha256']['17']),
                                  ('volume-2-review-9-20', 15, seventh['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 14, sixth['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 13, fifth['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 12, fourth['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 11, third['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 10, second['source_page_render_sha256']),
                                  ('volume-2-review-9-20', 9, audit['source_page_render_sha256']),
                                  ('volume-2-review-21-31', 31, audit['printed_key_render_sha256'])]:
    path = ROOT / 'source-pdfs/dr-ali-review' / directory / f'pdf-page-{number:04}.jpg'
    if path.exists():
        assert sha(path.read_bytes()) == digest
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(bank_name) == 1
assert catalog['chapterCounts']['Biology|Sexual Reproduction in Flowering Plants'] == 1369
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 2 Sexual Reproduction Q1–Q186: 158' in report
print('PASS Dr. Ali Volume 2 chapter 2 Q1–Q186: 158 ordered, printed-key-reviewed cards; source figure SHA pinned; PDF incomplete')
