#!/usr/bin/env python3
"""Guard complete Volume 1 Locomotion Q1–Q194 numbering and source-reviewed scored cards."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-locomotion-and-movement-dr-ali-ex1b.json'
chapter = 'Locomotion and Movement'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-locomotion-dr-ali-v1-q1-30.json').read_text())
assert ledger['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf'] == bank['sourcePdf'] == source
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {
    '502-517': '4beb6f696bfebf935321d191813e0ecc8dc46f91',
    '518-521': '3bed21c163e70d777027e1e769c7d616238cd4e4'}
assert ledger['chapter'] == bank['chapter'] == chapter and bank['subject'] == 'Biology'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 20 · source-reviewed Q1–Q194; 28 holds excluded'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 30]
assert ledger['source_pdf_pages'] == [502, 503, 504] and ledger['printed_key_pdf_page'] == 521
assert ledger['source_page_render_sha256'] == {
    '502': '517e1f9cf40c8538d930a4f41c81ba750e65ea81c151bebd089d19be4fc23de2',
    '503': '22e77cea7a38729bf7b781430a05823ab0f33eb068af5ed499a42f81b225bc80',
    '504': '6b75ebc80d41a0bc89db94e0b753fdbdcb47c3eeee5a2a449352ba15e6d054e0'}
assert ledger['printed_key_render_sha256'] == 'baad01a5faaf549b1d72dae8beb8f54909960020bac21f782bafbe362ee5b149'
keys = dict(zip(range(1, 31), 'dcbbdddcdb' + 'cddcdab cbd'.replace(' ', '') + 'dacccbccad'))
# Explicitly guard each letter, including the non-unique / figure-held cells.
assert len(keys) == 30
assert ledger['verified_printed_keys'] == {str(n): keys[n] for n in range(1, 31)}
assert set(ledger['numbered_holds']) == {'2', '3', '20', '22', '30'}
assert sha(canon(ledger['numbered_holds'])) == '0709c778527c7d11cfcef9890d9c864d9a445b6a967e3a4768ed47140056cce4'
assert all(h['printed_key'] == keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {502, 503, 504}
           for n, h in ledger['numbered_holds'].items())
assert ledger['figures'] == {}
cards = [q for q in bank['questions'] if q['no'] <= 30]
assert len(cards) == 25 and [q['no'] for q in cards] == [n for n in range(1, 31) if n not in (2, 3, 20, 22, 30)]
assert sha(canon(cards)) == ledger['batch_questions_sha256'] == '02c8ee1d7ded203c4ed214e53de7c6d357a37b7d17e3aac9034efe60cefc40ce'
assert [r['printed_question'] for r in ledger['published']] == [q['no'] for q in cards]
for q, row in zip(cards, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'locomotion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (502 if n <= 10 else 503 if n <= 21 else 504)
    assert q['sourcePages'] == row['pdf_pages'] == [q['sourcePage']]
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg, digest in ledger['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-502-517/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
image = R / 'source-pdfs/dr-ali-review/volume-1-review-518-521/pdf-page-0521.jpg'
if image.exists():
    assert sha(image.read_bytes()) == ledger['printed_key_render_sha256']
assert sorted([q['no'] for q in cards] + [2, 3, 20, 22, 30]) == list(range(1, 31))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Locomotion and Movement'] == 1084

second = json.loads((R / 'review-data/biology-locomotion-dr-ali-v1-q31-55.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert second[field] == ledger[field]
assert second['source_question_span'] == [31, 55] and second['source_pdf_pages'] == [505, 506, 507]
assert second['source_page_render_sha256'] == {
    '505': 'b7f9935a7bddc61c0fa9e66b62fdf0d19eaf68d754db2d110864348f0eefa4e0',
    '506': '4ebde9e061dde9f108e16506aae5e5b1c511af5f14e7e33ca9f6770bfef37311',
    '507': '83f65fa9fc214ad0d4e710017059651a3363684cd375d84581106179f627cd0c'}
second_keys = dict(zip(range(31, 56), 'ccbbcacbab' + 'badbbbdabc' + 'badab'))
assert second['verified_printed_keys'] == {str(n): second_keys[n] for n in range(31, 56)}
assert set(second['numbered_holds']) == {'31', '41', '44', '47', '55'}
assert sha(canon(second['numbered_holds'])) == 'f062e91f928990cd9ff504acb88681e007aab37e8fce9d4b953c45aeb648f465'
assert all(h['printed_key'] == second_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {505, 506, 507}
           for n, h in second['numbered_holds'].items())
assert second['figures'] == {}
selected = [q for q in bank['questions'] if 31 <= q['no'] <= 55]
assert len(selected) == 20 and [q['no'] for q in selected] == [n for n in range(31, 56) if str(n) not in second['numbered_holds']]
assert sha(canon(selected)) == second['batch_questions_sha256'] == '5876a5f7b8b76d95c7559f90de3c75a7bf67bcdb50133c530ac8821766358fb1'
assert [r['printed_question'] for r in second['published']] == [q['no'] for q in selected]
for q, row in zip(selected, second['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'locomotion-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(second_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == (505 if n <= 40 else 506 if n <= 43 else 507)
    assert q['sourcePages'] == row['pdf_pages'] == ([505, 506] if n == 40 else [q['sourcePage']])
    assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
    assert q['sourcePdf'] == source and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for pg, digest in second['source_page_render_sha256'].items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-502-517/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 55] + [2, 3, 20, 22, 30, 31, 41, 44, 47, 55]) == list(range(1, 56))

# Fixed, separately page-bounded chapter ledgers; keys and image hashes are not
# inferred from the bank's own metadata. The page ranges include cross-page Q127/Q145.
completed_batches = [
    (56, 90, 'cbbbabdcdcabbdabbabcddcdbcdddcacdcb', {61, 74, 79, 88},
     '20f5acfe32698a908627adfd301eca14901599768a7f698e80ad85fb0bcd83ba',
     '402f3e01b5d24ead5e0902f9078c832c765982017158616b961ce4e437360355',
     {'508': '92a426f96f43f65712df1e209484092870f9ca39a209f97b9f5e2c0ec0d995a3',
      '509': '144a290d66e2ac70d50c1c3cdc5a66fb7972e54e22e7586f2840146e7c94dcfe',
      '510': 'd78a06845e62f112774474d3d134fc251b4a60d70b480567c169800db9eb46ad'}),
    (91, 126, 'babcddadddbcbbbcbaabbaacdbcdddaaadab', {109, 110, 113, 115, 123},
     '2101fa79f79963375b6dfb7070357f61d1fa6ae59fa52d8d7b5190ad0ff01e20',
     '32568e481e77a973f211789380f31ffa317cc68db6d2307d349a2cffca8a7ea3',
     {'511': '9f010572bc4352235177178e0cc521676029d912266778584db488b9e6475ebd',
      '512': 'bd05df0b71c4fdd7913217baf67cdaca036b638152a1977b54cebdcf428b23bc',
      '513': '77925f91008b817a5c0ec3ecff2396af8ff413878d9a50b514a0c54a49fa500a',
      '514': '5d3d25d200a60bdc56edd556a0575a1f9b2c166aa8ac703e44b60764eb03f6c5'}),
    (127, 169, 'bdbdacdbcbaccdadcdcbbbbbdadcdccdbaaccaacdcc', {129, 131, 141, 155, 158},
     'efb615d98185ba01e93fe9e458c4b01379c5947bc21a6172f4d95c3178b07d71',
     '0f90603478074be69502d4e98488b6646acb4ddf5f37e82e171786d755bd2123',
     {'514': '5d3d25d200a60bdc56edd556a0575a1f9b2c166aa8ac703e44b60764eb03f6c5',
      '515': 'efffbef00b0331952f17aeda4c678a84a42921aa25aaeea36d5a29bec894185b',
      '516': '4672bbd3b3a65be1e275f5c438f7fa0080dd3353699f18def80ccb5abac495d2',
      '517': '8781b10a28857c65fb2041b2fe7fa228aa47ce898a193f3652a9e5f431474e78',
      '518': '51ba3db331dc6f4c9585e893b78a53aa03d70a0f4583d35a1473d3cd8743e22e'}),
    (170, 194, 'ddbdcbdbaccaadadbdbdcbdbb', {175, 178, 182, 188},
     'bfed0e955be7bbeba6e391ea56e014d9753138857710464524bc7bbd10f1c714',
     '4ec5c22098acee10c099d3c4af30ee4eb4f7325c64ba769471e13bf9ed3ab68b',
     {'519': '643ca6227b96b86c0df8289ee68b1a4fb2eb29a4c1fa361d66deae3c9d19a5d5',
      '520': '5be6297e14b1faef9bddfccedd2996bf15bd45cea140d7de853aa279d177be61'}),
]
for first, last, letters, hold_nums, card_digest, hold_digest, image_hashes in completed_batches:
    batch = json.loads((R / f'review-data/biology-locomotion-dr-ali-v1-q{first}-{last}.json').read_text())
    for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
                  'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
        assert batch[field] == ledger[field]
    assert batch['status'] == ('COMPLETE CHAPTER-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED' if last == 194 else ledger['status'])
    assert batch['source_question_span'] == [first, last]
    assert batch['source_pdf_pages'] == list(map(int, image_hashes)) and batch['source_page_render_sha256'] == image_hashes
    assert len(letters) == last-first+1
    printed = dict(zip(range(first, last+1), letters))
    assert batch['verified_printed_keys'] == {str(n): printed[n] for n in range(first, last+1)}
    assert set(map(int, batch['numbered_holds'])) == hold_nums
    assert sha(canon(batch['numbered_holds'])) == hold_digest and batch['figures'] == {}
    assert all(h['printed_key'] == printed[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= set(map(int, image_hashes))
               for n, h in batch['numbered_holds'].items())
    batch_cards = [q for q in bank['questions'] if first <= q['no'] <= last]
    assert [q['no'] for q in batch_cards] == [n for n in range(first, last+1) if n not in hold_nums]
    assert sha(canon(batch_cards)) == batch['batch_questions_sha256'] == card_digest
    assert [r['printed_question'] for r in batch['published']] == [q['no'] for q in batch_cards]
    for q, row in zip(batch_cards, batch['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'locomotion-dr-ali-v1-q{n:03d}'
        assert q['a'] == row['printed_key'] == ord(printed[n])-96 and q['acceptedCorrect'] == [q['a']-1]
        if n <= 69: expected = [508]
        elif n <= 79: expected = [509]
        elif n <= 90: expected = [510]
        elif n <= 102: expected = [511]
        elif n <= 109: expected = [512]
        elif n <= 116: expected = [513]
        elif n <= 126: expected = [514]
        elif n == 127: expected = [514, 515]
        elif n <= 131: expected = [515]
        elif n <= 144: expected = [516]
        elif n == 145: expected = [516, 517]
        elif n <= 156: expected = [517]
        elif n <= 169: expected = [518]
        elif n <= 183: expected = [519]
        else: expected = [520]
        assert q['sourcePage'] == row['pdf_page'] == expected[0]
        assert q['sourcePages'] == row['pdf_pages'] == expected
        assert set(expected) <= set(map(int, image_hashes))
        assert q['c'] == q['topic'] == chapter and q['source'] == 'dr-ali' and q['section'] == 'ex1b'
        assert q['sourcePdf'] == source and q['lockOrder'] is True
        assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
    for pg, digest in image_hashes.items():
        folder = '502-517' if int(pg) <= 517 else '518-521'
        image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
        if image.exists():
            assert sha(image.read_bytes()) == digest
all_holds = {2, 3, 20, 22, 30, 31, 41, 44, 47, 55}
all_holds.update(*(row[3] for row in completed_batches))
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 20 · source-reviewed Q1–Q194; 28 holds excluded'
assert len(all_holds) == 28 and len(bank['questions']) == 166
assert sorted([q['no'] for q in bank['questions']] + list(all_holds)) == list(range(1, 195))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Locomotion and Movement'] == 1084
print('PASS Volume 1 Locomotion Q1–Q194: 166 scored, 28 holds; production unverified')
