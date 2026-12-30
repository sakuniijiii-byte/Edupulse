#!/usr/bin/env python3
"""Guard the first individually checked chapter cells from *both* Dr. Ali PDFs.

These partial releases do not certify the rest of either PDF or the legacy
first-three-chapters bank. Source render bytes are optional in CI; the cropped
published figure and its exact SHA are always required.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
SOURCE = {
    'morphology': {
        'bank': 'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1.json',
        'audit': 'biology-morphology-dr-ali-v1-q1-11.json',
        'source': 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf',
        'source_sha': 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd',
        'chapter': 'Morphology and Anatomy of Flowering Plants',
        'manifest': 'f9babb402c19113f32352ae2d86fdf4b6992fc37',
        'page': 98, 'keypage': 120, 'keys': 'cbdacdaabdd',
        'published': [1, 2, 3, 4, 5, 7, 9, 10, 11], 'held': [6, 8],
        'id_prefix': 'mfp-dr-ali-v1', 'total_chapter_count': 2189,
        'total_published': 207, 'second_audit': 'biology-morphology-dr-ali-v1-q12-24.json',
        'second_keys': 'baccccddbadba', 'second_published': list(range(12,25)), 'second_held': [],
        'third_audit': 'biology-morphology-dr-ali-v1-q25-37.json',
        'third_keys': 'ccbdcbddaacdb', 'third_published': [n for n in range(25,38) if n!=30], 'third_held': [30],
        'fourth_audit': 'biology-morphology-dr-ali-v1-q38-45.json',
        'fourth_keys': 'ccaccbaa', 'fourth_published': list(range(38,46)), 'fourth_held': [],
        'fifth_audit': 'biology-morphology-dr-ali-v1-q46-57.json',
        'fifth_keys': 'cbdcbdadcbab', 'fifth_published': [n for n in range(46,58) if n!=47], 'fifth_held': [47],
        'sixth_audit': None, 'sixth_published': [],
        'seventh_audit': None, 'seventh_published': [],
        'eighth_audit': 'biology-morphology-dr-ali-v1-q58-63.json',
        'eighth_keys': 'cdaada', 'eighth_published': list(range(58,64)), 'eighth_held': [],
        'ninth_audit': 'biology-morphology-dr-ali-v1-q64-67.json',
        'ninth_keys': 'bacc', 'ninth_published': [64,66,67], 'ninth_held': [65],
        'tenth_audit': 'biology-morphology-dr-ali-v1-q68-72.json',
        'tenth_keys': 'adaad', 'tenth_published': list(range(68,73)), 'tenth_held': [],
        'eleventh_audit': 'biology-morphology-dr-ali-v1-q73-79.json',
        'eleventh_keys': 'abcbcda', 'eleventh_published': list(range(73,80)), 'eleventh_held': [],
        'twelfth_audit': 'biology-morphology-dr-ali-v1-q80-95.json',
        'twelfth_keys': 'adcbccbbaccdaacb', 'twelfth_published': list(range(80,96)), 'twelfth_held': [],
        'thirteenth_audit': 'biology-morphology-dr-ali-v1-q96-106.json',
        'thirteenth_keys': 'bdcbaaccdab', 'thirteenth_published': list(range(96,106)), 'thirteenth_held': [106],
        'fourteenth_audit': 'biology-morphology-dr-ali-v1-q107-121.json',
        'fourteenth_keys': 'daabadddbbaccdc', 'fourteenth_published': list(range(107,122)), 'fourteenth_held': [],
        'fifteenth_audit': 'biology-morphology-dr-ali-v1-q122-132.json',
        'fifteenth_keys': 'bcbcbacbcab', 'fifteenth_published': [n for n in range(122,133) if n!=131], 'fifteenth_held': [131],
        'sixteenth_audit': 'biology-morphology-dr-ali-v1-q133-149.json',
        'sixteenth_keys': 'bbbcdaaaaabbcddcc', 'sixteenth_published': [n for n in range(133,150) if n!=148], 'sixteenth_held': [148],
        'seventeenth_audit': 'biology-morphology-dr-ali-v1-q150-166.json',
        'seventeenth_keys': 'aacadaacabbcbcdbd',
        'seventeenth_published': [n for n in range(150,167) if n not in (150,154,157,159)],
        'seventeenth_held': [150,154,157,159],
        'eighteenth_audit': 'biology-morphology-dr-ali-v1-q167-176.json',
        'eighteenth_keys': 'cabcbaabaa',
        'eighteenth_published': [167,168,172,174,175,176],
        'eighteenth_held': [169,170,171,173],
        'nineteenth_audit': 'biology-morphology-dr-ali-v1-q177-192.json',
        'nineteenth_keys': 'cacabdcdddbdddca',
        'nineteenth_published': [n for n in range(177,193) if n!=182],
        'nineteenth_held': [182],
        'twentieth_audit': 'biology-morphology-dr-ali-v1-q193-206.json',
        'twentieth_keys': 'acbddccadbdaba',
        'twentieth_published': [n for n in range(193,207) if n not in (197,206)],
        'twentieth_held': [197,206],
        'twenty_first_audit': 'biology-morphology-dr-ali-v1-q207-232.json',
        'twenty_first_keys': 'bccbbccbc babaa b a dadb cdddcd'.replace(' ', ''),
        'twenty_first_published': [n for n in range(207,233) if n not in (207,209,213,219,222,226)],
        'twenty_first_held': [207,209,213,219,222,226],
    },
    'reproduction': {
        'bank': 'biology-reproduction-in-organisms-dr-ali-ex1.json',
        'audit': 'biology-reproduction-dr-ali-v2-q1-9.json',
        'source': 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf',
        'source_sha': '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a',
        'chapter': 'Reproduction in Organisms',
        'manifest': '2aa41a52093f6647aa4f26acae36b6481be7479a',
        'page': 1, 'keypage': 8, 'keys': 'dadbcadba',
        'published': [1, 3, 7], 'held': [2, 4, 5, 6, 8, 9],
        'id_prefix': 'roi-dr-ali-v2', 'total_chapter_count': 45,
        'total_published': 45, 'second_audit': 'biology-reproduction-dr-ali-v2-q10-15.json',
        'second_keys': 'bbddcd', 'second_published': [12], 'second_held': [10,11,13,14,15],
        'third_audit': 'biology-reproduction-dr-ali-v2-q16-22.json',
        'third_keys': 'bdcbccd', 'third_published': list(range(16,23)), 'third_held': [],
        'fourth_audit': 'biology-reproduction-dr-ali-v2-q23-33.json',
        'fourth_keys': 'cbaaccdaddc', 'fourth_published': [23,27,28,29,30,31], 'fourth_held': [24,25,26,32,33],
        'fifth_audit': 'biology-reproduction-dr-ali-v2-q34-40.json',
        'fifth_keys': 'addbcdc', 'fifth_published': [34,36,37,38,39,40], 'fifth_held': [35],
        'sixth_audit': 'biology-reproduction-dr-ali-v2-q41-53.json',
        'sixth_keys': 'cdaddddabdbdd', 'sixth_published': list(range(41,54)), 'sixth_held': [],
        'seventh_audit': 'biology-reproduction-dr-ali-v2-q54-67.json',
        'seventh_keys': 'caacdbadcabddb',
        'seventh_published': [55,56,60,61,62,63,64,65], 'seventh_held': [54,57,58,59,66,67],
        'eighth_audit': 'biology-reproduction-dr-ali-v2-q68-72.json',
        'eighth_keys': 'aadad', 'eighth_published': [71], 'eighth_held': [68,69,70,72],
        'ninth_audit': None, 'ninth_published': [],
        'tenth_audit': None, 'tenth_published': [],
        'eleventh_audit': None, 'eleventh_published': [],
        'twelfth_audit': None, 'twelfth_published': [],
        'thirteenth_audit': None, 'thirteenth_published': [],
        'fourteenth_audit': None, 'fourteenth_published': [],
        'fifteenth_audit': None, 'fifteenth_published': [],
        'sixteenth_audit': None, 'sixteenth_published': [],
        'seventeenth_audit': None, 'seventeenth_published': [],
        'eighteenth_audit': None, 'eighteenth_published': [],
        'nineteenth_audit': None, 'nineteenth_published': [],
        'twentieth_audit': None, 'twentieth_published': [],
        'twenty_first_audit': None, 'twenty_first_published': [],
    },
}


def main():
    catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
    assert len(catalog['chapterCounts']) == 108
    for name in ('index.html', 'Js/core.js'):
        app = (ROOT / name).read_text()
        assert "'Chemical Coordination and Integration','Reproduction in Organisms','Sexual Reproduction in Flowering Plants'" in app
    for item in SOURCE.values():
        bank = json.loads((ROOT / 'data' / item['bank']).read_text())
        audit = json.loads((ROOT / 'review-data' / item['audit']).read_text())
        assert bank['sourceId'] == 'dr-ali' and bank['subject'] == 'Biology' and bank['exercise'] == 'ex1'
        assert bank['sourcePdf'] == audit['source_pdf'] == item['source']
        assert bank['chapter'] == audit['chapter'] == item['chapter']
        assert audit['source_sha256'] == item['source_sha']
        assert audit['source_render_manifest_git_blob_sha'] == item['manifest']
        assert audit['source_pdf_page'] == item['page']
        assert audit['printed_key_pdf_page'] == item['keypage']
        assert audit['source_question_span'] == [1, len(item['keys'])]
        assert audit['bank_file'] == item['bank']
        assert audit['verified_printed_keys'] == {str(n): item['keys'][n-1] for n in range(1, len(item['keys'])+1)}
        all_qs = bank['questions']
        assert len(all_qs) == item['total_published']
        qs = [q for q in all_qs if q['no'] <= len(item['keys'])]
        assert [q['no'] for q in qs] == item['published']
        assert [row['printed_question'] for row in audit['published']] == item['published']
        assert sorted(map(int, audit['numbered_holds'])) == item['held']
        assert set(item['published']) | set(item['held']) == set(range(1, len(item['keys'])+1))
        assert all(audit['numbered_holds'].values())
        assert sha(canon(qs)) == audit['bank_questions_sha256']
        for q, row in zip(qs, audit['published']):
            n = q['no']
            assert q['id'] == q['qKey'] == row['id'] == f'{item["id_prefix"]}-q{n:03}'
            assert q['a'] == row['printed_key'] == ord(item['keys'][n-1]) - 96
            assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
            assert q['c'] == item['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
            assert q['sourcePdf'] == item['source'] and q['sourcePage'] == row['pdf_page'] == item['page']
            assert q['sourcePages'] == [item['page']]
            assert len(q['o']) == len(q['optionImages']) == 4 and all(q['o'])
            assert q['optionImages'] == [[], [], [], []]
            assert q['s'] and q['note'] and f'Q{n} · PDF p.{item["page"]}' in q['note']
            assert sha(q['q'].encode()) == row['stem_sha256']
            assert [sha(s.encode()) for s in q['o']] == row['ordered_choices_sha256']
            assert q['img'] == ([audit['figure']['ref']] if 'figure' in audit and audit['figure']['printed_question'] == n else [])
        if 'figure' in audit:
            fig = audit['figure']
            assert fig['printed_question'] == 10 and fig['source_page'] == item['page']
            assert fig['source_crop_xyxy'] == [387, 942, 765, 1247]
            raw = (ROOT / 'images' / fig['ref']).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
        assert catalog['files'].count(item['bank']) == 1
        assert catalog['chapterCounts'][f'Biology|{item["chapter"]}'] == item['total_chapter_count']
        second = json.loads((ROOT / 'review-data' / item['second_audit']).read_text())
        lo, hi = second['source_question_span']
        assert second['source_pdf'] == item['source'] and second['source_sha256'] == item['source_sha']
        assert second['chapter'] == item['chapter'] and second['bank_file'] == item['bank']
        assert second['source_render_manifest_git_blob_sha'] == item['manifest']
        assert second['printed_key_pdf_page'] == item['keypage'] and second['printed_key_render_sha256'] == audit['printed_key_render_sha256']
        assert second['verified_printed_keys'] == {str(n): item['second_keys'][n-lo] for n in range(lo,hi+1)}
        assert [row['printed_question'] for row in second['published']] == item['second_published']
        assert sorted(map(int, second['numbered_holds'])) == item['second_held']
        assert all(second['numbered_holds'].values())
        assert set(item['second_published']) | set(item['second_held']) == set(range(lo,hi+1))
        assert [q['no'] for q in all_qs] == sorted(item['published'] + item['second_published'] + item['third_published'] + item['fourth_published'] + item['fifth_published'] + item['sixth_published'] + item['seventh_published'] + item['eighth_published'] + item['ninth_published'] + item['tenth_published'] + item['eleventh_published'] + item['twelfth_published'] + item['thirteenth_published'] + item['fourteenth_published'] + item['fifteenth_published'] + item['sixteenth_published'] + item['seventeenth_published'] + item['eighteenth_published'] + item['nineteenth_published'] + item['twentieth_published'] + item['twenty_first_published'])
        part = [q for q in all_qs if lo <= q['no'] <= hi]
        assert sha(canon(part)) == second['batch_questions_sha256']
        assert [q['id'] for q in part] == [r['id'] for r in second['published']]
        for q, row in zip(part, second['published']):
            n = q['no']
            assert q['a'] == row['printed_key'] == ord(item['second_keys'][n-lo])-96
            assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
            assert q['sourcePdf'] == item['source'] and q['sourcePage'] == row['pdf_page']
            assert q['sourcePages'] == row.get('pdf_pages', [row['pdf_page']])
            assert q['optionImages'] == [[],[],[],[]] and len(q['o']) == 4
            assert sha(q['q'].encode()) == row['stem_sha256']
            assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
            assert q['img'] == ([second['figure']['ref']] if 'figure' in second and second['figure']['printed_question']==n else [])
        if 'figure' in second:
            fig = second['figure']
            assert fig['printed_question'] == 17 and fig['source_page'] == 99
            assert fig['source_crop_xyxy'] == [365,396,1042,743]
            raw = (ROOT / 'images' / fig['ref']).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
        third = json.loads((ROOT / 'review-data' / item['third_audit']).read_text())
        lo3, hi3 = third['source_question_span']
        assert lo3 == hi + 1 and len(item['third_keys']) == hi3 - lo3 + 1
        assert third['source_pdf'] == item['source'] and third['source_sha256'] == item['source_sha']
        assert third['chapter'] == item['chapter'] and third['bank_file'] == item['bank']
        assert third['source_render_manifest_git_blob_sha'] == item['manifest']
        assert third['printed_key_pdf_page'] == item['keypage'] and third['printed_key_render_sha256'] == audit['printed_key_render_sha256']
        assert third['verified_printed_keys'] == {str(n): item['third_keys'][n-lo3] for n in range(lo3,hi3+1)}
        assert [row['printed_question'] for row in third['published']] == item['third_published']
        assert sorted(map(int, third['numbered_holds'])) == item['third_held']
        assert all(third['numbered_holds'].values())
        assert set(item['third_published']) | set(item['third_held']) == set(range(lo3,hi3+1))
        part3 = [q for q in all_qs if lo3 <= q['no'] <= hi3]
        assert sha(canon(part3)) == third['batch_questions_sha256']
        assert [q['id'] for q in part3] == [r['id'] for r in third['published']]
        for q, row in zip(part3, third['published']):
            n = q['no']
            assert q['id'] == q['qKey'] == row['id'] == f'{item["id_prefix"]}-q{n:03}'
            assert q['a'] == row['printed_key'] == ord(item['third_keys'][n-lo3])-96
            assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
            assert q['sourcePdf'] == item['source'] and q['sourcePage'] == row['pdf_page']
            assert q['sourcePages'] == row.get('pdf_pages', [row['pdf_page']])
            assert q['optionImages'] == [[],[],[],[]] and len(q['o']) == 4
            assert sha(q['q'].encode()) == row['stem_sha256']
            assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
            assert q['img'] == ([third['figure']['ref']] if 'figure' in third and third['figure']['printed_question']==n else [])
        if 'figure' in third:
            fig = third['figure']
            assert fig['printed_question']==19 and fig['source_page']==3
            assert fig['source_crop_xyxy']==[310,1525,2540,2230]
            raw=(ROOT/'images'/fig['ref']).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
        fourth = None
        if item['fourth_audit']:
            fourth = json.loads((ROOT / 'review-data' / item['fourth_audit']).read_text())
            lo4, hi4 = fourth['source_question_span']
            assert lo4 == hi3+1 and len(item['fourth_keys']) == hi4-lo4+1
            assert fourth['source_pdf'] == item['source'] and fourth['source_sha256'] == item['source_sha']
            assert fourth['chapter'] == item['chapter'] and fourth['bank_file'] == item['bank']
            assert fourth['source_render_manifest_git_blob_sha'] == item['manifest']
            assert fourth['printed_key_render_sha256'] == audit['printed_key_render_sha256']
            keys4 = item['fourth_keys']
            assert fourth['verified_printed_keys'] == {str(n):keys4[n-lo4] for n in range(lo4,hi4+1)}
            assert [r['printed_question'] for r in fourth['published']] == item['fourth_published']
            assert sorted(map(int, fourth['numbered_holds'])) == item['fourth_held']
            assert all(fourth['numbered_holds'].values())
            assert set(item['fourth_published']) | set(map(int,fourth['numbered_holds'])) == set(range(lo4,hi4+1))
            fourth_qs = [q for q in all_qs if lo4 <= q['no'] <= hi4]
            assert sha(canon(fourth_qs)) == fourth['batch_questions_sha256']
            for q, row in zip(fourth_qs, fourth['published']):
                n=q['no']
                assert q['id'] == q['qKey'] == row['id'] == f'{item["id_prefix"]}-q{n:03}'
                assert q['a'] == row['printed_key'] == ord(keys4[n-lo4])-96
                assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']
                assert q['sourcePages']==row.get('pdf_pages',[row['pdf_page']])
                assert q['img']==([fourth['figure']['ref']] if 'figure' in fourth and fourth['figure']['printed_question']==n else [])
                assert q['optionImages']==[[],[],[],[]]
                assert sha(q['q'].encode())==row['stem_sha256']
                assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            if 'figure' in fourth:
                fig = fourth['figure']
                assert fig['printed_question']==45 and fig['source_page']==101
                assert fig['source_crop_xyxy']==[480,898,835,1237]
                raw=(ROOT/'images'/fig['ref']).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            fifth = None
            if item['fifth_audit']:
                fifth = json.loads((ROOT/'review-data'/item['fifth_audit']).read_text())
                lo5,hi5=fifth['source_question_span']
                assert lo5==hi4+1 and len(item['fifth_keys'])==hi5-lo5+1
                assert fifth['source_pdf']==item['source'] and fifth['source_sha256']==item['source_sha']
                assert fifth['chapter']==item['chapter'] and fifth['bank_file']==item['bank']
                assert fifth['source_render_manifest_git_blob_sha']==item['manifest']
                assert fifth['printed_key_pdf_page']==item['keypage']
                assert fifth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert fifth['verified_printed_keys']=={str(n):item['fifth_keys'][n-lo5] for n in range(lo5,hi5+1)}
                assert [r['printed_question'] for r in fifth['published']]==item['fifth_published']
                assert sorted(map(int,fifth['numbered_holds']))==item['fifth_held']
                assert all(fifth['numbered_holds'].values())
                assert set(item['fifth_published'])|set(map(int,fifth['numbered_holds']))==set(range(lo5,hi5+1))
                fifth_qs=[q for q in all_qs if lo5<=q['no']<=hi5]
                assert sha(canon(fifth_qs))==fifth['batch_questions_sha256']
                for q,row in zip(fifth_qs,fifth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['fifth_keys'][n-lo5])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==fifth['source_pdf_page']
                    assert q['sourcePages']==[fifth['source_pdf_page']] and q['optionImages']==[[],[],[],[]]
                    assert q['img']==([fifth['figures'][str(n)]['ref']] if str(n) in fifth.get('figures',{}) else
                                      [fifth['figure']['ref']] if 'figure' in fifth and n==fifth['figure']['printed_question'] else [])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                checks = ([(37,[290,1190,1480,1580]),(39,[328,2330,2000,2870])]
                          if 'figures' in fifth else [(50,[248,496,1008,726])])
                for n,box in checks:
                    fig=fifth['figures'][str(n)] if 'figures' in fifth else fifth['figure']
                    assert fig['source_crop_xyxy']==box
                    assert 'figures' in fifth or fig['source_page']==fifth['source_pdf_page']
                    raw=(ROOT/'images'/fig['ref']).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            sixth = None
            if item['sixth_audit']:
                sixth = json.loads((ROOT/'review-data'/item['sixth_audit']).read_text())
                lo6,hi6=sixth['source_question_span']
                assert lo6==hi5+1 and len(item['sixth_keys'])==hi6-lo6+1
                assert sixth['source_pdf']==item['source'] and sixth['source_sha256']==item['source_sha']
                assert sixth['chapter']==item['chapter'] and sixth['bank_file']==item['bank']
                assert sixth['source_render_manifest_git_blob_sha']==item['manifest']
                assert sixth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert sixth['verified_printed_keys']=={str(n):item['sixth_keys'][n-lo6] for n in range(lo6,hi6+1)}
                assert [r['printed_question'] for r in sixth['published']]==item['sixth_published']
                assert sorted(map(int,sixth['numbered_holds']))==item['sixth_held']
                assert set(item['sixth_published'])|set(map(int,sixth['numbered_holds']))==set(range(lo6,hi6+1))
                sixth_qs=[q for q in all_qs if lo6<=q['no']<=hi6]
                assert sha(canon(sixth_qs))==sixth['batch_questions_sha256']
                for q,row in zip(sixth_qs,sixth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['sixth_keys'][n-lo6])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==6
                    assert q['sourcePages']==[6] and q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            seventh = None
            if item['seventh_audit']:
                seventh = json.loads((ROOT/'review-data'/item['seventh_audit']).read_text())
                lo7,hi7=seventh['source_question_span']
                assert lo7==hi6+1 and len(item['seventh_keys'])==hi7-lo7+1
                assert seventh['source_pdf']==item['source'] and seventh['source_sha256']==item['source_sha']
                assert seventh['chapter']==item['chapter'] and seventh['bank_file']==item['bank']
                assert seventh['source_render_manifest_git_blob_sha']==item['manifest']
                assert seventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert seventh['verified_printed_keys']=={str(n):item['seventh_keys'][n-lo7] for n in range(lo7,hi7+1)}
                assert [r['printed_question'] for r in seventh['published']]==item['seventh_published']
                assert sorted(map(int,seventh['numbered_holds']))==item['seventh_held']
                assert all(seventh['numbered_holds'].values())
                assert set(item['seventh_published'])|set(map(int,seventh['numbered_holds']))==set(range(lo7,hi7+1))
                seventh_qs=[q for q in all_qs if lo7<=q['no']<=hi7]
                assert sha(canon(seventh_qs))==seventh['batch_questions_sha256']
                for q,row in zip(seventh_qs,seventh['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['seventh_keys'][n-lo7])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==7
                    assert q['sourcePages']==[7] and q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            eighth = None
            if item['eighth_audit']:
                eighth = json.loads((ROOT/'review-data'/item['eighth_audit']).read_text())
                lo8,hi8=eighth['source_question_span']
                assert lo8==(hi7+1 if seventh else hi5+1) and len(item['eighth_keys'])==hi8-lo8+1
                assert eighth['source_pdf']==item['source'] and eighth['source_sha256']==item['source_sha']
                assert eighth['chapter']==item['chapter'] and eighth['bank_file']==item['bank']
                assert eighth['source_render_manifest_git_blob_sha']==item['manifest']
                assert eighth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                if item['page']==1: assert eighth['source_page_render_sha256']==audit['printed_key_render_sha256']
                assert eighth['verified_printed_keys']=={str(n):item['eighth_keys'][n-lo8] for n in range(lo8,hi8+1)}
                assert [r['printed_question'] for r in eighth['published']]==item['eighth_published']
                assert sorted(map(int,eighth['numbered_holds']))==item['eighth_held']
                assert all(eighth['numbered_holds'].values())
                assert set(item['eighth_published'])|set(map(int,eighth['numbered_holds']))==set(range(lo8,hi8+1))
                eighth_qs=[q for q in all_qs if lo8<=q['no']<=hi8]
                assert sha(canon(eighth_qs))==eighth['batch_questions_sha256']
                for q,row in zip(eighth_qs,eighth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['eighth_keys'][n-lo8])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==eighth['source_pdf_page']
                    assert q['sourcePages']==[eighth['source_pdf_page']]
                    assert q['img']==([eighth['figures'][str(n)]['ref']] if str(n) in eighth.get('figures',{}) else [])
                    assert q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                if 'figures' in eighth:
                    assert set(map(int,eighth['figures']))=={59,61,62}
                    for n,box in ((59,[195,548,1050,630]),(61,[350,908,1080,1070]),(62,[1005,1135,1210,1335])):
                        fig=eighth['figures'][str(n)]
                        assert fig['source_page']==103 and fig['source_crop_xyxy']==box
                        raw=(ROOT/'images'/fig['ref']).read_bytes()
                        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            ninth = None
            if item['ninth_audit']:
                ninth = json.loads((ROOT/'review-data'/item['ninth_audit']).read_text())
                lo9,hi9=ninth['source_question_span']
                assert lo9==hi8+1 and len(item['ninth_keys'])==hi9-lo9+1
                assert ninth['source_pdf']==item['source'] and ninth['source_sha256']==item['source_sha']
                assert ninth['chapter']==item['chapter'] and ninth['bank_file']==item['bank']
                assert ninth['source_render_manifest_git_blob_sha']==item['manifest']
                assert ninth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert ninth['preceding_page']==103 and ninth['preceding_page_render_sha256']==eighth['source_page_render_sha256']
                assert ninth['verified_printed_keys']=={str(n):item['ninth_keys'][n-lo9] for n in range(lo9,hi9+1)}
                assert [r['printed_question'] for r in ninth['published']]==item['ninth_published']
                assert sorted(map(int,ninth['numbered_holds']))==item['ninth_held']
                assert all(ninth['numbered_holds'].values())
                assert set(item['ninth_published'])|set(map(int,ninth['numbered_holds']))==set(range(lo9,hi9+1))
                ninth_qs=[q for q in all_qs if lo9<=q['no']<=hi9]
                assert sha(canon(ninth_qs))==ninth['batch_questions_sha256']
                for q,row in zip(ninth_qs,ninth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['ninth_keys'][n-lo9])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']
                    assert q['sourcePages']==row['pdf_pages']==([103,104] if n==64 else [104])
                    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            tenth = None
            if item['tenth_audit']:
                tenth=json.loads((ROOT/'review-data'/item['tenth_audit']).read_text())
                lo10,hi10=tenth['source_question_span']
                assert lo10==hi9+1 and len(item['tenth_keys'])==hi10-lo10+1
                assert tenth['source_pdf']==item['source'] and tenth['source_sha256']==item['source_sha']
                assert tenth['chapter']==item['chapter'] and tenth['bank_file']==item['bank']
                assert tenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert tenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert tenth['preceding_page']==104 and tenth['preceding_page_render_sha256']==ninth['source_page_render_sha256']
                assert tenth['verified_printed_keys']=={str(n):item['tenth_keys'][n-lo10] for n in range(lo10,hi10+1)}
                assert [r['printed_question'] for r in tenth['published']]==item['tenth_published']
                assert sorted(map(int,tenth['numbered_holds']))==item['tenth_held']
                assert set(item['tenth_published'])|set(map(int,tenth['numbered_holds']))==set(range(lo10,hi10+1))
                tenth_qs=[q for q in all_qs if lo10<=q['no']<=hi10]
                assert sha(canon(tenth_qs))==tenth['batch_questions_sha256']
                for q,row in zip(tenth_qs,tenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['tenth_keys'][n-lo10])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']
                    assert q['sourcePages']==row['pdf_pages']==([104,105] if n==68 else [105])
                    assert q['img']==([tenth['figures'][str(n)]['ref']] if str(n) in tenth['figures'] else [])
                    assert q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                for n,page,box in ((68,104,[335,850,625,1510]),(70,105,[830,250,1175,472]),
                                   (71,105,[420,500,850,675]),(72,105,[425,748,840,1050])):
                    fig=tenth['figures'][str(n)]
                    assert fig['source_page']==page and fig['source_crop_xyxy']==box
                    raw=(ROOT/'images'/fig['ref']).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            eleventh = None
            if item['eleventh_audit']:
                eleventh=json.loads((ROOT/'review-data'/item['eleventh_audit']).read_text())
                lo11,hi11=eleventh['source_question_span']
                assert lo11==hi10+1 and len(item['eleventh_keys'])==hi11-lo11+1
                assert eleventh['source_pdf']==item['source'] and eleventh['source_sha256']==item['source_sha']
                assert eleventh['chapter']==item['chapter'] and eleventh['bank_file']==item['bank']
                assert eleventh['source_render_manifest_git_blob_sha']==item['manifest']
                assert eleventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert eleventh['preceding_page']==105 and eleventh['preceding_page_render_sha256']==tenth['source_page_render_sha256']
                assert eleventh['verified_printed_keys']=={str(n):item['eleventh_keys'][n-lo11] for n in range(lo11,hi11+1)}
                assert [r['printed_question'] for r in eleventh['published']]==item['eleventh_published']
                assert sorted(map(int,eleventh['numbered_holds']))==item['eleventh_held']
                assert set(item['eleventh_published'])|set(map(int,eleventh['numbered_holds']))==set(range(lo11,hi11+1))
                eleventh_qs=[q for q in all_qs if lo11<=q['no']<=hi11]
                assert sha(canon(eleventh_qs))==eleventh['batch_questions_sha256']
                for q,row in zip(eleventh_qs,eleventh['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['eleventh_keys'][n-lo11])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']
                    assert q['sourcePages']==row['pdf_pages']==([105,106] if n==73 else [106])
                    assert q['img']==([eleventh['figures'][str(n)]['ref']] if str(n) in eleventh['figures'] else [])
                    assert q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                for n,page,box in ((73,105,[360,1250,995,1500]),(74,106,[350,225,920,448]),
                                   (75,106,[295,600,1055,945])):
                    fig=eleventh['figures'][str(n)]
                    assert fig['source_page']==page and fig['source_crop_xyxy']==box
                    raw=(ROOT/'images'/fig['ref']).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            twelfth = None
            if item['twelfth_audit']:
                twelfth=json.loads((ROOT/'review-data'/item['twelfth_audit']).read_text())
                lo12,hi12=twelfth['source_question_span']
                assert lo12==hi11+1 and len(item['twelfth_keys'])==hi12-lo12+1
                assert twelfth['source_pdf']==item['source'] and twelfth['source_sha256']==item['source_sha']
                assert twelfth['chapter']==item['chapter'] and twelfth['bank_file']==item['bank']
                assert twelfth['source_render_manifest_git_blob_sha']==item['manifest']
                assert twelfth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert twelfth['verified_printed_keys']=={str(n):item['twelfth_keys'][n-lo12] for n in range(lo12,hi12+1)}
                assert [r['printed_question'] for r in twelfth['published']]==item['twelfth_published']
                assert sorted(map(int,twelfth['numbered_holds']))==item['twelfth_held']
                assert set(item['twelfth_published'])|set(map(int,twelfth['numbered_holds']))==set(range(lo12,hi12+1))
                twelfth_qs=[q for q in all_qs if lo12<=q['no']<=hi12]
                assert sha(canon(twelfth_qs))==twelfth['batch_questions_sha256']
                for q,row in zip(twelfth_qs,twelfth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['twelfth_keys'][n-lo12])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==107
                    assert q['sourcePages']==[107] and q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            thirteenth = None
            if item['thirteenth_audit']:
                thirteenth=json.loads((ROOT/'review-data'/item['thirteenth_audit']).read_text())
                lo13,hi13=thirteenth['source_question_span']
                assert lo13==hi12+1 and len(item['thirteenth_keys'])==hi13-lo13+1
                assert thirteenth['source_pdf']==item['source'] and thirteenth['source_sha256']==item['source_sha']
                assert thirteenth['chapter']==item['chapter'] and thirteenth['bank_file']==item['bank']
                assert thirteenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert thirteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert thirteenth['preceding_page']==107 and thirteenth['preceding_page_render_sha256']==twelfth['source_page_render_sha256']
                assert thirteenth['verified_printed_keys']=={str(n):item['thirteenth_keys'][n-lo13] for n in range(lo13,hi13+1)}
                assert [r['printed_question'] for r in thirteenth['published']]==item['thirteenth_published']
                assert sorted(map(int,thirteenth['numbered_holds']))==item['thirteenth_held']
                assert all(thirteenth['numbered_holds'].values())
                assert set(item['thirteenth_published'])|set(map(int,thirteenth['numbered_holds']))==set(range(lo13,hi13+1))
                thirteenth_qs=[q for q in all_qs if lo13<=q['no']<=hi13]
                assert sha(canon(thirteenth_qs))==thirteenth['batch_questions_sha256']
                for q,row in zip(thirteenth_qs,thirteenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['thirteenth_keys'][n-lo13])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']
                    assert q['sourcePages']==row['pdf_pages']==([107,108] if n==96 else [108])
                    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            fourteenth = None
            if item['fourteenth_audit']:
                fourteenth=json.loads((ROOT/'review-data'/item['fourteenth_audit']).read_text())
                lo14,hi14=fourteenth['source_question_span']
                assert lo14==hi13+1 and len(item['fourteenth_keys'])==hi14-lo14+1
                assert fourteenth['source_pdf']==item['source'] and fourteenth['source_sha256']==item['source_sha']
                assert fourteenth['chapter']==item['chapter'] and fourteenth['bank_file']==item['bank']
                assert fourteenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert fourteenth['printed_key_pdf_page']==item['keypage']
                assert fourteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert fourteenth['source_pdf_pages']==[109,110]
                assert fourteenth['verified_printed_keys']=={str(n):item['fourteenth_keys'][n-lo14] for n in range(lo14,hi14+1)}
                assert [r['printed_question'] for r in fourteenth['published']]==item['fourteenth_published']
                assert sorted(map(int,fourteenth['numbered_holds']))==item['fourteenth_held']
                assert set(item['fourteenth_published'])|set(map(int,fourteenth['numbered_holds']))==set(range(lo14,hi14+1))
                fourteenth_qs=[q for q in all_qs if lo14<=q['no']<=hi14]
                assert sha(canon(fourteenth_qs))==fourteenth['batch_questions_sha256']
                for q,row in zip(fourteenth_qs,fourteenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['fourteenth_keys'][n-lo14])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==(109 if n<=114 else 110)
                    assert q['sourcePages']==row['pdf_pages']==([109,110] if n==114 else [q['sourcePage']])
                    assert q['img']==([fourteenth['figure']['ref']] if n==109 else [])
                    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and all(q['o'])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                fig=fourteenth['figure']
                assert fig['printed_question']==109 and fig['source_page']==109
                assert fig['source_crop_xyxy']==[150,712,1220,1031]
                raw=(ROOT/'images'/fig['ref']).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            fifteenth = None
            if item['fifteenth_audit']:
                fifteenth=json.loads((ROOT/'review-data'/item['fifteenth_audit']).read_text())
                lo15,hi15=fifteenth['source_question_span']
                assert lo15==hi14+1 and len(item['fifteenth_keys'])==hi15-lo15+1
                assert fifteenth['source_pdf']==item['source'] and fifteenth['source_sha256']==item['source_sha']
                assert fifteenth['chapter']==item['chapter'] and fifteenth['bank_file']==item['bank']
                assert fifteenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert fifteenth['printed_key_pdf_page']==item['keypage']
                assert fifteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert fifteenth['source_pdf_pages']==[110,111]
                assert fifteenth['verified_printed_keys']=={str(n):item['fifteenth_keys'][n-lo15] for n in range(lo15,hi15+1)}
                assert [r['printed_question'] for r in fifteenth['published']]==item['fifteenth_published']
                assert sorted(map(int,fifteenth['numbered_holds']))==item['fifteenth_held']
                assert all(fifteenth['numbered_holds'].values())
                assert set(item['fifteenth_published'])|set(map(int,fifteenth['numbered_holds']))==set(range(lo15,hi15+1))
                fifteenth_qs=[q for q in all_qs if lo15<=q['no']<=hi15]
                assert sha(canon(fifteenth_qs))==fifteenth['batch_questions_sha256']
                for q,row in zip(fifteenth_qs,fifteenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['fifteenth_keys'][n-lo15])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==(110 if n<=124 else 111)
                    assert q['sourcePages']==row['pdf_pages']==([110,111] if n==124 else [q['sourcePage']])
                    assert q['img']==([fifteenth['figures'][str(n)]['ref']] if str(n) in fifteenth['figures'] else [])
                    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and all(q['o'])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                for n,page,box in ((122,110,[555,778,834,996]),(124,110,[188,1130,1145,1396]),
                                   (125,111,[485,160,895,555])):
                    fig=fifteenth['figures'][str(n)]
                    assert fig['printed_question']==n and fig['source_page']==page
                    assert fig['source_crop_xyxy']==box
                    raw=(ROOT/'images'/fig['ref']).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            sixteenth = None
            if item['sixteenth_audit']:
                sixteenth=json.loads((ROOT/'review-data'/item['sixteenth_audit']).read_text())
                lo16,hi16=sixteenth['source_question_span']
                assert lo16==hi15+1 and len(item['sixteenth_keys'])==hi16-lo16+1
                assert sixteenth['source_pdf']==item['source'] and sixteenth['source_sha256']==item['source_sha']
                assert sixteenth['chapter']==item['chapter'] and sixteenth['bank_file']==item['bank']
                assert sixteenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert sixteenth['printed_key_pdf_page']==item['keypage']
                assert sixteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert sixteenth['source_pdf_page']==112
                assert sixteenth['verified_printed_keys']=={str(n):item['sixteenth_keys'][n-lo16] for n in range(lo16,hi16+1)}
                assert [r['printed_question'] for r in sixteenth['published']]==item['sixteenth_published']
                assert sorted(map(int,sixteenth['numbered_holds']))==item['sixteenth_held']
                assert all(sixteenth['numbered_holds'].values())
                assert set(item['sixteenth_published'])|set(map(int,sixteenth['numbered_holds']))==set(range(lo16,hi16+1))
                sixteenth_qs=[q for q in all_qs if lo16<=q['no']<=hi16]
                assert sha(canon(sixteenth_qs))==sixteenth['batch_questions_sha256']
                for q,row in zip(sixteenth_qs,sixteenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['sixteenth_keys'][n-lo16])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==112
                    assert q['sourcePages']==[112] and len(q['o'])==4 and all(q['o'])
                    assert q['img']==([sixteenth['figure']['ref']] if n==143 else [])
                    assert q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                fig=sixteenth['figure']
                assert fig['printed_question']==143 and fig['source_page']==112
                assert fig['source_crop_xyxy']==[165,810,1185,895]
                raw=(ROOT/'images'/fig['ref']).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            seventeenth = None
            if item['seventeenth_audit']:
                seventeenth=json.loads((ROOT/'review-data'/item['seventeenth_audit']).read_text())
                lo17,hi17=seventeenth['source_question_span']
                assert lo17==hi16+1 and len(item['seventeenth_keys'])==hi17-lo17+1
                assert seventeenth['source_pdf']==item['source'] and seventeenth['source_sha256']==item['source_sha']
                assert seventeenth['chapter']==item['chapter'] and seventeenth['bank_file']==item['bank']
                assert seventeenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert seventeenth['printed_key_pdf_page']==item['keypage']
                assert seventeenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert seventeenth['source_pdf_page']==113
                assert seventeenth['preceding_page']==112 and seventeenth['preceding_page_render_sha256']==sixteenth['source_page_render_sha256']
                assert seventeenth['verified_printed_keys']=={str(n):item['seventeenth_keys'][n-lo17] for n in range(lo17,hi17+1)}
                assert [r['printed_question'] for r in seventeenth['published']]==item['seventeenth_published']
                assert sorted(map(int,seventeenth['numbered_holds']))==item['seventeenth_held']
                assert all(seventeenth['numbered_holds'].values())
                assert set(item['seventeenth_published'])|set(map(int,seventeenth['numbered_holds']))==set(range(lo17,hi17+1))
                seventeenth_qs=[q for q in all_qs if lo17<=q['no']<=hi17]
                assert sha(canon(seventeenth_qs))==seventeenth['batch_questions_sha256']
                for q,row in zip(seventeenth_qs,seventeenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['seventeenth_keys'][n-lo17])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==113
                    assert q['sourcePages']==[113] and q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert len(q['o'])==4 and all(q['o'])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            eighteenth = None
            if item['eighteenth_audit']:
                eighteenth=json.loads((ROOT/'review-data'/item['eighteenth_audit']).read_text())
                lo18,hi18=eighteenth['source_question_span']
                assert lo18==hi17+1 and len(item['eighteenth_keys'])==hi18-lo18+1
                assert eighteenth['source_pdf']==item['source'] and eighteenth['source_sha256']==item['source_sha']
                assert eighteenth['chapter']==item['chapter'] and eighteenth['bank_file']==item['bank']
                assert eighteenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert eighteenth['printed_key_pdf_page']==item['keypage']
                assert eighteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert eighteenth['source_pdf_page']==114
                assert eighteenth['verified_printed_keys']=={str(n):item['eighteenth_keys'][n-lo18] for n in range(lo18,hi18+1)}
                assert [r['printed_question'] for r in eighteenth['published']]==item['eighteenth_published']
                assert sorted(map(int,eighteenth['numbered_holds']))==item['eighteenth_held']
                assert all(eighteenth['numbered_holds'].values())
                assert set(item['eighteenth_published'])|set(map(int,eighteenth['numbered_holds']))==set(range(lo18,hi18+1))
                eighteenth_qs=[q for q in all_qs if lo18<=q['no']<=hi18]
                assert sha(canon(eighteenth_qs))==eighteenth['batch_questions_sha256']
                for q,row in zip(eighteenth_qs,eighteenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['eighteenth_keys'][n-lo18])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==114
                    assert q['sourcePages']==[114] and len(q['o'])==4 and all(q['o'])
                    assert q['img']==([eighteenth['figure']['ref']] if n==175 else [])
                    assert q['optionImages']==[[],[],[],[]]
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                fig=eighteenth['figure']
                assert fig['printed_question']==175 and fig['source_page']==114
                assert fig['source_crop_xyxy']==[175,1058,1155,1093]
                raw=(ROOT/'images'/fig['ref']).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            nineteenth = None
            if item['nineteenth_audit']:
                nineteenth=json.loads((ROOT/'review-data'/item['nineteenth_audit']).read_text())
                lo19,hi19=nineteenth['source_question_span']
                assert lo19==hi18+1 and len(item['nineteenth_keys'])==hi19-lo19+1
                assert nineteenth['source_pdf']==item['source'] and nineteenth['source_sha256']==item['source_sha']
                assert nineteenth['chapter']==item['chapter'] and nineteenth['bank_file']==item['bank']
                assert nineteenth['source_render_manifest_git_blob_sha']==item['manifest']
                assert nineteenth['printed_key_pdf_page']==item['keypage']
                assert nineteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert nineteenth['source_pdf_page']==115
                assert nineteenth['preceding_page']==114 and nineteenth['preceding_page_render_sha256']==eighteenth['source_page_render_sha256']
                assert nineteenth['verified_printed_keys']=={str(n):item['nineteenth_keys'][n-lo19] for n in range(lo19,hi19+1)}
                assert [r['printed_question'] for r in nineteenth['published']]==item['nineteenth_published']
                assert sorted(map(int,nineteenth['numbered_holds']))==item['nineteenth_held']
                assert all(nineteenth['numbered_holds'].values())
                assert set(item['nineteenth_published'])|set(map(int,nineteenth['numbered_holds']))==set(range(lo19,hi19+1))
                nineteenth_qs=[q for q in all_qs if lo19<=q['no']<=hi19]
                assert sha(canon(nineteenth_qs))==nineteenth['batch_questions_sha256']
                for q,row in zip(nineteenth_qs,nineteenth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['nineteenth_keys'][n-lo19])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==(114 if n==177 else 115)
                    assert q['sourcePages']==row['pdf_pages']==([114,115] if n==177 else [115])
                    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert len(q['o'])==4 and all(q['o'])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            twentieth = None
            if item['twentieth_audit']:
                twentieth=json.loads((ROOT/'review-data'/item['twentieth_audit']).read_text())
                lo20,hi20=twentieth['source_question_span']
                assert lo20==hi19+1 and len(item['twentieth_keys'])==hi20-lo20+1
                assert twentieth['source_pdf']==item['source'] and twentieth['source_sha256']==item['source_sha']
                assert twentieth['chapter']==item['chapter'] and twentieth['bank_file']==item['bank']
                assert twentieth['source_render_manifest_git_blob_sha']==item['manifest']
                assert twentieth['printed_key_pdf_page']==item['keypage']
                assert twentieth['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert twentieth['source_pdf_page']==116
                assert twentieth['verified_printed_keys']=={str(n):item['twentieth_keys'][n-lo20] for n in range(lo20,hi20+1)}
                assert [r['printed_question'] for r in twentieth['published']]==item['twentieth_published']
                assert sorted(map(int,twentieth['numbered_holds']))==item['twentieth_held']
                assert all(twentieth['numbered_holds'].values())
                assert set(item['twentieth_published'])|set(map(int,twentieth['numbered_holds']))==set(range(lo20,hi20+1))
                twentieth_qs=[q for q in all_qs if lo20<=q['no']<=hi20]
                assert sha(canon(twentieth_qs))==twentieth['batch_questions_sha256']
                for q,row in zip(twentieth_qs,twentieth['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['twentieth_keys'][n-lo20])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==116
                    assert q['sourcePages']==[116] and q['img']==[] and q['optionImages']==[[],[],[],[]]
                    assert len(q['o'])==4 and all(q['o'])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
            twenty_first = None
            if item['twenty_first_audit']:
                twenty_first=json.loads((ROOT/'review-data'/item['twenty_first_audit']).read_text())
                lo21,hi21=twenty_first['source_question_span']
                assert lo21==hi20+1 and len(item['twenty_first_keys'])==hi21-lo21+1
                assert twenty_first['source_pdf']==item['source'] and twenty_first['source_sha256']==item['source_sha']
                assert twenty_first['chapter']==item['chapter'] and twenty_first['bank_file']==item['bank']
                assert twenty_first['source_render_manifest_git_blob_sha']==item['manifest']
                assert twenty_first['printed_key_pdf_page']==item['keypage']
                assert twenty_first['printed_key_render_sha256']==audit['printed_key_render_sha256']
                assert twenty_first['source_pdf_pages']==[116,117,118,119]
                assert twenty_first['verified_printed_keys']=={str(n):item['twenty_first_keys'][n-lo21] for n in range(lo21,hi21+1)}
                assert [r['printed_question'] for r in twenty_first['published']]==item['twenty_first_published']
                assert sorted(map(int,twenty_first['numbered_holds']))==item['twenty_first_held']
                assert all(twenty_first['numbered_holds'].values())
                assert set(item['twenty_first_published'])|set(map(int,twenty_first['numbered_holds']))==set(range(lo21,hi21+1))
                twenty_first_qs=[q for q in all_qs if lo21<=q['no']<=hi21]
                assert sha(canon(twenty_first_qs))==twenty_first['batch_questions_sha256']
                for q,row in zip(twenty_first_qs,twenty_first['published']):
                    n=q['no']
                    assert q['id']==q['qKey']==row['id']==f'{item["id_prefix"]}-q{n:03}'
                    assert q['a']==row['printed_key']==ord(item['twenty_first_keys'][n-lo21])-96
                    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
                    assert q['c']==item['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
                    assert q['sourcePdf']==item['source'] and q['sourcePage']==row['pdf_page']==(117 if n<=219 else 118 if n<=226 else 119)
                    assert q['sourcePages']==row['pdf_pages']==[q['sourcePage']]
                    assert q['img']==([twenty_first['figure']['ref']] if n==225 else [])
                    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and all(q['o'])
                    assert sha(q['q'].encode())==row['stem_sha256']
                    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
                fig=twenty_first['figure']
                assert fig['printed_question']==225 and fig['source_page']==118
                assert fig['source_crop_xyxy']==[130,1015,1110,1290]
                raw=(ROOT/'images'/fig['ref']).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
            all_holds=item['held']+item['second_held']+item['third_held']+list(map(int,fourth['numbered_holds']))
            if fifth: all_holds+=list(map(int,fifth['numbered_holds']))
            if sixth: all_holds+=list(map(int,sixth['numbered_holds']))
            if seventh: all_holds+=list(map(int,seventh['numbered_holds']))
            if eighth: all_holds+=list(map(int,eighth['numbered_holds']))
            if ninth: all_holds+=list(map(int,ninth['numbered_holds']))
            if tenth: all_holds+=list(map(int,tenth['numbered_holds']))
            if eleventh: all_holds+=list(map(int,eleventh['numbered_holds']))
            if twelfth: all_holds+=list(map(int,twelfth['numbered_holds']))
            if thirteenth: all_holds+=list(map(int,thirteenth['numbered_holds']))
            if fourteenth: all_holds+=list(map(int,fourteenth['numbered_holds']))
            if fifteenth: all_holds+=list(map(int,fifteenth['numbered_holds']))
            if sixteenth: all_holds+=list(map(int,sixteenth['numbered_holds']))
            if seventeenth: all_holds+=list(map(int,seventeenth['numbered_holds']))
            if eighteenth: all_holds+=list(map(int,eighteenth['numbered_holds']))
            if nineteenth: all_holds+=list(map(int,nineteenth['numbered_holds']))
            if twentieth: all_holds+=list(map(int,twentieth['numbered_holds']))
            if twenty_first: all_holds+=list(map(int,twenty_first['numbered_holds']))
            assert sorted(all_holds+[q['no'] for q in all_qs])==list(range(1,hi21+1 if twenty_first else hi20+1 if twentieth else hi19+1 if nineteenth else hi18+1 if eighteenth else hi17+1 if seventeenth else hi16+1 if sixteenth else hi15+1 if fifteenth else hi14+1 if fourteenth else hi13+1 if thirteenth else hi12+1 if twelfth else hi11+1 if eleventh else hi10+1 if tenth else hi9+1 if ninth else hi8+1 if eighth else hi7+1 if seventh else hi6+1 if sixth else hi5+1 if fifth else hi4+1))
        else:
            assert sorted(item['held']+item['second_held']+item['third_held']+
                          [q['no'] for q in all_qs])==list(range(1,hi3+1))
        source_dir = ROOT / 'source-pdfs/dr-ali-review' / f'volume-{1 if item["page"] == 98 else 2}-review-{98 if item["page"] == 98 else 1}-{120 if item["page"] == 98 else 8}'
        renders = [(item['page'], audit['source_page_render_sha256']),
                   (item['keypage'], audit['printed_key_render_sha256']),
                   (second['source_pdf_page'], second['source_page_render_sha256']),
                   (third['source_pdf_page'], third['source_page_render_sha256'])]
        if 'preceding_page' in second:
            renders.append((second['preceding_page'], second['preceding_page_render_sha256']))
        if 'preceding_page' in third:
            renders.append((third['preceding_page'], third['preceding_page_render_sha256']))
        if fourth:
            renders.append((fourth['source_pdf_page'], fourth['source_page_render_sha256']))
        if item['fifth_audit']:
            renders.append((fifth['source_pdf_page'],fifth['source_page_render_sha256']))
        if item['sixth_audit']:
            renders.append((sixth['source_pdf_page'],sixth['source_page_render_sha256']))
        if item['seventh_audit']:
            renders.append((seventh['source_pdf_page'],seventh['source_page_render_sha256']))
        if item['eighth_audit']:
            renders.append((eighth['source_pdf_page'],eighth['source_page_render_sha256']))
        if item['ninth_audit']:
            renders.append((ninth['source_pdf_page'],ninth['source_page_render_sha256']))
        if item['tenth_audit']:
            renders.append((tenth['source_pdf_page'],tenth['source_page_render_sha256']))
        if item['eleventh_audit']:
            renders.append((eleventh['source_pdf_page'],eleventh['source_page_render_sha256']))
        if item['twelfth_audit']:
            renders.append((twelfth['source_pdf_page'],twelfth['source_page_render_sha256']))
        if item['thirteenth_audit']:
            renders.append((thirteenth['source_pdf_page'],thirteenth['source_page_render_sha256']))
        if item['fourteenth_audit']:
            renders.extend((int(page),expected) for page,expected in fourteenth['source_page_render_sha256'].items())
        if item['fifteenth_audit']:
            renders.extend((int(page),expected) for page,expected in fifteenth['source_page_render_sha256'].items())
        if item['sixteenth_audit']:
            renders.append((sixteenth['source_pdf_page'],sixteenth['source_page_render_sha256']))
        if item['seventeenth_audit']:
            renders.append((seventeenth['source_pdf_page'],seventeenth['source_page_render_sha256']))
        if item['eighteenth_audit']:
            renders.append((eighteenth['source_pdf_page'],eighteenth['source_page_render_sha256']))
        if item['nineteenth_audit']:
            renders.append((nineteenth['source_pdf_page'],nineteenth['source_page_render_sha256']))
        if item['twentieth_audit']:
            renders.append((twentieth['source_pdf_page'],twentieth['source_page_render_sha256']))
        if item['twenty_first_audit']:
            renders.extend((int(page),digest) for page,digest in twenty_first['source_page_render_sha256'].items())
        for page, expected in renders:
            render = source_dir / f'pdf-page-{page:04}.jpg'
            if render.exists():
                assert sha(render.read_bytes()) == expected
    report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
    assert '207 additional source/key/figure-reviewed cards and 25 numbered holds' in report
    assert '45 source/key-reviewed cards and 27 numbered holds' in report
    assert 'not a declaration that either whole PDF is published' in report
    print('PASS Dr. Ali two-volume starts: V1 Morphology 207+25 holds; V2 Reproduction 45+27 holds; source/key/figure SHA pinned; PDFs incomplete')


if __name__ == '__main__':
    main()
