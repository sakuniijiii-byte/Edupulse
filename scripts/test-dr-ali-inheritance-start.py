#!/usr/bin/env python3
"""Guard the individually reviewed start of Dr. Ali Volume 2 Chapter 5."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-principles-of-inheritance-and-variation-dr-ali-ex1.json'
bank = json.loads((ROOT / 'data' / name).read_text())
audit = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q1-14.json').read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_sha = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
page_sha = '907dcf0cf399c8302e03b93c499018ba5969ec987d376e8e3a451619eaf0c1a7'
key_sha = '89fc98ad4c5f1276dce3b4bd239bbdd650f288c122a5a2d3cfedfeb649764e5e'
keys = 'bccdaddbbdcacb'
assert len(keys) == 14
assert bank['sourceId'] == 'dr-ali' and bank['chapter'] == 'Principles of Inheritance and Variation'
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 5 · source-reviewed (Q1–Q286; 79 holds excluded)'
assert bank['sourcePdf'] == audit['source_pdf'] == source and audit['source_sha256'] == source_sha
assert audit['source_render_manifest_git_blob_sha'] == '03583c819afa67bc9541e6ad61ff1ac7dd3c3b10'
assert audit['key_render_manifest_git_blob_sha'] == '3c44ff0811fe388d94c35c90b920b86bbc3dccf1'
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_question_span'] == [1,14] and audit['source_pdf_pages'] == [74]
assert audit['source_page_render_sha256'] == {'74':page_sha}
assert audit['printed_key_pdf_page'] == 108 and audit['printed_key_render_sha256'] == key_sha
assert audit['verified_printed_keys'] == dict(zip(map(str,range(1,15)),keys))
assert list(audit['numbered_holds']) == ['6'] and 'heterozygous' in audit['numbered_holds']['6']
questions = bank['questions']
assert [q['no'] for q in questions] == [n for n in range(1,287) if n not in (6,15,25,26,37,42,44,46,49,52,58,61,62,66,79,89,90,93,94,98,101,109,110,113,115,117,121,133,134,137,138,140,141,142,147,151,153,159,164,165,166,167,171,172,173,175,180,187,191,193,198,207,208,210,218,220,221,222,225,229,231,232,236,238,244,245,253,256,257,261,265,266,267,277,278,279,280,285,286)]
first_batch = [q for q in questions if q['no'] <= 14]
assert sha(canon(first_batch)) == audit['batch_questions_sha256'] == 'e6091aa52af3010153b6b1304f7476887d25f4d143041fc36d18874b7b97780d'
assert [r['printed_question'] for r in audit['published']] == [q['no'] for q in first_batch]
for q, row in zip(first_batch, audit['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 74
    assert q['sourcePages'] == row['pdf_pages'] == [74]
    assert q['img'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
assert audit['figures'] == {}
for page, expected, folder in [(74,page_sha,'volume-2-review-62-77'),(108,key_sha,'volume-2-review-94-108')]:
    render = ROOT / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == expected
# Second immutable, source/key-viewed batch. Preserve its own page and choices.
audit2 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q15-27.json').read_text())
keys2 = 'dcbbabcbcabac'
second_batch = [q for q in questions if 15 <= q['no'] <= 27]
assert len(keys2) == 13 and [q['no'] for q in second_batch] == [n for n in range(15,28) if n not in (15,25,26)]
assert audit2['chapter'] == bank['chapter'] and audit2['bank_file'] == name
assert audit2['source_pdf'] == source and audit2['source_sha256'] == source_sha
assert audit2['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert audit2['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit2['source_question_span'] == [15,27] and audit2['source_pdf_pages'] == [75]
assert audit2['source_page_render_sha256'] == {'75':'b90c60d35df67b6417f8117075f79944a0a593bb2e0dcb2949dbf87c05d5cc5e'}
assert audit2['printed_key_pdf_page'] == 108 and audit2['printed_key_render_sha256'] == key_sha
assert audit2['verified_printed_keys'] == dict(zip(map(str,range(15,28)),keys2))
assert list(audit2['numbered_holds']) == ['15','25','26'] and all(audit2['numbered_holds'].values())
assert audit2['figures'] == {}
assert sha(canon(second_batch)) == audit2['batch_questions_sha256'] == '7076d26573b5e43af96d44dcbb58a6750f6b2021b479f225c0176050e7ed65d8'
assert [r['printed_question'] for r in audit2['published']] == [q['no'] for q in second_batch]
for q, row in zip(second_batch, audit2['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys2[n-15])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 75
    assert q['sourcePages'] == row['pdf_pages'] == [75]
    assert q['img'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render75 = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-62-77/pdf-page-0075.jpg'
if render75.exists():
    assert sha(render75.read_bytes()) == audit2['source_page_render_sha256']['75']
# Q28 spans PDF pp.75–76; Q37 and Q42 are held, not repaired from OCR.
audit3 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q28-42.json').read_text())
keymap3 = dict(zip(map(str,range(28,43)), 'dbcdbbdccdccada'))
assert keymap3 == {'28':'d','29':'b','30':'c','31':'d','32':'b','33':'b','34':'d','35':'c','36':'c','37':'d','38':'c','39':'c','40':'a','41':'d','42':'a'}
third_batch = [q for q in questions if 28 <= q['no'] <= 42]
assert [q['no'] for q in third_batch] == [n for n in range(28,43) if n not in (37,42)]
assert audit3['chapter'] == bank['chapter'] and audit3['bank_file'] == name
assert audit3['source_pdf'] == source and audit3['source_sha256'] == source_sha
assert audit3['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert audit3['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit3['source_question_span'] == [28,42] and audit3['source_pdf_pages'] == [75,76]
assert audit3['source_page_render_sha256'] == {'75':'b90c60d35df67b6417f8117075f79944a0a593bb2e0dcb2949dbf87c05d5cc5e',
                                             '76':'d8ae5e308d138956cecc5087885f0051587a7887ac1de56cd3856cd4b5e01dcb'}
assert audit3['printed_key_pdf_page'] == 108 and audit3['printed_key_render_sha256'] == key_sha
assert audit3['verified_printed_keys'] == keymap3
assert list(audit3['numbered_holds']) == ['37','42'] and all(audit3['numbered_holds'].values())
assert audit3['figures'] == {}
assert sha(canon(third_batch)) == audit3['batch_questions_sha256'] == '780aa1d6d9a760cc345043b458fa8ca515b99b4f999a29d9d918452a662fb560'
assert [r['printed_question'] for r in audit3['published']] == [q['no'] for q in third_batch]
for q, row in zip(third_batch, audit3['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keymap3[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page']
    assert q['sourcePages'] == row['pdf_pages'] == ([75,76] if n == 28 else [76])
    assert q['img'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render76 = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-62-77/pdf-page-0076.jpg'
if render76.exists():
    assert sha(render76.read_bytes()) == audit3['source_page_render_sha256']['76']
audit4 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q43-54.json').read_text())
keys4 = dict(zip(map(str,range(43,55)), 'cbbdcabbbbbc'))
fourth_batch = [q for q in questions if 43 <= q['no'] <= 54]
assert [q['no'] for q in fourth_batch] == [n for n in range(43,55) if n not in (44,46,49,52)]
assert audit4['chapter'] == bank['chapter'] and audit4['bank_file'] == name
assert audit4['source_pdf'] == source and audit4['source_sha256'] == source_sha
assert audit4['source_render_manifest_git_blob_sha'] == audit['source_render_manifest_git_blob_sha']
assert audit4['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit4['source_question_span'] == [43,54] and audit4['source_pdf_pages'] == [77]
assert audit4['source_page_render_sha256'] == {'77':'93e05192ab62813d10674ea21a6882896344ef656919409d9f44d5053c9bc7c3'}
assert audit4['printed_key_pdf_page'] == 108 and audit4['printed_key_render_sha256'] == key_sha
assert audit4['verified_printed_keys'] == keys4
assert list(audit4['numbered_holds']) == ['44','46','49','52'] and all(audit4['numbered_holds'].values())
assert audit4['figures'] == {}
assert sha(canon(fourth_batch)) == audit4['batch_questions_sha256'] == '2f70b839eda025da503ccdbe88e6975f4b1f34bfa4bbb5f3254ac73bf33f4428'
assert [r['printed_question'] for r in audit4['published']] == [q['no'] for q in fourth_batch]
for q, row in zip(fourth_batch, audit4['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys4[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 77
    assert q['sourcePages'] == row['pdf_pages'] == [77]
    assert q['img'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render77 = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-62-77/pdf-page-0077.jpg'
if render77.exists():
    assert sha(render77.read_bytes()) == audit4['source_page_render_sha256']['77']
audit5 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q55-67.json').read_text())
keys5 = {'55':'d','56':'a','57':'c','58':'a','59':'d','60':'c','61':'b','62':'c','63':'b','64':'c','65':'c','66':'d','67':'c'}
fifth_batch = [q for q in questions if 55 <= q['no'] <= 67]
assert [q['no'] for q in fifth_batch] == [n for n in range(55,68) if n not in (58,61,62,66)]
assert audit5['chapter'] == bank['chapter'] and audit5['bank_file'] == name
assert audit5['source_pdf'] == source and audit5['source_sha256'] == source_sha
assert audit5['source_render_manifest_git_blob_sha'] == '4c4e67129279a7dd5bb9ce91ddaaf07f6e6b85a8'
assert audit5['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit5['source_question_span'] == [55,67] and audit5['source_pdf_pages'] == [78]
assert audit5['source_page_render_sha256'] == {'78':'dc9f746218857fac70877213435cfe35489b75d2902bf7b29dacaac811da8cfb'}
assert audit5['printed_key_pdf_page'] == 108 and audit5['printed_key_render_sha256'] == key_sha
assert audit5['verified_printed_keys'] == keys5
assert list(audit5['numbered_holds']) == ['58','61','62','66'] and all(audit5['numbered_holds'].values())
assert audit5['figures'] == {}
assert sha(canon(fifth_batch)) == audit5['batch_questions_sha256'] == '3a6b98f8f7b0d5e21f35735868834d5a2d4ebe62afaedf60a94e68aa3f535650'
assert [r['printed_question'] for r in audit5['published']] == [q['no'] for q in fifth_batch]
for q, row in zip(fifth_batch, audit5['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys5[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 78
    assert q['sourcePages'] == row['pdf_pages'] == [78]
    assert q['img'] == [] and q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render78 = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-0078.jpg'
if render78.exists():
    assert sha(render78.read_bytes()) == audit5['source_page_render_sha256']['78']
audit6 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q68-74.json').read_text())
keys6 = dict(zip(map(str,range(68,75)), 'bcaadbc'))
sixth_batch = [q for q in questions if 68 <= q['no'] <= 74]
assert [q['no'] for q in sixth_batch] == list(range(68,75))
assert audit6['chapter'] == bank['chapter'] and audit6['bank_file'] == name
assert audit6['source_pdf'] == source and audit6['source_sha256'] == source_sha
assert audit6['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit6['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit6['source_question_span'] == [68,74] and audit6['source_pdf_pages'] == [79,80]
assert audit6['source_page_render_sha256'] == {'79':'34813020ecded7bbbbb16dd079c0cbded0b9a2e2eef6163a4577f8688cb32b34',
                                             '80':'bbba1ae22f291b4f1fe3fef5cd86ef59ed3861a9aac9d12b517292380389de64'}
assert audit6['printed_key_pdf_page'] == 108 and audit6['printed_key_render_sha256'] == key_sha
assert audit6['verified_printed_keys'] == keys6 and audit6['numbered_holds'] == {}
assert sha(canon(sixth_batch)) == audit6['batch_questions_sha256'] == 'fa6fd66725417d407d1dad12ab6e43bbfc2e45a933f33d4a8f1f5e26b5a22649'
assert [r['printed_question'] for r in audit6['published']] == [q['no'] for q in sixth_batch]
figure_specs = {
    71: (79, [790,1600,1960,2040], '4ba3907c964c3306373bf0f580a128df2caa68b0c95d1d3eed168fd1d8c55b3f'),
    72: (79, [680,2640,2360,3310], '1d1ac833cdaf1bd0e780c4119205085397a44e07a2298faa72bb9f98d8e83e88'),
    74: (80, [820,1540,1930,1940], '16e515d6785e881678aca74c2d2019bec39d05ea03292cb6b22dca58e6aeeb00'),
}
assert set(map(int,audit6['figures'])) == set(figure_specs)
for q, row in zip(sixth_batch, audit6['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys6[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (79 if n <= 72 else 80)
    assert q['sourcePages'] == row['pdf_pages'] == ([79,80] if n == 72 else [q['sourcePage']])
    assert q['img'] == ([audit6['figures'][str(n)]['ref']] if n in figure_specs else [])
    assert q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for key, figure in audit6['figures'].items():
    n = int(key)
    assert figure['printed_question'] == n
    assert (figure['source_page'],figure['source_crop_xyxy'],figure['sha256']) == figure_specs[n]
    raw = (ROOT / 'images' / figure['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == figure['sha256']
for page,digest in audit6['source_page_render_sha256'].items():
    render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
audit7 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q75-81.json').read_text())
keys7 = dict(zip(map(str,range(75,82)), 'dabdcbd'))
seventh_batch = [q for q in questions if 75 <= q['no'] <= 81]
assert [q['no'] for q in seventh_batch] == [75,76,77,78,80,81]
assert audit7['chapter'] == bank['chapter'] and audit7['bank_file'] == name
assert audit7['source_pdf'] == source and audit7['source_sha256'] == source_sha
assert audit7['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit7['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit7['source_question_span'] == [75,81] and audit7['source_pdf_pages'] == [80,81]
assert audit7['source_page_render_sha256'] == {'80':'bbba1ae22f291b4f1fe3fef5cd86ef59ed3861a9aac9d12b517292380389de64',
                                             '81':'e16f2639747982fe3a35f2b4af8f91e9fe85266d1a685704be6447f575c0f0d3'}
assert audit7['printed_key_pdf_page'] == 108 and audit7['printed_key_render_sha256'] == key_sha
assert audit7['verified_printed_keys'] == keys7
assert list(audit7['numbered_holds']) == ['79'] and audit7['numbered_holds']['79']
assert sha(canon(seventh_batch)) == audit7['batch_questions_sha256'] == '0993ad5cddef7bd10c591e974ffd5ad0ce6bb2bb953f5f9f8890b5647b2c6461'
assert [r['printed_question'] for r in audit7['published']] == [q['no'] for q in seventh_batch]
assert list(audit7['figures']) == ['81']
fig = audit7['figures']['81']
assert (fig['printed_question'],fig['source_page'],fig['source_crop_xyxy'],fig['sha256']) == (
    81,81,[900,2390,1850,2740],'42ca39349eb47c8c3a8fd2edb92ba266dc5a9e016fa56ad4123dc335268d41d2')
raw = (ROOT / 'images' / fig['ref']).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for q, row in zip(seventh_batch, audit7['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys7[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (80 if n <= 77 else 81)
    assert q['sourcePages'] == row['pdf_pages'] == ([80,81] if n == 77 else [q['sourcePage']])
    assert q['img'] == ([fig['ref']] if n == 81 else [])
    assert q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page,digest in audit7['source_page_render_sha256'].items():
    render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
audit8 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q82-93.json').read_text())
keys8 = dict(zip(map(str,range(82,94)), 'babdccadccad'))
eighth_batch = [q for q in questions if 82 <= q['no'] <= 93]
assert [q['no'] for q in eighth_batch] == [82,83,84,85,86,87,88,91,92]
assert audit8['chapter'] == bank['chapter'] and audit8['bank_file'] == name
assert audit8['source_pdf'] == source and audit8['source_sha256'] == source_sha
assert audit8['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit8['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit8['source_question_span'] == [82,93] and audit8['source_pdf_pages'] == [81,82,83,84]
assert audit8['source_page_render_sha256'] == {
    '81':'e16f2639747982fe3a35f2b4af8f91e9fe85266d1a685704be6447f575c0f0d3',
    '82':'5b479451526f6c694aea7d2bb9673bb999c09f6fa6eab6a26fcf34c34f3352c1',
    '83':'f4bcd2f665156d074557353c19f5159b857085d176318bd176a22c9fa81293bb',
    '84':'b71c59a769183d292654bf3e03c42e9036783092dd6a724da8a0c456bf9bfed9'}
assert audit8['printed_key_pdf_page'] == 108 and audit8['printed_key_render_sha256'] == key_sha
assert audit8['verified_printed_keys'] == keys8
assert list(audit8['numbered_holds']) == ['89','90','93'] and all(audit8['numbered_holds'].values())
assert sha(canon(eighth_batch)) == audit8['batch_questions_sha256'] == 'c572318414d121350d52534ac3f86e363eace995df59419a9f9e83eed97d1809'
assert [r['printed_question'] for r in audit8['published']] == [q['no'] for q in eighth_batch]
figure_specs8 = {
    85: (82,[850,1330,1920,1790],'86b447b3795b11b057a456da0b8c6cdd05b8f6b4dd05f9a3733d1ad938d78fea'),
    92: (83,[325,2500,2340,2680],'a393d01e5520d683fab29ffb61e9d006bdc01be6ed0b5c9e41e17b688f911bf4'),
}
assert set(map(int,audit8['figures'])) == set(figure_specs8)
for q, row in zip(eighth_batch, audit8['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys8[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page']
    assert q['sourcePages'] == row['pdf_pages'] == ([81,82] if n == 82 else [82,83] if n == 88 else [q['sourcePage']])
    assert q['img'] == ([audit8['figures'][str(n)]['ref']] if n in figure_specs8 else [])
    assert q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for key,fig in audit8['figures'].items():
    n = int(key)
    assert (fig['printed_question'],fig['source_page'],fig['source_crop_xyxy'],fig['sha256']) == (n,*figure_specs8[n])
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for page,digest in audit8['source_page_render_sha256'].items():
    render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
audit9 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q94-102.json').read_text())
keys9 = dict(zip(map(str,range(94,103)), 'aad aacbab'.replace(' ','')))
assert keys9 == {'94':'a','95':'a','96':'d','97':'a','98':'a','99':'c','100':'b','101':'a','102':'b'}
ninth_batch = [q for q in questions if 94 <= q['no'] <= 102]
assert [q['no'] for q in ninth_batch] == [95,96,97,99,100,102]
assert audit9['chapter'] == bank['chapter'] and audit9['bank_file'] == name
assert audit9['source_pdf'] == source and audit9['source_sha256'] == source_sha
assert audit9['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit9['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit9['source_question_span'] == [94,102] and audit9['source_pdf_pages'] == [84,85,86,87]
assert audit9['source_page_render_sha256'] == {
    '84':'b71c59a769183d292654bf3e03c42e9036783092dd6a724da8a0c456bf9bfed9',
    '85':'e1f397881addfe890bffe8c817b9b9466d118df424d6f40750bb431a8cae282d',
    '86':'9d5aaef9f408bf153c61961942beec73bb41715e168cc33b4047cb2594b02d0a',
    '87':'4c748340410bd8901852a9e2f0e061fa5485901583660c729d35a96b0a578ae3'}
assert audit9['printed_key_pdf_page'] == 108 and audit9['printed_key_render_sha256'] == key_sha
assert audit9['verified_printed_keys'] == keys9
assert list(audit9['numbered_holds']) == ['94','98','101'] and all(audit9['numbered_holds'].values())
assert sha(canon(ninth_batch)) == audit9['batch_questions_sha256'] == '843281d24cb60b6d04785569f0c9149e3c2a1fcafd586d79660434694618a679'
assert [r['printed_question'] for r in audit9['published']] == [q['no'] for q in ninth_batch]
figure_specs9 = {
    95: (84,[750,1700,2020,2490],'168564a2da14f1522791dc70c78a8f0345e902e5c62fc8340dd997cd68d917c8'),
    97: (85,[960,440,1870,1250],'b26f0eb85f8a55c78c92f6df7f70960d4cb6319d55bd0fd5bd4e10296af4404c'),
    100: (86,[330,590,2330,1010],'242e3ebb8999fb133b83a6e5487b3b272e9e4f06df272019aa340d56b3802391'),
}
assert set(map(int,audit9['figures'])) == set(figure_specs9)
for q, row in zip(ninth_batch, audit9['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys9[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page']
    assert q['sourcePages'] == row['pdf_pages'] == ([84,85] if n==96 else [85,86] if n==99 else [86,87] if n==102 else [q['sourcePage']])
    assert q['img'] == ([audit9['figures'][str(n)]['ref']] if n in figure_specs9 else [])
    assert q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for key,fig in audit9['figures'].items():
    n = int(key)
    assert (fig['printed_question'],fig['source_page'],fig['source_crop_xyxy'],fig['sha256']) == (n,*figure_specs9[n])
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for page,digest in audit9['source_page_render_sha256'].items():
    render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
audit10 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q103-112.json').read_text())
keys10 = {'103':'c','104':'d','105':'d','106':'b','107':'a','108':'a','109':'b','110':'a','111':'a','112':'a'}
tenth_batch = [q for q in questions if 103 <= q['no'] <= 112]
assert [q['no'] for q in tenth_batch] == [103,104,105,106,107,108,111,112]
assert audit10['chapter'] == bank['chapter'] and audit10['bank_file'] == name
assert audit10['source_pdf'] == source and audit10['source_sha256'] == source_sha
assert audit10['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit10['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit10['source_question_span'] == [103,112] and audit10['source_pdf_pages'] == [87,88,89]
assert audit10['source_page_render_sha256'] == {
    '87':'4c748340410bd8901852a9e2f0e061fa5485901583660c729d35a96b0a578ae3',
    '88':'12403c3c35b34dffa667597b6c82007764bce84ef5a88f8459d1bf410f43d6b6',
    '89':'a3789e16b1311ff4f9ff42330cfd059fcb2f7a1305d3be7ae83b690d63ec2715'}
assert audit10['printed_key_pdf_page'] == 108 and audit10['printed_key_render_sha256'] == key_sha
assert audit10['verified_printed_keys'] == keys10
assert list(audit10['numbered_holds']) == ['109','110'] and all(audit10['numbered_holds'].values())
assert sha(canon(tenth_batch)) == audit10['batch_questions_sha256'] == 'f1e3348ae72f52f35f0bb1c63ec0bb634c26c7b1378b8fe2f495d2e14f6fb245'
assert [r['printed_question'] for r in audit10['published']] == [q['no'] for q in tenth_batch]
figure_specs10 = {
    104: (87,[1030,575,1720,960],'80d0c2eeed50ba38ae58df726e39727ce9781452b2e3fae89d4431f8548aaabc'),
    105: (87,[1020,1170,1770,1640],'d7d359f41b8dbb683844bdec0654cb249da8732a1c25adde2ae94e78bd851d3e'),
    106: (87,[920,1880,1810,2480],'c115ce4aad51091d040435cf65f47d727bb85b1b873f6c158118cccee2949e16'),
    108: (88,[820,680,1820,1000],'59301e60a5193328fcd06800cca9df837afc5f22b218f7b779c4c4c68e38f766'),
    112: (88,[900,2680,1980,2980],'30974f08156baf41e4f82e92899cbb68d592264598d79d520cef742c4abb65a0'),
}
assert set(map(int,audit10['figures'])) == set(figure_specs10)
for q, row in zip(tenth_batch, audit10['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys10[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (87 if n <=107 else 88)
    assert q['sourcePages'] == row['pdf_pages'] == ([87,88] if n==107 else [88,89] if n==112 else [q['sourcePage']])
    assert q['img'] == ([audit10['figures'][str(n)]['ref']] if n in figure_specs10 else [])
    assert q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for key,fig in audit10['figures'].items():
    n = int(key)
    assert (fig['printed_question'],fig['source_page'],fig['source_crop_xyxy'],fig['sha256']) == (n,*figure_specs10[n])
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for page,digest in audit10['source_page_render_sha256'].items():
    render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
audit11 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q113-124.json').read_text())
keys11 = dict(zip(map(str,range(113,125)), 'acdbaaadc bad'.replace(' ','')))
assert keys11 == {'113':'a','114':'c','115':'d','116':'b','117':'a','118':'a','119':'a','120':'d','121':'c','122':'b','123':'a','124':'d'}
eleventh_batch = [q for q in questions if 113 <= q['no'] <= 124]
assert [q['no'] for q in eleventh_batch] == [114,116,118,119,120,122,123,124]
assert audit11['chapter'] == bank['chapter'] and audit11['bank_file'] == name
assert audit11['source_pdf'] == source and audit11['source_sha256'] == source_sha
assert audit11['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit11['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit11['source_question_span'] == [113,124] and audit11['source_pdf_pages'] == [89,90,91]
assert audit11['source_page_render_sha256'] == {
    '89':'a3789e16b1311ff4f9ff42330cfd059fcb2f7a1305d3be7ae83b690d63ec2715',
    '90':'e1c2b9f196f8842c5766347fd4856d6c44c1b8f260d1ec8930acacd8d7be0d70',
    '91':'88bcef786f2c6c6e08c6edcb874388ad785a783558fb84332b4d79280bebc9d2'}
assert audit11['printed_key_pdf_page'] == 108 and audit11['printed_key_render_sha256'] == key_sha
assert audit11['verified_printed_keys'] == keys11
assert list(audit11['numbered_holds']) == ['113','115','117','121'] and all(audit11['numbered_holds'].values())
assert sha(canon(eleventh_batch)) == audit11['batch_questions_sha256'] == '7104c7b78993ca5aa17a1753f4c6391d04b0e3db7866d40f53e614f037743000'
assert [r['printed_question'] for r in audit11['published']] == [q['no'] for q in eleventh_batch]
figure_specs11 = {
    114: (89,[1030,1200,1770,1690],'af460b7d024c4eaa94ac0551b49ee0a72db311b8a1de220d25b982b652a5dc83'),
    119: (90,[1010,1310,1800,1810],'cf56f0a77bcf2090db8f1b2b539f6d812696de3ad59d7f7b975be3f3ef69ce3c'),
}
assert set(map(int,audit11['figures'])) == set(figure_specs11)
for q, row in zip(eleventh_batch, audit11['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys11[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == (89 if n<=116 else 90)
    assert q['sourcePages'] == row['pdf_pages'] == ([90,91] if n==124 else [q['sourcePage']])
    assert q['img'] == ([audit11['figures'][str(n)]['ref']] if n in figure_specs11 else [])
    assert q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for key,fig in audit11['figures'].items():
    n = int(key)
    assert (fig['printed_question'],fig['source_page'],fig['source_crop_xyxy'],fig['sha256']) == (n,*figure_specs11[n])
    raw = (ROOT / 'images' / fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
for page,digest in audit11['source_page_render_sha256'].items():
    render = ROOT / f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists():
        assert sha(render.read_bytes()) == digest
audit12 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q125-129.json').read_text())
keys12 = dict(zip(map(str,range(125,130)), 'cabcd'))
twelfth_batch = [q for q in questions if 125 <= q['no'] <= 129]
assert [q['no'] for q in twelfth_batch] == list(range(125,130))
assert audit12['chapter'] == bank['chapter'] and audit12['bank_file'] == name
assert audit12['source_pdf'] == source and audit12['source_sha256'] == source_sha
assert audit12['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit12['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit12['source_question_span'] == [125,129] and audit12['source_pdf_pages'] == [91]
assert audit12['source_page_render_sha256'] == {'91':'88bcef786f2c6c6e08c6edcb874388ad785a783558fb84332b4d79280bebc9d2'}
assert audit12['printed_key_pdf_page'] == 108 and audit12['printed_key_render_sha256'] == key_sha
assert audit12['verified_printed_keys'] == keys12 and audit12['numbered_holds'] == {}
assert sha(canon(twelfth_batch)) == audit12['batch_questions_sha256'] == 'd57bd0f54abecbd08b07247944c0afdad68764c96aa05c3e7b4bc010ada91c7d'
assert [r['printed_question'] for r in audit12['published']] == list(range(125,130))
assert audit12['figures'] == {'125':{'printed_question':125,'ref':'pdf-figures/biology-inheritance-dr-ali-v2-q125-gametes.png','source_page':91,'source_crop_xyxy':[320,330,2250,780],'sha256':'8f7452dfd40d7d99b673ac4e7a95eb5f6b20b3fe472a1e88443e08695ba27951'}}
fig12 = audit12['figures']['125']
raw12 = (ROOT / 'images' / fig12['ref']).read_bytes()
assert raw12.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw12) == fig12['sha256']
for q, row in zip(twelfth_batch, audit12['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'iv-dr-ali-v2-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys12[str(n)])-96
    assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
    assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
    assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == 91 and q['sourcePages'] == row['pdf_pages'] == [91]
    assert q['img'] == ([fig12['ref']] if n==125 else []) and q['optionImages'] == [[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render91 = ROOT / 'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-0091.jpg'
if render91.exists():
    assert sha(render91.read_bytes()) == audit12['source_page_render_sha256']['91']
audit13 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q130-146.json').read_text())
keys13 = dict(zip(map(str,range(130,147)), 'accdbabacbdbacbcb'))
thirteenth_batch = [q for q in questions if 130 <= q['no'] <= 146]
assert [q['no'] for q in thirteenth_batch] == [130,131,132,135,136,139,143,144,145,146]
assert audit13['chapter'] == bank['chapter'] and audit13['bank_file'] == name
assert audit13['source_pdf'] == source and audit13['source_sha256'] == source_sha
assert audit13['source_render_manifest_git_blob_sha'] == audit5['source_render_manifest_git_blob_sha']
assert audit13['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
assert audit13['source_question_span'] == [130,146] and audit13['source_pdf_pages'] == [91,92,93]
assert audit13['source_page_render_sha256'] == {
    '91':'88bcef786f2c6c6e08c6edcb874388ad785a783558fb84332b4d79280bebc9d2',
    '92':'9e4a326451386034476ddef71d4c591f1009d0ad6e044407fadd37f96393aec2',
    '93':'2afe5392af644c0109559a725233ebe43ddea38812686ae1f21756e40c0818e7'}
assert audit13['printed_key_pdf_page'] == 108 and audit13['printed_key_render_sha256'] == key_sha
assert audit13['verified_printed_keys'] == keys13
assert list(audit13['numbered_holds']) == list(map(str,(133,134,137,138,140,141,142))) and all(audit13['numbered_holds'].values())
assert sha(canon(thirteenth_batch)) == audit13['batch_questions_sha256'] == '36ee1217861c4eb5c8cfe997d6e9f6f7ff161933751a7ed23912ae9838929b6a'
assert [r['printed_question'] for r in audit13['published']] == [q['no'] for q in thirteenth_batch]
figure_specs13 = {
    130:(92,[540,145,2260,695],'8b09e546eb713e9dd32bff8fde0237f4b6d0083f20bdba501904e57c46cd769e'),
    132:(92,[810,1620,1870,2320],'bdbf09d13a7613e927c785500093f27447da8f92a698f2f8fb74cf9410113a96'),
    135:(93,[720,165,1780,550],'38b0738ae37d5c4498b14aec636fce53cd13bebcedbd842335dd1811525acf45'),
}
assert set(map(int,audit13['figures'])) == set(figure_specs13)
for q,row in zip(thirteenth_batch,audit13['published']):
    n=q['no'];page=91 if n==130 else 92 if n<=135 else 93
    assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys13[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page
    assert q['sourcePages']==row['pdf_pages']==([91,92] if n==130 else [92,93] if n==135 else [page])
    assert q['img']==([audit13['figures'][str(n)]['ref']] if n in figure_specs13 else [])
    assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for key,fig in audit13['figures'].items():
    n=int(key)
    assert (fig['printed_question'],fig['source_page'],fig['source_crop_xyxy'],fig['sha256'])==(n,*figure_specs13[n])
    raw=(ROOT/'images'/fig['ref']).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fig['sha256']
for page,digest in audit13['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-78-93/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
audit14 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q147-163.json').read_text())
keys14 = {'147':'d','148':'c','149':'a','150':'b','151':'c','152':'d','153':'d','154':'b','155':'d','156':'b','157':'b','158':'c','159':'c','160':'a','161':'b','162':'a','163':'c'}
fourteenth_batch = [q for q in questions if 147 <= q['no'] <= 163]
assert [q['no'] for q in fourteenth_batch] == [n for n in range(147,164) if n not in (147,151,153,159)]
assert audit14['chapter']==bank['chapter'] and audit14['bank_file']==name
assert audit14['source_pdf']==source and audit14['source_sha256']==source_sha
assert audit14['source_render_manifest_git_blob_sha']=='5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit14['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit14['source_question_span']==[147,163] and audit14['source_pdf_pages']==[93,94,95]
assert audit14['source_page_render_sha256']=={'93':'2afe5392af644c0109559a725233ebe43ddea38812686ae1f21756e40c0818e7',
    '94':'86791624fbef5c77af75807f1984c061213791f5515c9d5ccdf6506a937167d6',
    '95':'9a941149eb196bb3f6c5717a49484c526a123d04c4d03f83871771f955d3f8b2'}
assert audit14['printed_key_pdf_page']==108 and audit14['printed_key_render_sha256']==key_sha
assert audit14['verified_printed_keys']==keys14
assert list(audit14['numbered_holds'])==['147','151','153','159'] and all(audit14['numbered_holds'].values())
assert audit14['figures']=={}
assert sha(canon(fourteenth_batch))==audit14['batch_questions_sha256']=='a8fd6c02e59d0bcf3cca6f8d896fb9147cbf8232414499a499003e904baac06a'
assert [r['printed_question'] for r in audit14['published']]==[q['no'] for q in fourteenth_batch]
for q,row in zip(fourteenth_batch,audit14['published']):
    n=q['no'];page=94 if n<=158 else 95
    assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys14[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit14['source_page_render_sha256'].items():
    folder='volume-2-review-78-93' if page=='93' else 'volume-2-review-94-109'
    render=ROOT/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
audit15 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q164-176.json').read_text())
keys15 = {'164':'c','165':'d','166':'c','167':'c','168':'d','169':'c','170':'a','171':'b','172':'a','173':'d','174':'c','175':'b','176':'d'}
fifteenth_batch = [q for q in questions if 164<=q['no']<=176]
assert [q['no'] for q in fifteenth_batch]==[168,169,170,174,176]
assert audit15['chapter']==bank['chapter'] and audit15['bank_file']==name
assert audit15['source_pdf']==source and audit15['source_sha256']==source_sha
assert audit15['source_render_manifest_git_blob_sha']=='5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit15['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit15['source_question_span']==[164,176] and audit15['source_pdf_pages']==[95,96,97]
assert audit15['source_page_render_sha256']=={
    '95':'9a941149eb196bb3f6c5717a49484c526a123d04c4d03f83871771f955d3f8b2',
    '96':'32d5de40e81c739884bdfce60efdfa0add312ac511bfb2e509e033cacf0f3949',
    '97':'1c5470c14f98f9708f43aed9562b26684d878f319953aa90f496dce70fbc54d6'}
assert audit15['printed_key_pdf_page']==108 and audit15['printed_key_render_sha256']==key_sha
assert audit15['verified_printed_keys']==keys15
assert list(audit15['numbered_holds'])==list(map(str,(164,165,166,167,171,172,173,175)))
assert all(audit15['numbered_holds'].values()) and audit15['figures']=={}
assert sha(canon(fifteenth_batch))==audit15['batch_questions_sha256']=='557b2b379e7c65450d1174b892b1d55e23cabe58e7398dd0c2ea2fdf389101ca'
assert [r['printed_question'] for r in audit15['published']]==[q['no'] for q in fifteenth_batch]
for q,row in zip(fifteenth_batch,audit15['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys15[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==96 and q['sourcePages']==row['pdf_pages']==[96]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit15['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-94-109/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
audit16 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q177-195.json').read_text())
keys16 = {'177':'b','178':'b','179':'b','180':'c','181':'a','182':'d','183':'a','184':'c','185':'d','186':'c','187':'c','188':'b','189':'b','190':'c','191':'d','192':'b','193':'b','194':'a','195':'a'}
sixteenth_batch = [q for q in questions if 177<=q['no']<=195]
assert [q['no'] for q in sixteenth_batch]==[n for n in range(177,196) if n not in (180,187,191,193)]
assert audit16['chapter']==bank['chapter'] and audit16['bank_file']==name
assert audit16['source_pdf']==source and audit16['source_sha256']==source_sha
assert audit16['source_render_manifest_git_blob_sha']=='5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit16['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit16['source_question_span']==[177,195] and audit16['source_pdf_pages']==[97,98]
assert audit16['source_page_render_sha256']=={'97':'1c5470c14f98f9708f43aed9562b26684d878f319953aa90f496dce70fbc54d6',
    '98':'688a57f126e0551d6ca523448697a2a8e57e796846403f2a5a90cdfb1b215c27'}
assert audit16['printed_key_pdf_page']==108 and audit16['printed_key_render_sha256']==key_sha
assert audit16['verified_printed_keys']==keys16
assert list(audit16['numbered_holds'])==['180','187','191','193'] and all(audit16['numbered_holds'].values())
assert audit16['figures']=={}
assert sha(canon(sixteenth_batch))==audit16['batch_questions_sha256']=='ea95e2eed6e605c8c5b1eadb7a48b331e5324acef9606f40e6ec3e67ea48f3aa'
assert [r['printed_question'] for r in audit16['published']]==[q['no'] for q in sixteenth_batch]
for q,row in zip(sixteenth_batch,audit16['published']):
    n=q['no'];page=97 if n<=187 else 98
    assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys16[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit16['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-94-109/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
audit17 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q196-215.json').read_text())
keys17 = {'196':'b','197':'c','198':'b','199':'a','200':'b','201':'d','202':'b','203':'c','204':'d','205':'c','206':'b','207':'c','208':'a','209':'a','210':'b','211':'c','212':'d','213':'d','214':'d','215':'a'}
seventeenth_batch = [q for q in questions if 196<=q['no']<=215]
assert [q['no'] for q in seventeenth_batch]==[n for n in range(196,216) if n not in (198,207,208,210)]
assert audit17['chapter']==bank['chapter'] and audit17['bank_file']==name
assert audit17['source_pdf']==source and audit17['source_sha256']==source_sha
assert audit17['source_render_manifest_git_blob_sha']=='5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit17['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit17['source_question_span']==[196,215] and audit17['source_pdf_pages']==[98,99,100]
assert audit17['source_page_render_sha256']=={
    '98':'688a57f126e0551d6ca523448697a2a8e57e796846403f2a5a90cdfb1b215c27',
    '99':'ab765957195845615c277aa9b98861aec3ced07640e5450ea8a5a3a467a3b06a',
    '100':'615b169830983e45621df00a11a8f461072a462a2fe9b010097bf981e30ecec1'}
assert audit17['printed_key_pdf_page']==108 and audit17['printed_key_render_sha256']==key_sha
assert audit17['verified_printed_keys']==keys17
assert list(audit17['numbered_holds'])==['198','207','208','210'] and all(audit17['numbered_holds'].values())
assert audit17['figures']=={}
assert sha(canon(seventeenth_batch))==audit17['batch_questions_sha256']=='e7d7e4d61e25c0506f0aecc251cf4ec569bf442c0ddfc8276a77e44fcd53b566'
assert [r['printed_question'] for r in audit17['published']]==[q['no'] for q in seventeenth_batch]
for q,row in zip(seventeenth_batch,audit17['published']):
    n=q['no'];page=98 if n==196 else 99 if n<=206 else 100
    assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys17[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page
    assert q['sourcePages']==row['pdf_pages']==([98,99] if n==196 else [page])
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit17['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-94-109/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
audit18 = json.loads((ROOT / 'review-data/biology-inheritance-dr-ali-v2-q216-238.json').read_text())
keys18 = {'216':'d','217':'c','218':'c','219':'a','220':'b','221':'c','222':'c','223':'c','224':'a','225':'a','226':'d','227':'d','228':'c','229':'d','230':'b','231':'c','232':'c','233':'b','234':'c','235':'c','236':'d','237':'a','238':'b'}
eighteenth_batch = [q for q in questions if 216<=q['no']<=238]
assert [q['no'] for q in eighteenth_batch]==[n for n in range(216,239) if n not in (218,220,221,222,225,229,231,232,236,238)]
assert audit18['chapter']==bank['chapter'] and audit18['bank_file']==name
assert audit18['source_pdf']==source and audit18['source_sha256']==source_sha
assert audit18['source_render_manifest_git_blob_sha']=='5998891ae56382ce84f6d666497fbf1a73c4c326'
assert audit18['key_render_manifest_git_blob_sha']==audit['key_render_manifest_git_blob_sha']
assert audit18['source_question_span']==[216,238] and audit18['source_pdf_pages']==[100,101,102,103]
assert audit18['source_page_render_sha256']=={'100':'615b169830983e45621df00a11a8f461072a462a2fe9b010097bf981e30ecec1',
    '101':'7ef4fd4496361344229a35a2e31b8003d1e4c94a0fc0307a3df1865f748b9647',
    '102':'30e0a2292a0136959ac8b0e08da525b6844b9417ecec57f72bb538d790f05965',
    '103':'1d3cacd71997791bbc6d5d33aac7429f0139a0aa83397a51370a15d39a267361'}
assert audit18['printed_key_pdf_page']==108 and audit18['printed_key_render_sha256']==key_sha
assert audit18['verified_printed_keys']==keys18
assert list(audit18['numbered_holds'])==list(map(str,(218,220,221,222,225,229,231,232,236,238)))
assert all(audit18['numbered_holds'].values())
assert sha(canon(eighteenth_batch))==audit18['batch_questions_sha256']=='b96efce56a5ff1e975e879c542947e4c49fa0f33a8c9a5858b7ebedf00837bb7'
assert [r['printed_question'] for r in audit18['published']]==[q['no'] for q in eighteenth_batch]
assert audit18['figures']=={'226':{'printed_question':226,'ref':'pdf-figures/biology-inheritance-dr-ali-v2-q226-abo-pie.png',
    'source_page':102,'source_crop_xyxy':[1850,330,2520,900],
    'sha256':'77a082621bb8cdad951fccb37aea720f9e6b27ea9bfd7852ef34a1b94750138f'}}
raw18=(ROOT/'images'/audit18['figures']['226']['ref']).read_bytes()
assert raw18.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw18)==audit18['figures']['226']['sha256']
for q,row in zip(eighteenth_batch,audit18['published']):
    n=q['no'];page=100 if n==216 else 101 if n<=225 else 102 if n<=232 else 103
    assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys18[str(n)])-96
    assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
    assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==([100,101] if n==216 else [page])
    assert q['img']==([audit18['figures']['226']['ref']] if n==226 else [])
    assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit18['source_page_render_sha256'].items():
    render=ROOT/f'source-pdfs/dr-ali-review/volume-2-review-94-109/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes())==digest
# Complete Chapter 5 review: original numbering is a partition of published/held cells.
for number, span, pages, printed_keys, held, digest, page_hashes in [
    (19, (239,260), (103,104,105,106), 'adadadbdbbbacbcaaccdbd',
     (244,245,253,256,257), '735b8355f1f88dc5a86346cb3387a811866d949bf290af0af1a294dc8239d617', {'103': '1d3cacd71997791bbc6d5d33aac7429f0139a0aa83397a51370a15d39a267361', '104': '3e4799f9f2bf6274b62ce7eea663721e40384993792cdac7be0e150c14711134', '105': '1abd2fe6d6167b5c331e686ba1ef6937eb133c03377e776235d4f2a732f6299a', '106': 'ce13193bd50d3ec10ad9cf7a3c2332f74a26b52755376ba6829a4b5513bc681f'}),
    (20, (261,286), (106,107,108), 'aabbabdabdcbbcdbabdadbbdbd',
     (261,265,266,267,277,278,279,280,285,286), 'b54cdc5559485e9049bf276a9fdeb441d0e5099931379ac736594a8672c436bc', {'106': 'ce13193bd50d3ec10ad9cf7a3c2332f74a26b52755376ba6829a4b5513bc681f', '107': '17764591292b9f6cc920a0cd817c279ffb26ff79598e46d63f0cfa1e8b18317a', '108': '89fc98ad4c5f1276dce3b4bd239bbdd650f288c122a5a2d3cfedfeb649764e5e'}),
]:
    first, last = span
    current = json.loads((ROOT / f'review-data/biology-inheritance-dr-ali-v2-q{first}-{last}.json').read_text())
    rows = [q for q in questions if first <= q['no'] <= last]
    expected_keys = dict(zip(map(str, range(first, last+1)), printed_keys))
    assert len(printed_keys) == last-first+1 and len(rows) + len(held) == len(printed_keys)
    assert [q['no'] for q in rows] == [n for n in range(first,last+1) if n not in held]
    assert (current['chapter'],current['bank_file'],current['source_pdf'],current['source_sha256']) == (bank['chapter'],name,source,source_sha)
    assert current['source_render_manifest_git_blob_sha'] == '5998891ae56382ce84f6d666497fbf1a73c4c326'
    assert current['key_render_manifest_git_blob_sha'] == audit['key_render_manifest_git_blob_sha']
    assert current['source_question_span'] == [first,last] and current['source_pdf_pages'] == list(pages)
    assert current['source_page_render_sha256'] == page_hashes
    assert current['printed_key_pdf_page'] == 108 and current['printed_key_render_sha256'] == key_sha
    assert current['verified_printed_keys'] == expected_keys
    assert list(current['numbered_holds']) == list(map(str,held)) and all(current['numbered_holds'].values())
    assert current['batch_questions_sha256'] == digest == sha(canon(rows))
    assert [r['printed_question'] for r in current['published']] == [q['no'] for q in rows]
    for q, row in zip(rows, current['published']):
        n = q['no']
        page = (103 if n==239 else 104 if n<=250 else 105 if n<=257 else 106) if number==19 else (106 if n<=267 else 107 if n<=281 else 108)
        source_pages = [103,104] if n==239 else [page]
        assert q['id']==q['qKey']==row['id']==f'iv-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(expected_keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
        assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==source_pages
        assert q['img']==(['pdf-figures/biology-inheritance-dr-ali-v2-q241-consanguinity.png'] if n==241 else [])
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for page,digest in page_hashes.items():
        render = ROOT/f'source-pdfs/dr-ali-review/volume-2-review-94-109/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == digest
fig19 = {'241':{'printed_question':241,'ref':'pdf-figures/biology-inheritance-dr-ali-v2-q241-consanguinity.png',
    'source_page':104,'source_crop_xyxy':[335,875,2330,1220],
    'sha256':'7b7a88f7939a9d14e687d7ba7a39af0092aed4c0cbe613f3cd89ead2a1805571'}}
assert json.loads((ROOT/'review-data/biology-inheritance-dr-ali-v2-q239-260.json').read_text())['figures']==fig19
fig_raw = (ROOT/'images'/fig19['241']['ref']).read_bytes()
assert fig_raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(fig_raw)==fig19['241']['sha256']
assert json.loads((ROOT/'review-data/biology-inheritance-dr-ali-v2-q261-286.json').read_text())['figures']=={}
catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
assert catalog['files'].count(name) == 1
assert catalog['chapterCounts']['Biology|Principles of Inheritance and Variation'] == 1808
report = (ROOT / 'DR-ALI-TWO-VOLUME-PRACTICE-STATUS.md').read_text()
assert 'Chapter 5 Principles of Inheritance and Variation Q1–Q286: 207' in report
print('PASS Dr. Ali Inheritance Q1–Q286: 207 source/key/figure-reviewed cards, 79 numbered holds; chapter numbering complete')
