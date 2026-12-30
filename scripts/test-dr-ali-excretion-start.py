#!/usr/bin/env python3
"""Guard bounded Volume 1 Excretory Products Q1–Q257 with numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-excretory-products-and-their-elimination-dr-ali-ex1b.json'
chapter = 'Excretory Products and their Elimination'
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q1-22.json').read_text())
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert ledger['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf'] == bank['sourcePdf'] == source
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {
    '478-493': 'fc57763d889acff71db8b5c25c54805eb76f0bd6',
    '494-503': '07d5079e5a040fe066eee543944167e72b0d2c7e'}
assert ledger['chapter'] == bank['chapter'] == chapter and bank['subject'] == 'Biology'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 19 · source-reviewed Q1–Q257; 46 holds excluded'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 22]
assert ledger['source_pdf_pages'] == [478, 479] and ledger['printed_key_pdf_page'] == 501
assert ledger['source_page_render_sha256'] == {
    '478': 'fd8808f322f8794cd0926e859939386ecf2a59a83bb344a2c09effe1b96702af',
    '479': 'd4ebeeaacb2079a75ad8b7fab5b1b51407cf8a3ac864bee0fbc98116d1d90e4b'}
assert ledger['printed_key_render_sha256'] == '772aaf0c8d310d6f3624868b522e61c47b41e2a07cba23444f35316f7fc673d9'
letters = 'bcd cdd bdbd acbb ddcc aacd'.replace(' ', '')
assert len(letters) == 22
keys = dict(zip(range(1, 23), letters))
assert ledger['verified_printed_keys'] == {str(n): k for n, k in keys.items()}
assert set(ledger['numbered_holds']) == {'6', '8'}
assert sha(canon(ledger['numbered_holds'])) == 'ad972149725d62d248470d8bd707d659479c7744071ef9c7ce36a78c01fbaa05'
assert all(h['printed_key'] == keys[int(n)] and h['reason'] and h['source_pdf_pages'] == [478]
           for n, h in ledger['numbered_holds'].items())
assert ledger['figures'] == {}
cards = [q for q in bank['questions'] if q['no'] <= 22]
assert len(cards) == 20 and [q['no'] for q in cards] == [n for n in range(1, 23) if n not in (6, 8)]
assert sha(canon(cards)) == ledger['batch_questions_sha256'] == '2ae5843e3977a97f671008a5f15bf7dac2372b6d9635e228b75fbb70edd373e9'
assert [row['printed_question'] for row in ledger['published']] == [q['no'] for q in cards]
for q, row in zip(cards, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (478 if n <= 15 else 479)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
for pg, digest, folder in [(478, ledger['source_page_render_sha256']['478'], '478-493'),
                           (479, ledger['source_page_render_sha256']['479'], '478-493'),
                           (501, ledger['printed_key_render_sha256'], '494-503')]:
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{pg:04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest

second = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q23-32.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert second[field] == ledger[field]
assert second['source_question_span'] == [23, 32] and second['source_pdf_pages'] == [479, 480]
assert second['source_page_render_sha256'] == {
    '479': 'd4ebeeaacb2079a75ad8b7fab5b1b51407cf8a3ac864bee0fbc98116d1d90e4b',
    '480': '96473ab759f4f9e977614cfc9e5861619c932ada079207e44a031868cefcf3ca'}
second_keys = dict(zip(range(23, 33), 'cbbdbbcacd'))
assert second['verified_printed_keys'] == {str(n): k for n, k in second_keys.items()}
assert set(second['numbered_holds']) == {'23', '24'}
assert sha(canon(second['numbered_holds'])) == '66e3e0dc9c11cfb61cfdd59e87b33ff37ddcd3b253ae4b893a1f0dbe569456c7'
assert all(h['printed_key'] == second_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {479, 480}
           for n, h in second['numbered_holds'].items())
assert second['figures'] == {}
more = [q for q in bank['questions'] if 23 <= q['no'] <= 32]
assert len(more) == 8 and [q['no'] for q in more] == list(range(25, 33))
assert sha(canon(more)) == second['batch_questions_sha256'] == '3252e0c8367b829c2ba09e2944602b7c1a4616845d2e41a533ea6f06fca54afa'
assert [r['printed_question'] for r in second['published']] == [q['no'] for q in more]
for q, row in zip(more, second['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(second_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 480 and q['sourcePages'] == row['pdf_pages'] == [480]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
image = R / 'source-pdfs/dr-ali-review/volume-1-review-478-493/pdf-page-0480.jpg'
if image.exists():
    assert sha(image.read_bytes()) == second['source_page_render_sha256']['480']
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 32] + [6, 8, 23, 24]) == list(range(1, 33))


third = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q33-70.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert third[field] == ledger[field]
assert third['source_question_span'] == [33, 70] and third['source_pdf_pages'] == [481, 482, 483, 484]
assert third['source_page_render_sha256'] == {
    '481': 'efe4f852ad8bac0de079ba0d660441454260fecda56400449dc59e0ce95a5dc6',
    '482': 'c7ca07b043f42a04645bf4553e34a479a3d2efa6925e4b0af1172777876c16ad',
    '483': 'c06462644fcf34d8bbf3de2e7e6277a2bf4dc0f92e8261ffa641bc0400d12caf',
    '484': '0b11358cdc0659c36f534cb666729e1df7549e63eb56c97e8765534ee9c8000c'}
third_keyletters = 'aadacaac' + 'adcbcbbdbb' + 'ccadbdadbd' + 'dbcbddabbb'
third_keys = dict(zip(range(33, 71), third_keyletters))
assert len(third_keyletters) == 38
assert third['verified_printed_keys'] == {str(n): third_keys[n] for n in range(33, 71)}
assert set(third['numbered_holds']) == {'45', '54', '56'}
assert sha(canon(third['numbered_holds'])) == '8b91af4d960d26b8ec4684eaa5c43f579cf5f896366605c2e2e01cb5a8d297e4'
assert all(h['printed_key'] == third_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {481, 482, 483, 484}
           for n, h in third['numbered_holds'].items())
assert third['figures'] == {}
last = [q for q in bank['questions'] if 33 <= q['no'] <= 70]
assert len(last) == 35 and [q['no'] for q in last] == [n for n in range(33, 71) if n not in (45, 54, 56)]
assert sha(canon(last)) == third['batch_questions_sha256'] == 'fc284c68f0b0e0fc045ce010c3ad7c2be631804865966d35b1be3135b7ce3154'
assert [r['printed_question'] for r in third['published']] == [q['no'] for q in last]
for q, row in zip(last, third['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(third_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == q['sourcePages'][0] and q['sourcePages'] == row['pdf_pages']
    assert set(q['sourcePages']) <= {481, 482, 483, 484}
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
for pg, digest in third['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-478-493/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 70] + [6, 8, 23, 24, 45, 54, 56]) == list(range(1, 71))


fourth = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q71-105.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert fourth[field] == ledger[field]
assert fourth['source_question_span'] == [71, 105] and fourth['source_pdf_pages'] == [485, 486, 487]
assert fourth['source_page_render_sha256'] == {
    '485': 'c9f9539b5fbcb576cafe874eae912fd38f3673a505b1891ca4d6f9ea0e543d40',
    '486': 'db61b0be4e1e54b358b189cf33044b91a85ead96da856389543da9792dcbdea5',
    '487': '60caa55e47cbd057cf43c8eb78a2bc07b60fc55f643f9604c4d868bdff829907'}
fourth_keyletters = 'dcdddbcadd' + 'dddbcbacca' + 'abbdbccbad' + 'dbcdc'
fourth_keys = dict(zip(range(71, 106), fourth_keyletters))
assert len(fourth_keyletters) == 35
assert fourth['verified_printed_keys'] == {str(n): fourth_keys[n] for n in range(71, 106)}
assert set(fourth['numbered_holds']) == {'75', '79', '85', '87', '92', '97', '101'}
assert sha(canon(fourth['numbered_holds'])) == 'd25081f7494e69fe41274ce80f3b617ded8a9d8e5106b9252a85ae7d501fd55e'
assert all(h['printed_key'] == fourth_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {485, 486, 487}
           for n, h in fourth['numbered_holds'].items())
assert fourth['figures'] == {}
end = [q for q in bank['questions'] if 71 <= q['no'] <= 105]
assert len(end) == 28 and [q['no'] for q in end] == [n for n in range(71, 106) if n not in (75, 79, 85, 87, 92, 97, 101)]
assert sha(canon(end)) == fourth['batch_questions_sha256'] == 'fb52664df0e75101b1f3796e5f937b383bd9569159dced861b5c81b82f628026'
assert [r['printed_question'] for r in fourth['published']] == [q['no'] for q in end]
for q, row in zip(end, fourth['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(fourth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == q['sourcePages'][0] and q['sourcePages'] == row['pdf_pages']
    assert set(q['sourcePages']) <= {485, 486, 487}
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
for pg, digest in fourth['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-478-493/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 105] + [6, 8, 23, 24, 45, 54, 56, 75, 79, 85, 87, 92, 97, 101]) == list(range(1, 106))


fifth = json.loads((R / 'review-data/biology-excretion-dr-ali-v1-q106-150.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert fifth[field] == ledger[field]
assert fifth['source_question_span'] == [106, 150] and fifth['source_pdf_pages'] == [488, 489, 490, 491]
assert fifth['source_page_render_sha256'] == {
    '488': 'ae8dff2114641d3e21363411680fb3f0a67b7d6e8e9dc9ea8b703d86040eee6a',
    '489': 'cab17c56e072ee0ad50b274aacca78bf89ad006d0a50e507ba82c12688da1695',
    '490': 'c7f9603ec7dc9bf02b8e385c4551597cfb3bbcaf6a9e1917c3276680ac6c6b6d',
    '491': 'b5395e11371f2c4388896276c8636b531cdc5c99b85ccc1579b7ec5ba9b07988'}
fifth_keyletters = 'caacb' + 'bbabbabdac' + 'ddcbcddccc' + 'dbaaddcdbb' + 'bbcdbcadca'
fifth_keys = dict(zip(range(106, 151), fifth_keyletters))
assert len(fifth_keyletters) == 45
assert fifth['verified_printed_keys'] == {str(n): fifth_keys[n] for n in range(106, 151)}
assert set(fifth['numbered_holds']) == {'106', '107', '108', '124', '126', '128', '136', '141', '143'}
assert sha(canon(fifth['numbered_holds'])) == '305f3a727eee9a55e3cbd20085b95dc3bdaa6388824a03c785a882b04e835631'
assert all(h['printed_key'] == fifth_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {488, 489, 490, 491}
           for n, h in fifth['numbered_holds'].items())
assert fifth['figures'] == {}
final = [q for q in bank['questions'] if 106 <= q['no'] <= 150]
assert len(final) == 36 and [q['no'] for q in final] == [n for n in range(106, 151) if str(n) not in fifth['numbered_holds']]
assert sha(canon(final)) == fifth['batch_questions_sha256'] == 'fa6eb309d99861a3058de3b714e25e8d99797887f4df9a9fcba3abba0646f517'
assert [r['printed_question'] for r in fifth['published']] == [q['no'] for q in final]
for q, row in zip(final, fifth['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(fifth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == q['sourcePages'][0] and q['sourcePages'] == row['pdf_pages']
    assert set(q['sourcePages']) <= {488, 489, 490, 491}
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
for pg, digest in fifth['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-478-493/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 150] + [6, 8, 23, 24, 45, 54, 56, 75, 79, 85, 87, 92, 97, 101, 106, 107, 108, 124, 126, 128, 136, 141, 143]) == list(range(1, 151))


# Final two page-bounded batches, including cross-page questions Q177 and Q188.
remainder = [
    (151, 203, 'adbaacacaa' + 'cbdaddbacb' + 'bacacdcbca' + 'ddcbadcbcb' + 'acdadbdcac' + 'cdd',
     {155, 156, 157, 162, 166, 169, 173, 176, 180},
     'b3385b6f68a9dc1f655776b7862678276d14ac6bf4c5ee6cb86c4af9cc426b5b',
     'e1de64497caf88b16f2cf0d38ddc5e58bff13b7e2c2b9e8a6cc1a05ac44a37b3',
     {'492': 'b9eeb96e47aa73cb74a789d142839283800e60ca143799c167ae71dc925be96d',
      '493': 'a6075aefc5ec8ce67c03fb88dacbd578931f55026662fd7dc86bb363c33fdaea',
      '494': 'f0adf0a3e1c9b120af8eee48eeea3e141f515db7f79fefcb1b615343a6598b2e',
      '495': '6e6ae99ee058a4d0fb00f021b0c9f3f1fd4a50a7738a076fbb69e13f318ccd8e'}),
    (204, 257, 'cbdbbda' + 'bddbcacadb' + 'acddccdbcd' + 'bbdbdbbdbc' + 'daabcccccc' + 'ababccd',
     {211, 219, 221, 223, 224, 225, 230, 231, 232, 243, 248, 253, 255, 256},
     '79a27c20a6d5c7ce6e943fa46bfb53af89ac2da5d39aa17350314548a7d9152e',
     '61955151d092e16b8061165d1f7023d149250ada608504fb127b32a495bcc242',
     {'496': '27f256a5ef3477231812231eb553eaa99fd7b1ede69fde74c2865f35293a29df',
      '497': '0754409fa2b177064fea71cce80e67436d6a82a334d5b4a86f22b7971eb5832e',
      '498': '2db2ec40f5ccdd8a303790fe6546dba8ee43b8a330e1941a594718609643dae1',
      '499': 'ef4e906e2b07e22610278f287dc665088bd50da7232b412cd88506cc15ce086e',
      '500': '75156f0b5333d4c3bf82aed64d4312a532343ae31974153dbc5b58f6fb69974e'}),
]
for first, last_no, keyletters, hold_nums, card_digest, hold_digest, page_hashes in remainder:
    batch = json.loads((R / f'review-data/biology-excretion-dr-ali-v1-q{first}-{last_no}.json').read_text())
    for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
                  'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
        assert batch[field] == ledger[field]
    assert batch['source_question_span'] == [first, last_no]
    assert batch['source_pdf_pages'] == list(map(int, page_hashes)) and batch['source_page_render_sha256'] == page_hashes
    assert len(keyletters) == last_no-first+1
    batch_keys = dict(zip(range(first, last_no+1), keyletters))
    assert batch['verified_printed_keys'] == {str(n): batch_keys[n] for n in range(first, last_no+1)}
    assert set(map(int, batch['numbered_holds'])) == hold_nums
    assert sha(canon(batch['numbered_holds'])) == hold_digest and batch['figures'] == {}
    assert all(h['printed_key'] == batch_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= set(map(int, page_hashes))
               for n, h in batch['numbered_holds'].items())
    selected = [q for q in bank['questions'] if first <= q['no'] <= last_no]
    assert [q['no'] for q in selected] == [n for n in range(first, last_no+1) if n not in hold_nums]
    assert sha(canon(selected)) == batch['batch_questions_sha256'] == card_digest
    assert [r['printed_question'] for r in batch['published']] == [q['no'] for q in selected]
    for q, row in zip(selected, batch['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'excretion-dr-ali-v1-q{n:03d}'
        assert q['a'] == row['printed_key'] == ord(batch_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == q['sourcePages'][0] and q['sourcePages'] == row['pdf_pages']
        assert set(q['sourcePages']) <= set(map(int, page_hashes))
        assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
        assert q['sourcePdf'] == source and q['lockOrder'] is True
        assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(choice.encode()) for choice in q['o']] == row['ordered_choices_sha256']
    for pg, digest in page_hashes.items():
        folder = '478-493' if int(pg) <= 493 else '494-503'
        image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
        if image.exists():
            assert sha(image.read_bytes()) == digest
all_holds = set().union({6, 8, 23, 24, 45, 54, 56, 75, 79, 85, 87, 92, 97, 101, 106, 107, 108, 124, 126, 128, 136, 141, 143}, *(batch[3] for batch in remainder))
assert len(all_holds) == 46 and len(bank['questions']) == 211
assert sorted([q['no'] for q in bank['questions']] + list(all_holds)) == list(range(1, 258))

index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1
assert index['chapterCounts']['Biology|Excretory Products and their Elimination'] == 1261
print('PASS Volume 1 Excretion Q1–Q257: 211 scored, 46 numbered holds; production unverified')
