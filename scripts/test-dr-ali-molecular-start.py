#!/usr/bin/env python3
"""Guard the source-checked beginning of Dr. Ali Volume 2 Chapter 6."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-molecular-basis-of-inheritance-dr-ali-ex1.json'
bank = json.loads((ROOT / 'data' / name).read_text())
audit = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q1-13.json').read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_sha = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
page_sha = '5a38fcca3320e4f87d89bb991de875c7908c8d8221c76e5be37e0b34bc04ccd2'
key_sha = '13c74953b846eaf0dfc747838abc9ecb3c5725956e859abc9b9b19d2d083b2fd'
keys = dict(zip(map(str, range(1, 14)), 'ccbaddddbacba'))
assert len(keys) == 13
assert bank['sourceId'] == 'dr-ali' and bank['chapter'] == 'Molecular Basis of Inheritance'
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 6 · source-reviewed (Q1–Q377; 89 holds excluded)'
assert bank['sourcePdf'] == audit['source_pdf'] == source and audit['source_sha256'] == source_sha
assert audit['source_render_manifest_git_blob_sha'] == '5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit['key_render_manifest_git_blob_sha'] == 'ea0b92c7d69292f4803707e1fc9b13453d682260'
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_question_span'] == [1, 13] and audit['source_pdf_pages'] == [109]
assert audit['source_page_render_sha256'] == {'109': page_sha}
assert audit['printed_key_pdf_page'] == 149 and audit['printed_key_render_sha256'] == key_sha
assert audit['verified_printed_keys'] == keys
assert list(audit['numbered_holds']) == ['1', '6', '11'] and all(audit['numbered_holds'].values())
assert audit['figures'] == {}
questions = bank['questions']
assert [q['no'] for q in questions] == [n for n in range(1, 378) if n not in (1, 6, 11, 17, 27, 28, 29, 30, 33, 34, 44, 46, 50, 56, 57, 61, 64, 66, 69, 89, 99, 100, 105, 107, 114, 116, 117, 120, 128, 129, 133, 134, 138, 140, 141, 144, 146, 154, 156, 158, 164, 173, 175, 176, 183, 187, 189, 191, 198, 202, 214, 217, 219, 220, 223, 225, 239, 242, 244, 247, 249, 252, 253, 258, 259, 268, 270, 283, 290, 291, 294, 299, 300, 301, 302, 326, 331, 340, 343, 346, 347, 348, 350, 354, 364, 369, 375, 376, 377)]
assert sha(canon([q for q in questions if q['no'] <= 13])) == audit['batch_questions_sha256'] == '2e5f8bdc8b22365bc2cae53e50f89d17afaac633069b473e0c20bb4d3b1f871e'
first_batch = [q for q in questions if q['no'] <= 13]
assert [r['printed_question'] for r in audit['published']] == [q['no'] for q in first_batch]
for q, row in zip(first_batch, audit['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'mbi-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[str(n)]) - 96
    assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 109
    assert q['sourcePages'] == row['pdf_pages'] == [109]
    assert q['img'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest, folder in [(109, page_sha, 'volume-2-review-94-109'), (149, key_sha, 'volume-2-review-142-149')]:
    render = ROOT / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
# Next original page, with individually excluded damaged/key-conflicted cells.
audit2 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q14-30.json').read_text())
keys2 = dict(zip(map(str, range(14, 31)), 'dbcbaabdacdddacab'))
second_batch = [q for q in questions if 14 <= q['no'] <= 30]
assert len(keys2)==17 and [q['no'] for q in second_batch]==[n for n in range(14,31) if n not in (17,27,28,29,30)]
assert audit2['chapter']==bank['chapter'] and audit2['bank_file']==name
assert audit2['source_pdf']==source and audit2['source_sha256']==source_sha
assert audit2['source_render_manifest_git_blob_sha']=='2a091fcea4518c9c924080713b98eaaa96b25409'
assert audit2['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit2['source_question_span']==[14,30] and audit2['source_pdf_pages']==[110]
assert audit2['source_page_render_sha256']=={'110':'43c1a300208b83d2b8e76138e21518f60e73689ec12d8371f36cddf187a20040'}
assert audit2['printed_key_pdf_page']==149 and audit2['printed_key_render_sha256']==key_sha
assert audit2['verified_printed_keys']==keys2
assert list(audit2['numbered_holds'])==['17','27','28','29','30'] and all(audit2['numbered_holds'].values())
assert audit2['figures']=={}
assert sha(canon(second_batch))==audit2['batch_questions_sha256']=='983a43ffcfd4f512e19957ef5088c54e7940153b274c6b4e3b14678d7716e901'
assert [r['printed_question'] for r in audit2['published']]==[q['no'] for q in second_batch]
for q,row in zip(second_batch,audit2['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==110 and q['sourcePages']==row['pdf_pages']==[110]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render110=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0110.jpg'
if render110.exists(): assert sha(render110.read_bytes())==audit2['source_page_render_sha256']['110']
audit3 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q31-47.json').read_text())
keys3 = dict(zip(map(str, range(31, 48)), 'bbdbbbbbacbbacddb'))
third_batch = [q for q in questions if 31 <= q['no'] <= 47]
assert len(keys3)==17 and [q['no'] for q in third_batch]==[n for n in range(31,48) if n not in (33,34,44,46)]
assert audit3['chapter']==bank['chapter'] and audit3['bank_file']==name
assert audit3['source_pdf']==source and audit3['source_sha256']==source_sha
assert audit3['source_render_manifest_git_blob_sha']==audit2['source_render_manifest_git_blob_sha']
assert audit3['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit3['source_question_span']==[31,47] and audit3['source_pdf_pages']==[111]
assert audit3['source_page_render_sha256']=={'111':'f1f3281c9d06aa200ba05f5e25bbea7e5d5ffec5363aa292339935bd0c774bcf'}
assert audit3['printed_key_pdf_page']==149 and audit3['printed_key_render_sha256']==key_sha
assert audit3['verified_printed_keys']==keys3
assert list(audit3['numbered_holds'])==['33','34','44','46'] and all(audit3['numbered_holds'].values())
assert audit3['figures']=={}
assert sha(canon(third_batch))==audit3['batch_questions_sha256']=='c2f52a0b10c3eecb2efddf21c8458f137192aadce87f4a5ed52608f0e059cdc7'
assert [r['printed_question'] for r in audit3['published']]==[q['no'] for q in third_batch]
for q,row in zip(third_batch,audit3['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==111 and q['sourcePages']==row['pdf_pages']==[111]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render111=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0111.jpg'
if render111.exists(): assert sha(render111.read_bytes())==audit3['source_page_render_sha256']['111']
audit4 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q48-65.json').read_text())
keys4 = dict(zip(map(str, range(48, 66)), 'bcdcadddbbcdcabbbc'))
fourth_batch = [q for q in questions if 48 <= q['no'] <= 65]
assert len(keys4)==18 and [q['no'] for q in fourth_batch]==[n for n in range(48,66) if n not in (50,56,57,61,64)]
assert audit4['chapter']==bank['chapter'] and audit4['bank_file']==name
assert audit4['source_pdf']==source and audit4['source_sha256']==source_sha
assert audit4['source_render_manifest_git_blob_sha']==audit2['source_render_manifest_git_blob_sha']
assert audit4['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit4['source_question_span']==[48,65] and audit4['source_pdf_pages']==[112]
assert audit4['source_page_render_sha256']=={'112':'8a390e1796c51062c5cff2a76e2f74fbdd72861a47b5a69fb3dea13c10bc6f24'}
assert audit4['printed_key_pdf_page']==149 and audit4['printed_key_render_sha256']==key_sha
assert audit4['verified_printed_keys']==keys4
assert list(audit4['numbered_holds'])==['50','56','57','61','64'] and all(audit4['numbered_holds'].values())
assert audit4['figures']=={}
assert sha(canon(fourth_batch))==audit4['batch_questions_sha256']=='2524af73ec0db0ecf47a6e9d143c8bfbaac09580cfbcd0749de26b8fc802c1fe'
assert [r['printed_question'] for r in audit4['published']]==[q['no'] for q in fourth_batch]
for q,row in zip(fourth_batch,audit4['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==112 and q['sourcePages']==row['pdf_pages']==[112]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render112=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0112.jpg'
if render112.exists(): assert sha(render112.read_bytes())==audit4['source_page_render_sha256']['112']
audit5 = json.loads((ROOT / 'review-data/biology-molecular-basis-dr-ali-v2-q66-80.json').read_text())
keys5 = dict(zip(map(str, range(66, 81)), 'accaddcacccdcbd'))
fifth_batch = [q for q in questions if 66 <= q['no'] <= 80]
assert len(keys5)==15 and [q['no'] for q in fifth_batch]==[n for n in range(66,81) if n not in (66,69)]
assert audit5['chapter']==bank['chapter'] and audit5['bank_file']==name
assert audit5['source_pdf']==source and audit5['source_sha256']==source_sha
assert audit5['source_render_manifest_git_blob_sha']==audit2['source_render_manifest_git_blob_sha']
assert audit5['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit5['source_question_span']==[66,80] and audit5['source_pdf_pages']==[113]
assert audit5['source_page_render_sha256']=={'113':'5765276c27c50a1fda10d02279ed36f015d47ac9f8f8c9fc90b72c16ef78856a'}
assert audit5['printed_key_pdf_page']==149 and audit5['printed_key_render_sha256']==key_sha
assert audit5['verified_printed_keys']==keys5
assert list(audit5['numbered_holds'])==['66','69'] and all(audit5['numbered_holds'].values())
assert audit5['figures']=={}
assert sha(canon(fifth_batch))==audit5['batch_questions_sha256']=='3ff305563f1667d47798bf550741d3578da980c726170adfa6bd0ba3b703e886'
assert [r['printed_question'] for r in audit5['published']]==[q['no'] for q in fifth_batch]
for q,row in zip(fifth_batch,audit5['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==113 and q['sourcePages']==row['pdf_pages']==[113]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
render113=ROOT/'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-0113.jpg'
if render113.exists(): assert sha(render113.read_bytes())==audit5['source_page_render_sha256']['113']
# Source-checked printed cells on pp.114–116, including original matching tables.
for first, last, pages, key_string, held, digest, page_hashes, expected_figures in [
    (81, 95, (114,), 'dabadbbdbbbcbcc', (89,), '4bfd5e9276e721dbc92d72d5510497e8d8d3fec142f76d338f0434215e8a2cbb', {'114': 'cfee7600596ac822981f125c23d784975694e8b1e567ec114b7bde906dd15d33'}, {}),
    (96, 112, (115,116), 'caccadcbdcdcddcac', (99,100,105,107), '6143249131b0a30036453a9cca07537e307ca01ddd054486600eeff183ca4292', {'115': '9a8862cfc51432a97dd9d0b8989a1c1a4212e47293a85f4ec3dee303de0ee63e', '116': '41f878e3d9540b40487379bed2c1ad139f0fd1c8c9ad88df7bafa6af29d3c816'}, {'97': {'printed_question': 97, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q097-match-table.png', 'source_page': 115, 'source_crop_xyxy': [310, 355, 2370, 700], 'sha256': '5c955556ea94272deed4c8f3814002994c25a05b3329e429470c420bdbef5c10'}, '103': {'printed_question': 103, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q103-match-table.png', 'source_page': 115, 'source_crop_xyxy': [305, 2480, 2360, 3150], 'sha256': 'bb2d609e1094b8b64a758d3cb46743f6031fa196dbdc712959d0602cf3f7e640'}, '112': {'printed_question': 112, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q112-match-table.png', 'source_page': 116, 'source_crop_xyxy': [310, 2620, 2400, 3240], 'sha256': '9f70ab54b4533352582bfa0eb29cdde5a311dde7a111a4937dd28d06b9fe231a'}}),
]:
    current = json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())
    rows = [q for q in questions if first <= q['no'] <= last]
    expected_keys = dict(zip(map(str,range(first,last+1)),key_string))
    assert len(key_string)==last-first+1 and len(rows)+len(held)==len(key_string)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha']=='2a091fcea4518c9c924080713b98eaaa96b25409'
    assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
    assert current['source_question_span']==[first,last] and current['source_pdf_pages']==list(pages)
    assert current['source_page_render_sha256']==page_hashes
    assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
    assert current['verified_printed_keys']==expected_keys
    assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256']==digest==sha(canon(rows))
    assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
    assert current['figures']==expected_figures
    for q,row in zip(rows,current['published']):
        n=q['no'];page=114 if first==81 else 115 if n<=103 else 116
        assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
        assert q['img']==([expected_figures[str(n)]['ref']] if str(n) in expected_figures else [])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for figure in expected_figures.values():
        raw=(ROOT/'images'/figure['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    for page, expected_sha in page_hashes.items():
        render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes())==expected_sha
# Next two source-checked batches; Q138's printed answer key is actually blank.
for first, last, pages, key_string, held, digest, page_hashes, expected_figures in [
    (113, 131, (117,118), 'aaaaadbcbcacadcbdac', (114,116,117,120,128,129), 'b7a301e145ded03725676480bd6554d572bcdc5e93ee3091aaebd2fb7d5d0d1d', {'117': 'ca40e5cd18000fc5f6ebf3e6160df58e262665c1bacb7de14194027257ed6bf0', '118': '8a6b476d9779bbbb9f09383f26990724c43030b55640db23084c9ad94f0dcef4'}, {'121': {'printed_question': 121, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q121-match-table.png', 'source_page': 117, 'source_crop_xyxy': [320, 2180, 2370, 2560], 'sha256': 'f26d18660e8b558719e5834cd2acb6e25a180b1922f121760ddf0ee97a1fcf7f'}, '127': {'printed_question': 127, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q127-match-table.png', 'source_page': 118, 'source_crop_xyxy': [320, 1230, 2390, 1640], 'sha256': '9509842c37caad82adb7407660f62c66a7644506cdca9e374b42a470feb5bcbe'}}),
    (132, 139, (119,), 'aadadb?c', (133,134,138), '17a855a297b83626130cac27b2677c924812cc3ff97a90133e231d32d7a259e0', {'119': '840eb842b2df50ca26f6b977f504802ade16955ead7875dbdc093cdb4294f874'}, {'132': {'printed_question': 132, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q132-match-table.png', 'source_page': 119, 'source_crop_xyxy': [320, 150, 2390, 560], 'sha256': '37f7717015a368f1a4c6f990832fac64136f06504b12c3fc5da6fdfa674c2354'}}),
]:
    current = json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())
    rows = [q for q in questions if first <= q['no'] <= last]
    expected_keys = dict(zip(map(str,range(first,last+1)),(None if ch=='?' else ch for ch in key_string)))
    assert len(key_string)==last-first+1 and len(rows)+len(held)==len(key_string)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha']=='2a091fcea4518c9c924080713b98eaaa96b25409'
    assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
    assert current['source_question_span']==[first,last] and current['source_pdf_pages']==list(pages)
    assert current['source_page_render_sha256']==page_hashes
    assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
    assert current['verified_printed_keys']==expected_keys
    assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256']==digest==sha(canon(rows))
    assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
    assert current['figures']==expected_figures
    for q,row in zip(rows,current['published']):
        n=q['no'];page=117 if n<=123 else 118 if n<=131 else 119
        assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==([117,118] if n==123 else [page])
        assert q['img']==([expected_figures[str(n)]['ref']] if str(n) in expected_figures else [])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for figure in expected_figures.values():
        raw=(ROOT/'images'/figure['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    for page, expected_sha in page_hashes.items():
        render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes())==expected_sha
assert json.loads((ROOT/'review-data/biology-molecular-basis-dr-ali-v2-q132-139.json').read_text())['verified_printed_keys']['138'] is None
# Source-checked pp.120–122: exclude damaged/overbroad choices, preserve Q162 diagram.
for first, last, pages, key_string, held, digest, page_hashes, expected_figures in [
    (140,161,(120,121),'bbcbccdbbaaadabccdbbcb',(140,141,144,146,154,156,158),'ce11eb3b47b4a97e41aea08952f1694d56e72a72733d89c1124ef706b731a346',{'120': '96c80cb8815232a95f564745d0a0c8b87ecaa41ecf546f0245758938eb4e90af', '121': '2456e4ffb679a120db3e17c08a8794593675eab0f7fe02388b21a2413e7ca5ab'},{}),
    (162,169,(122,),'cdbcdabb',(164,),'fd9bc1a68f4cc47f90272efe6e6bcb7ef05e46adefa97def777a84963b63e59f',{'122': 'c7bfc15bd838ca86c4405e2729fc1108a7e84086cc4df8e242786ec183042747'},{'162': {'printed_question': 162, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q162-transcription-unit.png', 'source_page': 122, 'source_crop_xyxy': [560, 300, 2260, 565], 'sha256': 'c199afa99c8ceba17584115b0f98b89af4e77b5f68962d137688f3f1e9bb72c1'}}),
]:
    current = json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())
    rows = [q for q in questions if first <= q['no'] <= last]
    expected_keys = dict(zip(map(str,range(first,last+1)),key_string))
    assert len(key_string)==last-first+1 and len(rows)+len(held)==len(key_string)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha']=='2a091fcea4518c9c924080713b98eaaa96b25409'
    assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
    assert current['source_question_span']==[first,last] and current['source_pdf_pages']==list(pages)
    assert current['source_page_render_sha256']==page_hashes
    assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
    assert current['verified_printed_keys']==expected_keys
    assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256']==digest==sha(canon(rows))
    assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
    assert current['figures']==expected_figures
    for q,row in zip(rows,current['published']):
        n=q['no'];page=120 if n<=151 else 121 if n<=161 else 122
        assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
        assert q['img']==([expected_figures[str(n)]['ref']] if str(n) in expected_figures else [])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for figure in expected_figures.values():
        raw=(ROOT/'images'/figure['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    for page, expected_sha in page_hashes.items():
        render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-110-125/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes())==expected_sha
# Continue source-checked Q170–Q190 across scanned pp.123–126 and key p.149.
for first,last,pages,key_string,held,digest,page_hashes,expected_figures in [
    (170,183,(123, 124),'bdbbacbccaadab',(173, 175, 176, 183),'43c38e13904e38d8d0651e241e27c3d15d0665f020f2b091bebad08dad37a005',{'123': '7160b4126a87a6df0453ae22b88cd5dcb57d88d6ea9a688830c7e4876b03781b', '124': '411aee9dac99b1ca63f54b61423eb8a096f7b5c1dd8b5beddfa10381d8f0c40f'},{'179': {'printed_question': 179, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q179-central-dogma.png', 'source_page': 124, 'source_crop_xyxy': [795, 220, 2070, 430], 'sha256': '6eb2ec11f998053279ea1ac2f43015c44aeed69f41f176e2d76e37d60bdcf5bb'}, '181': {'printed_question': 181, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q181-daughter-dna-options.png', 'source_page': 124, 'source_crop_xyxy': [330, 1400, 2500, 2000], 'sha256': '7d70b6c663541f69555e3ff4fd1ac7e5cc414074a0f664a6e14163ed515d7493'}}),
    (184,190,(125, 126),'dabdaaa',(187, 189),'a5895510b288d8644cf9ec273b7144bcddfa5f5ed08f482f6e1e7537b3ad9b25',{'125': '89a0d008eda58d3955263958bb64cda3c4416a4be89f44c9b7303206b1f3bb84', '126': 'a97d7614c438d77f7dbeba9c5a1e20cb19fee2130bdacbe02515acf4e0afccd2'},{'185': {'printed_question': 185, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q185-replication-fork.png', 'source_page': 125, 'source_crop_xyxy': [975, 600, 1800, 1200], 'sha256': 'e941da4dce73fb7ab0cba49d517802dd9b2a6d543c9fd786258f2fff86776a22'}, '186': {'printed_question': 186, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q186-translation-diagram.png', 'source_page': 125, 'source_crop_xyxy': [355, 1560, 2060, 2250], 'sha256': 'ce2efe8628e04dcd44e1da4404dc76f8ae5b5862102cdd4bdb6a4aba6cff85d9'}}),
 ]:
    current=json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())
    rows=[q for q in questions if first<=q['no']<=last]
    expected_keys=dict(zip(map(str,range(first,last+1)),key_string))
    assert len(key_string)==last-first+1 and len(rows)+len(held)==len(key_string)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha']=='2a091fcea4518c9c924080713b98eaaa96b25409'
    assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
    if first==184: assert current['additional_source_render_manifest_git_blob_sha']=='1d02a8f861aa404aa66a0018afba52a7b1a33d8c'
    assert current['source_question_span']==[first,last] and current['source_pdf_pages']==list(pages)
    assert current['source_page_render_sha256']==page_hashes
    assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
    assert current['verified_printed_keys']==expected_keys
    assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256']==digest==sha(canon(rows))
    assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
    assert current['figures']==expected_figures
    for q,row in zip(rows,current['published']):
        n=q['no'];page=123 if n<=178 else 124 if n<=183 else 125 if n<=187 else 126
        assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
        assert q['img']==([expected_figures[str(n)]['ref']] if str(n) in expected_figures else [])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for figure in expected_figures.values():
        raw=(ROOT/'images'/figure['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    for page, expected_sha in page_hashes.items():
        folder='volume-2-review-110-125' if int(page)<=125 else 'volume-2-review-126-141'
        render=ROOT/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes())==expected_sha
# Source-checked p.127–128 continued (including original A–D diagrams).
current=json.loads((ROOT/'review-data/biology-molecular-basis-dr-ali-v2-q191-200.json').read_text())
rows=[q for q in questions if 191<=q['no']<=200]
expected_keys=dict(zip(map(str,range(191,201)),'cdaadbcdad'))
held=(191,198)
figures={'196': {'printed_question': 196, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q196-complementary-strands.png', 'source_page': 127, 'source_crop_xyxy': [310, 1300, 2200, 2620], 'sha256': '8fa7ef8597b98f1a2de5e15401f16343ef4340142f3760b390528cb3c5e14044'}, '199': {'printed_question': 199, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q199-lac-operon.png', 'source_page': 128, 'source_crop_xyxy': [650, 1530, 2280, 2070], 'sha256': '9fef287337cd4b6e7d13ff1650216a867ecedfd11def4fdb8627339f76ad0d3b'}, '200': {'printed_question': 200, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q200-replication-options.png', 'source_page': 128, 'source_crop_xyxy': [300, 2730, 2410, 3300], 'sha256': '94bb6ef90ca92d282581528970bc1b5664a5944161c99ffb9f335d144783e89b'}}
assert [q['no'] for q in rows]==[n for n in range(191,201) if n not in held]
assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
assert current['source_render_manifest_git_blob_sha']=='1d02a8f861aa404aa66a0018afba52a7b1a33d8c'
assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert current['source_question_span']==[191,200] and current['source_pdf_pages']==[127,128]
assert current['source_page_render_sha256']=={'127': 'de56d69eea5c9b9361f136394586d8bba3fce9291382a97fc34425c02d34e2a2', '128': '32c0348d6191ff3c16e7b1ab65739742efb2df0eb06db5fdb56bc5565ed5fafc'}
assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
assert current['verified_printed_keys']==expected_keys
assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
assert current['batch_questions_sha256']=='26de057e20117ed532d254222d3de4eae9becc7ca644641ace80e5bd6d92e1da'==sha(canon(rows))
assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
assert current['figures']==figures
for q,row in zip(rows,current['published']):
    n=q['no'];page=127 if n<=197 else 128
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['img']==([figures[str(n)]['ref']] if str(n) in figures else [])
    assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for figure in figures.values():
    raw=(ROOT/'images'/figure['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
for page,expected_sha in current['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-126-141/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==expected_sha
# Source-checked p.129–130, preserving drawings and holding the stop-codon row.
current=json.loads((ROOT/'review-data/biology-molecular-basis-dr-ali-v2-q201-205.json').read_text())
rows=[q for q in questions if 201<=q['no']<=205]
expected_keys=dict(zip(map(str,range(201,206)),'badac'))
figures={'201': {'printed_question': 201, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q201-nucleotide-joins.png', 'source_page': 129, 'source_crop_xyxy': [300, 260, 2400, 1250], 'sha256': '9ad029895378b9338c038662940ec81b1235ac8d36c2b8b8e25150f5ae565515'}, '203': {'printed_question': 203, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q203-anticodon-complexes.png', 'source_page': 130, 'source_crop_xyxy': [660, 290, 2260, 850], 'sha256': '1d3915abe4cf2bb996d38eea3961f11a8a84744165b70b4ce52301748d392e76'}, '204': {'printed_question': 204, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q204-semiconservative-options.png', 'source_page': 130, 'source_crop_xyxy': [310, 930, 2730, 1740], 'sha256': 'ddae54a9889a9e6109dbb0c4bfc376bfd2cb5a3175291d68154b48aef9cf8282'}, '205': {'printed_question': 205, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q205-hershey-chase.png', 'source_page': 130, 'source_crop_xyxy': [360, 1850, 2180, 2730], 'sha256': 'd92979680c8fdfcc11cdf06e93b3b83b5f9c3d6ecfabbb77cbccb700bc49586d'}}
assert [q['no'] for q in rows]==[201,203,204,205]
assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
assert current['source_render_manifest_git_blob_sha']=='1d02a8f861aa404aa66a0018afba52a7b1a33d8c'
assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert current['source_question_span']==[201,205] and current['source_pdf_pages']==[129,130]
assert current['source_page_render_sha256']=={'129': 'd47fb0d9724966eb962b6478ef569b8d835bced8e6621f492660626ffd013ff3', '130': 'cf0274a5865eaf7a2c069d3d8cbdbe041937e341870c80ec0ac7a592ec8a6cb6'}
assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
assert current['verified_printed_keys']==expected_keys
assert list(current['numbered_holds'])==['202'] and all(current['numbered_holds'].values())
assert current['batch_questions_sha256']=='07c9e74153e22b8870a5b0b3bef87fc5e6e1c343830e348bb00c69fd40e11662'==sha(canon(rows))
assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
assert current['figures']==figures
for q,row in zip(rows,current['published']):
    n=q['no'];page=129 if n<=202 else 130
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['img']==[figures[str(n)]['ref']]
    assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for figure in figures.values():
    raw=(ROOT/'images'/figure['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
for page,expected_sha in current['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-126-141/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==expected_sha
# Source-checked p.131–132; Q214 withheld as an ambiguous experimental control.
current=json.loads((ROOT/'review-data/biology-molecular-basis-dr-ali-v2-q206-214.json').read_text())
rows=[q for q in questions if 206<=q['no']<=214]
expected_keys=dict(zip(map(str,range(206,215)),'abadadddd'))
figures={'206': {'printed_question': 206, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q206-lac-operon-enzymes.png', 'source_page': 131, 'source_crop_xyxy': [340, 210, 2270, 735], 'sha256': '6028eeb3117818486a3222dc4c83edf79cc5c5e59bf16e7b89f3b4484f041c58'}, '208': {'printed_question': 208, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q208-dna-strand-choices.png', 'source_page': 131, 'source_crop_xyxy': [300, 1810, 2370, 2540], 'sha256': '07361f395c3e35435d6da1948273566021b199d0f1e21c0c243ca3374a233d65'}, '209': {'printed_question': 209, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q209-stop-trna-diagrams.png', 'source_page': 131, 'source_crop_xyxy': [300, 2580, 2300, 3310], 'sha256': '9bf97b2f14735a75d8503b90bef1d730f46a872f85afb4b6b5a13bb385cce3fb'}, '210': {'printed_question': 210, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q210-fingerprint-flow.png', 'source_page': 132, 'source_crop_xyxy': [1710, 180, 2580, 875], 'sha256': 'df72a56fe8b75ea847fe6b283489631735c8db7cc170eeffd41f20c74208f360'}, '213': {'printed_question': 213, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q213-reverse-transcription-choices.png', 'source_page': 132, 'source_crop_xyxy': [320, 2070, 2280, 2810], 'sha256': 'aadfde49a0509855c64635f3aff00bcfb362454d2cd1340c132ba7b6e30f0ce3'}}
assert [q['no'] for q in rows]==list(range(206,214))
assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
assert current['source_render_manifest_git_blob_sha']=='1d02a8f861aa404aa66a0018afba52a7b1a33d8c'
assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert current['source_question_span']==[206,214] and current['source_pdf_pages']==[131,132]
assert current['source_page_render_sha256']=={'131': 'a2044fa904849056248a5f73d36623381c0f14763723ea4b34e280b11d2eba98', '132': '57d37419eb57bf4713fd4349d8ce941d1bea992879a6982bfd0ad2b3dac5ba16'}
assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
assert current['verified_printed_keys']==expected_keys
assert list(current['numbered_holds'])==['214'] and all(current['numbered_holds'].values())
assert current['batch_questions_sha256']=='03ec8f873a7bed808dfd66a35ffe2d02d28a5c6ee8cdb8a2c642ae1f35722510'==sha(canon(rows))
assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
assert current['figures']==figures
for q,row in zip(rows,current['published']):
    n=q['no'];page=131 if n<=209 else 132
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['img']==([figures[str(n)]['ref']] if str(n) in figures else [])
    assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for figure in figures.values():
    raw=(ROOT/'images'/figure['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
for page,expected_sha in current['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-126-141/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==expected_sha
# Continue source-checked Chapter 6 across pp.133–139; no held cell is scored.
for first,last,pages,key_string,held,digest,page_hashes,figures in [
    (215,230,(133, 134, 135),'ccdccabcbcaadacb',(217, 219, 220, 223, 225),'f588ac0b5f965e5f14b4c4468d8721541d675558d9baefbdc3085ad4b891895e',{'133': '07252a81780c6c3039f728d61979fed878b973096a78e37911e9967fc88bb18e', '134': 'a9ac5a15d640c9a52a4c05f68601fc528c35cf281a97958da565af7348029483', '135': 'dffb851fd8ca7541847bdc930329f51bec0172e0c200228b33e529bb4cd13a6f'},{'215': {'printed_question': 215, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q215-eukaryotic-transcription.png', 'source_page': 133, 'source_crop_xyxy': [480, 200, 2300, 1390], 'sha256': '121101e5ad3c2a2caecf11d67751c726ad5d0e249ae8013caad40c1c57aa68d2'}}),
    (231,242,(136,),'bdbcaaddcacd',(239, 242),'a020b91be8796a806e0461aac79cb69413fe0a0cbb1680cf63a0e0773962a106',{'136': 'cc4e3bdd9cf91d4340dbffaffc310470e9e1a44d1be41de6b38f586956d522f6'},{}),
    (243,260,(137, 138),'bbcdccabcbbbbdcadd',(244, 247, 249, 252, 253, 258, 259),'f423dd1c15510a630728eba90d8defbd2bd1bc5ad39c88c85d1b695bea533b8c',{'137': 'd3fda98ac7230f20898dbf5690f0c78b2ca659880d0a27e45bb343daa183bac5', '138': '17fa540f05a4f0b52045c91aa3b1444349393ae0b686027ff13794ad3c872fbc'},{'243': {'printed_question': 243, 'ref': 'pdf-figures/biology-molecular-dr-ali-v2-q243-genome-project.png', 'source_page': 137, 'source_crop_xyxy': [485, 210, 2260, 760], 'sha256': '388ddbd7d12b268e4dd66b233991bd6a567f6fe36c067ffb0f9bb087c0bcd59a'}}),
    (261,270,(139,),'abdcbcbcad',(268, 270),'d900414531e4bc1fc529a0c38d920f6ec67cf175049407de04aa53120ad0731f',{'139': '46f44a3c369446950188173c198f27cf7f788164c9fa31d74a40183c43dffc39'},{}),
 ]:
    current=json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())
    rows=[q for q in questions if first<=q['no']<=last]
    expected_keys=dict(zip(map(str,range(first,last+1)),key_string))
    assert len(key_string)==last-first+1 and len(rows)+len(held)==len(key_string)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha']=='1d02a8f861aa404aa66a0018afba52a7b1a33d8c'
    assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
    assert current['source_question_span']==[first,last] and current['source_pdf_pages']==list(pages)
    assert current['source_page_render_sha256']==page_hashes
    assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
    assert current['verified_printed_keys']==expected_keys
    assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256']==digest==sha(canon(rows))
    assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
    assert current['figures']==figures
    for q,row in zip(rows,current['published']):
        n=q['no'];page=133 if n<=218 else 134 if n<=223 else 135 if n<=230 else 136 if n<=242 else 137 if n<=251 else 138 if n<=260 else 139
        assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
        assert q['img']==([figures[str(n)]['ref']] if str(n) in figures else [])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for figure in figures.values():
        raw=(ROOT/'images'/figure['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    for page,expected_sha in page_hashes.items():
        render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-126-141/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes())==expected_sha
# Source-checked pp.140–141; three disputed cells are excluded.
current=json.loads((ROOT/'review-data/biology-molecular-basis-dr-ali-v2-q271-292.json').read_text())
rows=[q for q in questions if 271<=q['no']<=292]
expected_keys=dict(zip(map(str,range(271,293)),'baddbccddaddacbacbddad'))
assert [q['no'] for q in rows]==[n for n in range(271,293) if n not in (283,290,291)]
assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
assert current['source_render_manifest_git_blob_sha']=='1d02a8f861aa404aa66a0018afba52a7b1a33d8c'
assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert current['source_question_span']==[271,292] and current['source_pdf_pages']==[140,141]
assert current['source_page_render_sha256']=={'140': 'a8fe08ace905efee9e4c2a113ca235ff6723478dda31019486958b743d54829e', '141': '1a84cec8a9ce6579cb8938831921b1ca0dcea6bbdfc8a5057e087cbee3f474d2'}
assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
assert current['verified_printed_keys']==expected_keys
assert list(current['numbered_holds'])==['283','290','291'] and all(current['numbered_holds'].values())
assert current['batch_questions_sha256']=='eff043488a8cc3b6cad1d350f0e02e897738989a9f46c5aad5f8aa71f04387ea'==sha(canon(rows))
assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
assert current['figures']=={}
for q,row in zip(rows,current['published']):
    n=q['no'];page=140 if n<=280 else 141
    assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,expected_sha in current['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-126-141/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==expected_sha
# Complete Chapter 6 numbering through the p.149 printed grid; held cells are excluded.
for first,last,pages,key_string,held,digest,page_hashes in [
    (293,316,(142, 143),'aabdaaddadbaabccddaccadb',(294, 299, 300, 301, 302),'869eb55eba930d8e3a4c183fdc7c4761fa6ff74ad333bb034135f81ce44e0697',{'142': '09c51635c7331f5f0fa06220b4ab68b7479de127ab0125ed368dd3279871753e', '143': 'be6e69c7a34b84041ab255de187228b4302d5c6bc6418fa00ec8cb4fb82b30c5'}),
    (317,328,(144,),'cabddbccaddc',(326,),'4ce36dc9fdfee76fa20401aeb904cfbe0a4971bf668d3cdde8cc701ad12f1ac9',{'144': 'c7f203918b03ce97c546df6c385f8fedf5c297ba47ffa655b7f9671cdd8adf7d'}),
    (329,360,(145, 146, 147),'bcaabddcbdaccbbcdbaaacbbbaabdaba',(331, 340, 343, 346, 347, 348, 350, 354),'c7adef91969785296c1e63e3f11c3ec3652d2c5a2b0ebe821f4b51358284325d',{'145': 'e3a2b7969c448a261416997fa26a1acc0ec31a63160db8700054970e15c960e7', '146': '55cdfb8a211bbe3dc62b96393a2fb17c8551b3455a951bb142e4772d38b3eee1', '147': 'deeba62edd7f4315dd4e907a7e41de192ad3a35463f7d9d5daef876fb6f75a91'}),
    (361,377,(147, 148),'cdcbdadbaaabcaddb',(364, 369, 375, 376, 377),'fddaa9cd8f82935728863d53696b712914fe202f5c0a68904be8343cf4b27322',{'147': 'deeba62edd7f4315dd4e907a7e41de192ad3a35463f7d9d5daef876fb6f75a91', '148': 'b6788c54220b9e4daab784fa13d028f188120a3a2c0123893a083ecc3d3b97f8'}),
 ]:
    current=json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())
    rows=[q for q in questions if first<=q['no']<=last]
    expected_keys=dict(zip(map(str,range(first,last+1)),key_string))
    assert len(key_string)==last-first+1 and len(rows)+len(held)==len(key_string)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256'])==(bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha']=='ea0b92c7d69292f4803707e1fc9b13453d682260'
    assert current['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
    assert current['source_question_span']==[first,last] and current['source_pdf_pages']==list(pages)
    assert current['source_page_render_sha256']==page_hashes
    assert current['printed_key_pdf_page']==149 and current['printed_key_render_sha256']==key_sha
    assert current['verified_printed_keys']==expected_keys
    assert list(current['numbered_holds'])==list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256']==digest==sha(canon(rows))
    assert [r['printed_question'] for r in current['published']]==[q['no'] for q in rows]
    assert current['figures']=={}
    for q,row in zip(rows,current['published']):
        n=q['no'];page=142 if n<=306 else 143 if n<=316 else 144 if n<=328 else 145 if n<=338 else 146 if n<=356 else 147
        assert q['id']==q['qKey']==row['id']==f'mbi-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
        assert q['img']==[] and q['optionImages']==[[],[],[],[]]
        assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for page,expected_sha in page_hashes.items():
        render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-142-149/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes())==expected_sha
assert len(questions)==288 and sum(len(json.loads((ROOT/f'review-data/biology-molecular-basis-dr-ali-v2-q{first}-{last}.json').read_text())['numbered_holds']) for first,last in [(293,316),(317,328),(329,360),(361,377)])==19
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(name) == 1
assert catalog['chapterCounts']['Biology|Molecular Basis of Inheritance'] == 1992
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 6 Molecular Basis of Inheritance Q1–Q377: 288' in report
print('PASS Dr. Ali Molecular Basis Q1–Q377: 288 source/key/figure-reviewed cards, 89 numbered holds; complete numbered chapter disposition')
