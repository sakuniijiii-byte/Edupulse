#!/usr/bin/env python3
"""Guard Volume 1 Body Fluids Q1–Q283 scored cards and all numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-body-fluids-and-circulation-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Body Fluids and Circulation'
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-body-fluids-dr-ali-v1-q1-23.json').read_text())
assert ledger['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf'] == bank['sourcePdf'] == source
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {
    '447-462': 'cbb605b6100ef1684153bc891bdc2f215d5d4546',
    '463-477': 'd3fc4df7ee97741845133d7da830ce99d48d6fa7'}
assert ledger['chapter'] == bank['chapter'] == chapter and bank['subject'] == 'Biology'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 18 · source-reviewed Q1–Q283; 67 holds excluded'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 23]
assert ledger['source_pdf_pages'] == [447, 448] and ledger['printed_key_pdf_page'] == 477
assert ledger['source_page_render_sha256'] == {
    '447': '35e4c8bf900caccaeed7a1d84d4f9de4cfbd77a29aeaa81cecfdceda721c27ad',
    '448': 'e0b97b75dccfa2c69c3684fecfe7032f8bf4cd215dff493dc5fe3b21a10ddae3'}
assert ledger['printed_key_render_sha256'] == '27fb3742df98f0b0d4b81c7fa5a47fec11ba39cd64ed774eff19057143346559'
keys = dict(enumerate('cdabbaaacccddcadcadadbc', 1))
assert len(keys) == 23 and ledger['verified_printed_keys'] == {str(k): v for k, v in keys.items()}
assert set(ledger['numbered_holds']) == {'21', '23'}
assert sha(canon(ledger['numbered_holds'])) == '93d17b987103cf41fc57d456a9e1a4c0c3af274a92d8b3a392df6555d04ab454'
assert all(ledger['numbered_holds'][str(n)]['printed_key'] == keys[n] for n in (21, 23))
assert ledger['figures'] == {}
cards = [q for q in bank['questions'] if q['no'] <= 23]
assert len(cards) == 21 and [q['no'] for q in cards] == [n for n in range(1, 24) if n not in (21, 23)]
assert sha(canon(cards)) == ledger['batch_questions_sha256'] == '266d149efd28ebd4dad9dd42c4798ef59755d7683ba65c3000e657ceb8da9e0c'
assert [p['printed_question'] for p in ledger['published']] == [q['no'] for q in cards]
for q, row in zip(cards, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'body-fluids-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n]) - 96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (447 if n <= 13 else 448)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True and q['img'] == row['figure_refs'] == []
    assert q['optionImages'] == [[], [], [], []] and q['s'] and len(q['o']) == 4
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest, folder in [(447, ledger['source_page_render_sha256']['447'], '447-462'),
                             (448, ledger['source_page_render_sha256']['448'], '447-462'),
                             (477, ledger['printed_key_render_sha256'], '463-477')]:
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{page:04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
index = json.loads((R / 'data/practice-bank-index.json').read_text())
# The second bounded batch uses the same source/key render manifests but does
# not revise the first batch's source/key/card fingerprints.
next_batch = json.loads((R / 'review-data/biology-body-fluids-dr-ali-v1-q24-43.json').read_text())
assert next_batch['status'] == ledger['status']
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert next_batch[field] == ledger[field]
assert next_batch['source_question_span'] == [24, 43] and next_batch['source_pdf_pages'] == [449, 450]
assert next_batch['source_page_render_sha256'] == {
    '449': '5698761a898916f1953748a141b16aa0e78f0b5e6b7dceaaad25187364c9f239',
    '450': 'b9a14b0c79fc09b66c600840eaea186ac2bc0a448a2c59a5881b73224b1d0435'}
next_keys = dict(zip(range(24, 44), 'cbabacccdbcaaadadcdc'))
assert next_batch['verified_printed_keys'] == {str(k): v for k, v in next_keys.items()}
assert set(map(int, next_batch['numbered_holds'])) == {27, 28, 31, 32, 35, 37}
assert sha(canon(next_batch['numbered_holds'])) == '2043c50f79d22f3ca51ef9efe4c81964d6ec0b72919c7adecda8865d925e65d1'
for n, hold in next_batch['numbered_holds'].items():
    assert hold['reason'] and hold['printed_key'] == next_keys[int(n)]
assert next_batch['figures'] == {}
more = [q for q in bank['questions'] if 24 <= q['no'] <= 43]
assert len(more) == 14 and [q['no'] for q in more] == [n for n in range(24, 44) if n not in (27, 28, 31, 32, 35, 37)]
assert sha(canon(more)) == next_batch['batch_questions_sha256'] == '7b714ee9ff648c92b142a27cf0b367a000de78894bd917dfaef835b974b74c3e'
for q, row in zip(more, next_batch['published']):
    n = q['no']
    assert row['printed_question'] == n and q['id'] == q['qKey'] == row['id'] == f'body-fluids-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(next_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (449 if n <= 34 else 450)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['lockOrder'] and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, digest in next_batch['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-447-462/pdf-page-{int(page):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
# Append-only ledgers for the next two bounded source-page batches.
extra = [
    ('q44-65', 44, 65, 'cbdabadccbcdaddaaacdbc', set(),
     'db35db3114841215820f3b7cc18b2a5fd87b3f22f87332cc96d0362b26d54ece',
     [451, 452], {
         '451': '9d2283b41b46beaa531f3f4c432eda3462199a6bb707806e54287364146509c0',
         '452': 'c1e3c1219763f2b6f4a1e56caa129f46b2035072e5c7df8fdff4b3844885293e'}, {
         'pdf-figures/biology-body-fluids-dr-ali-v1-q44-hearts.png': '23d2d4c5bfa6eb96d5d885594528db99c6550ddd045853fcac87471b241a8c27',
         'pdf-figures/biology-body-fluids-dr-ali-v1-q45-circulation.png': '9d6683d7ddf67aa3cd8c13f91b4ff51704d62a940f28cc2d91ebffdb748d3249'}, None),
    ('q66-89', 66, 89, 'bbadacaddbbcdbadabaddbda', {77, 81},
     '6fcffd3824d3cb7b9d89b0ef89462d307881d1841824a7bd8d355008cdcfcc87',
     [452, 453, 454], {
         '452': 'c1e3c1219763f2b6f4a1e56caa129f46b2035072e5c7df8fdff4b3844885293e',
         '453': 'aeee8d5d135bc50ea2aba314cc9c6a08ef18e731df5313012872e3dea3c3cf46',
         '454': 'e47a3b591aa8523d0daee948f0c251653dfce0327c6ade035824890b7417a8af'}, {},
     'ff0d2181bedac6445b79a00aaf72af9d9ff0aa72fad4ef59c5f88441ad919e33'),
    ('q90-108', 90, 108, 'bcdcdbbabccabcdaccc', {91, 93, 94, 96, 97, 99},
     '2cff3394d00adb0b2b048ae4444ca73bcc47b74fa3ca4a4483bf6533f2b2b705',
     [454, 455, 456, 457], {
         '454': 'e47a3b591aa8523d0daee948f0c251653dfce0327c6ade035824890b7417a8af',
         '455': 'e265b5e070d9c2414087a6d7139d9cdacdae9b4a79d8e62f165b7fb94e398b43',
         '456': '6c6bd4eaff5b058a401370056d312f27a66ebb87aaae2ec6c9963005f8aa5407',
         '457': 'df87a62678782fc43136b87f17a44e16f9a5da8a514d93169d8b83bc71687eb7'}, {},
     '0a17c6c8b0f6e9c714d5ad9b955426a5066d45f400244e5a1818ca919dafa80f'),
    ('q109-128', 109, 128, 'dcbcaaccacacdbdcacbc', {115, 120, 124, 128},
     '8f1efcd00f5e2980a2536b792186bd5ee0ec207b42f52236d0adce5e0e737b6b',
     [457, 458, 459], {
         '457': 'df87a62678782fc43136b87f17a44e16f9a5da8a514d93169d8b83bc71687eb7',
         '458': 'e2b3f2e763a66bc21d6a86a87d864a21754bbb10d75865755e91bd1db79b4c4c',
         '459': 'bb412a9b56a23d2b5c88a8200b0a3b4ff8b4e88cc78670c773a07770537a26d1'}, {},
     '8c2062f1a13da727904208432939103f71d21c2bdce2685ffa78ee2919eb84db'),
    ('q129-158', 129, 158, 'addacbbbcadbddacddcabcbcccabbb',
     {129, 130, 131, 132, 133, 134, 135, 137, 148, 149, 152, 154},
     '8324b5a5513b4d87e6e3c25f0920f9949a08ef5076e75046b2d80ef1f795cbfd',
     [459, 460, 461, 462, 463], {
         '459': 'bb412a9b56a23d2b5c88a8200b0a3b4ff8b4e88cc78670c773a07770537a26d1',
         '460': 'ec49eb3730c5ecf0794a58a98dffd682e1800355ec21372b1df1a5d6735cf98c',
         '461': 'ee38e5f25ea7388bbc441263bff20ce7fd33a78ba82bbb44bab2bebc753b6753',
         '462': 'ff410824d549914cf7b6a42898e58b80c8ab2c08f45db9359ca1f3f14be925bb',
         '463': '8fed8dbe72d8df73e819566bfeb37db4139e21324a7062d6a0f35406e0c896a2'}, {
         'pdf-figures/biology-body-fluids-dr-ali-v1-q136-oxygen-curve.png': '1ae32d31547ce70da8f68e256f06092a0dc8c0f35da4b3a935f13280806d2e50'},
     '02b73c91affab3a809cb4737021de5a04ea098a09980c27196b3a2350891d611'),
    ('q159-183', 159, 183, 'aacabbcbbbabdddbdaabdccac',
     {162, 168, 170, 171, 174, 175, 178, 179, 182},
     '854ef763cdd46c1f0d7635e44e158a351693ba8e3de62e74a73f96e011404f20',
     [464, 465, 466], {
         '464': '8f4beb43d1780d58d1b246a7f1c068a41ad5dc01805f9ee30557efbca93721ba',
         '465': '0459c4e3249a111c22eb4291609e735473e79254d7769cf74ce133ce9db419d9',
         '466': '47daa256a04648be57e4b92bcdc143e731dc44b96cbceaf53d061ad0e8ddf130'}, {},
     '6935e895cfd97d1c4835750189602bb502aadb77f89770376bb0120c68c9e641'),
    ('q184-205', 184, 205, 'accabdcccd aabbdcabdadb'.replace(' ', ''),
     {184, 185, 186, 189, 193, 196, 199, 203},
     'c6a5fe073c2a3743c47ba2dd297dd46b55fc5062fc622a5e3474e553c6203ee8',
     [467, 468, 469], {
         '467': '880ee87c698c45a4fbce598054a51dcf58bb4aa3b737333e00985113d2bbb2b6',
         '468': 'aaa407a65779497ec0484cc716e47c012caa70b2148dab0b2a227c9a9cf7cd0f',
         '469': '6a18b24635742a1be3675c676f55dadb188b7bd45c7a180d5833982d22b7ddea'}, {},
     'c7b5e51e5ac803cb6ab807011dc07a16a837c821c86b88a73cb3a7909b39d7d9'),
    ('q206-223', 206, 223, 'dacdcbabdababcbcca', {214, 215, 217, 218},
     '521244aa74f521a19d8aa3c55721400af58434144f9bdb358845018d5eaea0d8',
     [469, 470], {
         '469': '6a18b24635742a1be3675c676f55dadb188b7bd45c7a180d5833982d22b7ddea',
         '470': '452701be76f175a7c813834a0bf75be2dae8083deb1c26d2d74ca9f8a746cd04'}, {},
     '4ad8e9aaf4e0be200ee7f06a6d190e3ee94d7fc96227dc8fd0e20e18eb2d4b5a'),
    ('q224-252', 224, 252, 'bcbcddabddadcccdbaacabaabdabd', {226, 227, 236, 241, 245, 246},
     'f3c52507fce3d43700e4d379b977280cddc460cc46c5d3c8a59329ad6dc0e0e3',
     [471, 472], {
         '471': '220f915d363a44b309d874088dab7c93e38be0138f78a64f38b38f823a7b2b87',
         '472': '22528f7011262b4a1edda5f3dd26694bd56046e6678a2877b4f9e8f83c2dd39a'}, {},
     'bc176a1ad78d8d08d71fe471d001249288550c50ea28433de29d3d5b638a5ca6'),
    ('q253-283', 253, 283, 'bacdaabacacbadccbddcbdccccdacaa',
     {253, 257, 258, 262, 263, 276, 279, 280},
     '3925e04af9cd1ba306a839434b57ce394aff29ae77a730c2b6719a709a89002d',
     [473, 474, 475, 476], {
         '473': '50ff972652e938f40a9bb80d6dbae022cb63e85a770fdcd9d4c4dfecdb6aa7e8',
         '474': 'b06a56489eb1d959e63c8042c988c107309c4d76d118acea757840c3b88ee41e',
         '475': '854a917b4c53ff0f46020b642f764b5c0ec3c33638527e58a5c4db79464b0151',
         '476': '35c99580e65baae267415865665de7a5f69024798a3c3496a30fd2a910c6076c'}, {},
     '88005dd4e13bad03fb4a468bf4bee17573113bd4cc5ecdf180b09e7768df8166'),
]
for label, first, last, keyletters, holds, digest, pages, page_hashes, figures, hold_digest in extra:
    batch = json.loads((R / f'review-data/biology-body-fluids-dr-ali-v1-{label}.json').read_text())
    assert batch['status'] == ledger['status']
    for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
                  'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
        assert batch[field] == ledger[field]
    assert batch['source_question_span'] == [first, last] and batch['source_pdf_pages'] == pages
    assert batch['source_page_render_sha256'] == page_hashes
    letters = dict(zip(range(first, last+1), keyletters))
    assert len(keyletters) == last-first+1
    assert batch['verified_printed_keys'] == {str(n): letters[n] for n in range(first, last+1)}
    assert set(map(int, batch['numbered_holds'])) == holds
    if hold_digest is not None:
        assert sha(canon(batch['numbered_holds'])) == hold_digest
    else:
        assert batch['numbered_holds'] == {}
    for n, row in batch['numbered_holds'].items():
        assert row['reason'] and row['printed_key'] == letters[int(n)] and set(row['source_pdf_pages']).issubset(pages)
    assert batch['figures'] == figures
    for ref, image_digest in figures.items():
        image = R / 'images' / ref
        assert image.read_bytes().startswith(b'\x89PNG\r\n\x1a\n') and sha(image.read_bytes()) == image_digest
    selected = [q for q in bank['questions'] if first <= q['no'] <= last]
    assert [q['no'] for q in selected] == [n for n in range(first, last+1) if n not in holds]
    assert sha(canon(selected)) == batch['batch_questions_sha256'] == digest
    assert [r['printed_question'] for r in batch['published']] == [q['no'] for q in selected]
    for q, row in zip(selected, batch['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'body-fluids-dr-ali-v1-q{n:03d}'
        assert q['a'] == row['printed_key'] == ord(letters[n])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == q['sourcePages'][0] and q['sourcePages'] == row['pdf_pages']
        assert set(q['sourcePages']).issubset(pages)
        assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] and set(q['img']).issubset(figures)
        assert q['optionImages'] == [[], [], [], []] and q['s'] and len(q['o']) == 4
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for pg, image_digest in page_hashes.items():
        folder = '447-462' if int(pg) <= 462 else '463-477'
        image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
        if image.exists():
            assert sha(image.read_bytes()) == image_digest
all_holds = {21, 23, 27, 28, 31, 32, 35, 37, 77, 81, 91, 93, 94, 96, 97, 99, 115, 120, 124, 128, 129, 130, 131, 132, 133, 134, 135, 137, 148, 149, 152, 154, 162, 168, 170, 171, 174, 175, 178, 179, 182, 184, 185, 186, 189, 193, 196, 199, 203, 214, 215, 217, 218, 226, 227, 236, 241, 245, 246, 253, 257, 258, 262, 263, 276, 279, 280}
assert len(all_holds) == 67 and len(bank['questions']) == 216 and sorted([q['no'] for q in bank['questions']] + list(all_holds)) == list(range(1, 284))
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Body Fluids and Circulation'] == 1468
print('PASS Volume 1 Body Fluids Q1–Q283: 216 scored, 67 numbered holds; production unverified')
