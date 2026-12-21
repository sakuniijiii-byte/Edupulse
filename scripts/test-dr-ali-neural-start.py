#!/usr/bin/env python3
"""Guard full Neural Control Q1–Q237 disposition with 35 active numbered holds; historical batch ledgers retained."""
import hashlib
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-neural-control-and-coordination-dr-ali-ex1b.json'
resolved = {4, 5, 17, 18, 19, 22}
resolved_later = {26, 72, 174, 175, 176}
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Neural Control and Coordination'
bank = json.loads((R / 'data' / name).read_text())
assert bank['sourceId'] == 'dr-ali' and bank['sourceLabel'] == 'Dr. Ali' and bank['exercise'] == 'ex1b'
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 21 · source-reviewed Q1–Q237; 35 holds excluded'
assert bank['subject'] == 'Biology' and bank['sourcePdf'] == source and bank['chapter'] == chapter
batches = [
    (1, 22, 'dcdcadaddbbcbbdcbcacab', {4, 5, 8, 12, 17, 18, 19, 22},
     'b52549383b55ebfe407dd82ae757686732b62351da7cf83a8c11132d83b62928',
     '0ee57767151deb33a42f40f47ae734f2f048d39d743468cc7b76cf87ecf0b9a7',
     {'522': '719d91887369639c4dd7802b894b8a9ac1d386c81e55c68ddca2a8d5f2592e8d',
      '523': '054b41aa7bd56afe35c0e4862a52e13a2a10cec4cc3cb184635c5549e4e41fea',
      '524': 'f4696814754e32df652bb4b46b457e1b5fe6f0d5bc3990d8807b7db8d4dc2554',
      '525': '18d3a9ba46d4fc03a66a2f1168e5dea188677e53b88162dd3003650e12a8d2a6'}),
    (23, 54, 'bcbacaadaabdabbddccaacdabcbbcbac', {26, 40, 42},
     '60b6d21b2d5d2fb5a1340fbd1fd23e1ebba5014b61df5c274a503857f1556fbb',
     '77deb46542be14197d881073392821720a5fe3f9f17431dd3f26966134263663',
     {'526': '2bbfa2b2f892d69c5d694e3cb2de1b08e952ee20d7cf48741969a31f3fc6998e',
      '527': 'ff723e763846a2b51f8a0f5527159470cb0bb429f99affae079d173e87189421',
      '528': 'd15adfc72b27ec01c6c5972d61f338615f849672bfba3fa53b05b9a69aea2608'}),
]
for first, last, letters, held, cards_sha, holds_sha, hashes in batches:
    d = json.loads((R / f'review-data/biology-neural-dr-ali-v1-q{first}-{last}.json').read_text())
    assert d['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert d['source_pdf'] == source and d['chapter'] == chapter and d['bank_file'] == name
    assert d['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
    assert d['source_render_manifest_git_blob_shas'] == {
        '522-537': '4186897e7db29a30c02e4e4774bfc7f90c901bfc',
        '538-548': '1c212ff1776d42ca26f2b8e7a3f976fe0d29fa19'}
    assert d['printed_key_pdf_page'] == 548
    assert d['printed_key_render_sha256'] == 'df0f8168f738445db8e0bfecea0338f59687a1cc5ec6d70687b04ad264af786f'
    assert d['source_question_span'] == [first, last]
    assert d['source_pdf_pages'] == list(map(int, hashes)) and d['source_page_render_sha256'] == hashes
    assert len(letters) == last-first+1
    keys = dict(zip(range(first, last+1), letters))
    assert d['verified_printed_keys'] == {str(n): keys[n] for n in range(first, last+1)}
    assert set(map(int, d['numbered_holds'])) == held and sha(canon(d['numbered_holds'])) == holds_sha
    assert d['figures'] == {}
    assert all(h['printed_key'] == keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= set(map(int, hashes))
               for n, h in d['numbered_holds'].items())
    selected = [q for q in bank['questions'] if first <= q['no'] <= last and q['no'] not in (resolved | resolved_later)]
    assert [q['no'] for q in selected] == [n for n in range(first, last+1) if n not in held]
    assert sha(canon(selected)) == d['batch_questions_sha256'] == cards_sha
    assert [row['printed_question'] for row in d['published']] == [q['no'] for q in selected]
    for q, row in zip(selected, d['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'neural-dr-ali-v1-q{n:03d}'
        assert q['a'] == row['printed_key'] == ord(keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
        if n <= 5: expected = [522]
        elif n <= 16: expected = [523]
        elif n <= 19: expected = [524]
        elif n <= 22: expected = [525]
        elif n <= 35: expected = [526]
        elif n == 36: expected = [526, 527]
        elif n <= 42: expected = [527]
        else: expected = [528]
        assert q['sourcePage'] == row['pdf_page'] == expected[0]
        assert q['sourcePages'] == row['pdf_pages'] == expected
        assert set(expected) <= set(map(int, hashes))
        assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
        assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
    for pg, digest in hashes.items():
        image = R / f'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-{int(pg):04}.jpg'
        if image.exists():
            assert sha(image.read_bytes()) == digest
image = R / 'source-pdfs/dr-ali-review/volume-1-review-538-548/pdf-page-0548.jpg'
if image.exists():
    assert sha(image.read_bytes()) == 'df0f8168f738445db8e0bfecea0338f59687a1cc5ec6d70687b04ad264af786f'
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 54] + list((batches[0][3] | batches[1][3])-resolved-resolved_later)) == list(range(1, 55))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Neural Control and Coordination'] == 338

third = json.loads((R / 'review-data/biology-neural-dr-ali-v1-q55-92.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert third[field] == d[field]
third_hashes = {
    '529': 'b4b74dd04597041c84fece55b23233627950aa508c1d543ef30ff74810b36e4c',
    '530': '049371cc02c401c5c08cf8a03bf38dd4dffb003af0dc8869fc9258abca31cbff',
    '531': '62d19d337ab95bdf8fb460de800ad9ee5ec894a55141cc4a4999241e85b6dbce',
    '532': '581b938dec1b1d219acd430c415603a8d397ac3b7d69e7dcb4d0999f6bb7db28',
}
assert third['source_question_span'] == [55, 92]
assert third['source_pdf_pages'] == [529, 530, 531, 532] and third['source_page_render_sha256'] == third_hashes
# Source p.548 key letters Q55–Q92, fixed independently of the bank.
third_letters = 'dcdbcdacaaacbabbdbdabcaaaabcadacdcdcbc'
assert len(third_letters) == 38
third_keys = dict(zip(range(55, 93), third_letters))
assert third['verified_printed_keys'] == {str(n): third_keys[n] for n in range(55, 93)}
assert set(third['numbered_holds']) == {'59', '62', '65', '72', '73', '74', '77', '81', '88'}
assert sha(canon(third['numbered_holds'])) == 'ac270bcb25bdc39c95239f1cc40c2e385a2d943816a12cb008b89d586ba0a5ee'
assert third['figures'] == {}
assert all(h['printed_key'] == third_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {529, 530, 531, 532}
           for n, h in third['numbered_holds'].items())
third_cards = [q for q in bank['questions'] if 55 <= q['no'] <= 92 and q['no']!=72]
assert [q['no'] for q in third_cards] == [n for n in range(55, 93) if str(n) not in third['numbered_holds']]
assert sha(canon(third_cards)) == third['batch_questions_sha256'] == '33fb76a22d399a4bc241475a788664e094a54819786300d0736cdc64df07ee78'
assert [r['printed_question'] for r in third['published']] == [q['no'] for q in third_cards]
for q, row in zip(third_cards, third['published']):
    n = q['no']
    expected = 529 if n <= 65 else 530 if n <= 72 else 531 if n <= 77 else 532
    assert q['id'] == q['qKey'] == row['id'] == f'neural-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(third_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == expected
    assert q['sourcePages'] == row['pdf_pages'] == [expected]
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in third_hashes.items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 21 · source-reviewed Q1–Q237; 35 holds excluded'
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 92] + list((batches[0][3] | batches[1][3] | set(map(int, third['numbered_holds'])))-resolved-resolved_later)) == list(range(1, 93))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Neural Control and Coordination'] == 338

fourth = json.loads((R / 'review-data/biology-neural-dr-ali-v1-q93-131.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert fourth[field] == third[field]
fourth_hashes = {
    '532': '581b938dec1b1d219acd430c415603a8d397ac3b7d69e7dcb4d0999f6bb7db28',
    '533': '99454e15cde344c8dedc6311eafc38aa5470c8400ca6a4994dd035ae1ad275f6',
    '534': 'fc8fed0ef2f388b622e75dddb8a51dbc97865981ae540128b3db4dce480c24e5',
    '535': 'eb246eca767a95a527d838c3041c23ae197e64cdd7d1dec03eac95e2de951f60',
}
assert fourth['source_question_span'] == [93, 131]
assert fourth['source_pdf_pages'] == [532, 533, 534, 535] and fourth['source_page_render_sha256'] == fourth_hashes
# Source p.548 printed key letters Q93–Q131.
fourth_letters = 'ddacaddcbcdadbddcbaacbaccbcccdbacbaabbd'
assert len(fourth_letters) == 39
fourth_keys = dict(zip(range(93, 132), fourth_letters))
assert fourth['verified_printed_keys'] == {str(n): fourth_keys[n] for n in range(93, 132)}
assert set(fourth['numbered_holds']) == {'98', '99', '105', '113'}
assert sha(canon(fourth['numbered_holds'])) == '048338f25f0969596495d6c058bed3c3554e303e7c8a110420299078d174b19e'
assert fourth['figures'] == {}
assert all(h['printed_key'] == fourth_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {532, 533, 534, 535}
           for n, h in fourth['numbered_holds'].items())
fourth_cards = [q for q in bank['questions'] if 93 <= q['no'] <= 131]
assert [q['no'] for q in fourth_cards] == [n for n in range(93, 132) if str(n) not in fourth['numbered_holds']]
assert sha(canon(fourth_cards)) == fourth['batch_questions_sha256'] == '4a02911c5a3d89379ae5d631c2f5a91b31b095380cd5ebf6415958432c8315a3'
assert [row['printed_question'] for row in fourth['published']] == [q['no'] for q in fourth_cards]
for q, row in zip(fourth_cards, fourth['published']):
    n = q['no']
    expected = [532, 533] if n == 93 else [533] if n <= 101 else [534] if n <= 112 else [535]
    assert q['id'] == q['qKey'] == row['id'] == f'neural-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(fourth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == expected[0]
    assert q['sourcePages'] == row['pdf_pages'] == expected
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in fourth_hashes.items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 21 · source-reviewed Q1–Q237; 35 holds excluded'
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 131] + list((batches[0][3] | batches[1][3] | set(map(int, third['numbered_holds'])) | set(map(int, fourth['numbered_holds'])))-resolved-resolved_later)) == list(range(1, 132))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Neural Control and Coordination'] == 338

fifth = json.loads((R / 'review-data/biology-neural-dr-ali-v1-q132-173.json').read_text())
for field in ('status', 'source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert fifth[field] == fourth[field]
fifth_hashes = {
    '536': '426a9c53b341f8af57ce5316e298cbc2e5155e32dbe3220a3c9f4697b3b3ab0c',
    '537': '8769f9e3af1ad8d9e9b618546ffe83fb90df7b9eb38acf1e210a686f1b402b62',
    '538': '9eac7b335a6c0c1cf100ef61e8e44bdce2ac4e96702068d3c034c5591b606ba0',
    '539': '88385a65c8fb193bbcf65f46c1cb50dc15d8bb37f5c4fe7f05d868d353e1ff5f',
}
assert fifth['source_question_span'] == [132, 173]
assert fifth['source_pdf_pages'] == [536, 537, 538, 539] and fifth['source_page_render_sha256'] == fifth_hashes
# Source p.548 printed key letters Q132–Q173.
fifth_letters = 'addbbccccbbaaaadaabbdbcdcddaadccbcddddcccc'
assert len(fifth_letters) == 42
fifth_keys = dict(zip(range(132, 174), fifth_letters))
assert fifth['verified_printed_keys'] == {str(n): fifth_keys[n] for n in range(132, 174)}
assert set(fifth['numbered_holds']) == {'145', '146', '147', '172'}
assert sha(canon(fifth['numbered_holds'])) == '06538b848e776a40f61e648e1e3dfcb36b290df2f0cb5e24ee159b814788e535'
assert fifth['figures'] == {}
assert all(h['printed_key'] == fifth_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= {536, 537, 538, 539}
           for n, h in fifth['numbered_holds'].items())
fifth_cards = [q for q in bank['questions'] if 132 <= q['no'] <= 173]
assert [q['no'] for q in fifth_cards] == [n for n in range(132, 174) if str(n) not in fifth['numbered_holds']]
assert sha(canon(fifth_cards)) == fifth['batch_questions_sha256'] == '76033a7b7d6a647c45ed393ba28da97159257fbe39d08d2a8c25054183ad0d89'
assert [row['printed_question'] for row in fifth['published']] == [q['no'] for q in fifth_cards]
for q, row in zip(fifth_cards, fifth['published']):
    n = q['no']
    expected = 536 if n <= 144 else 537 if n <= 147 else 538 if n <= 161 else 539
    assert q['id'] == q['qKey'] == row['id'] == f'neural-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(fifth_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == expected
    assert q['sourcePages'] == row['pdf_pages'] == [expected]
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in fifth_hashes.items():
    folder = '522-537' if int(pg) <= 537 else '538-548'
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 21 · source-reviewed Q1–Q237; 35 holds excluded'
all_holds = batches[0][3] | batches[1][3] | set(map(int, third['numbered_holds'])) | set(map(int, fourth['numbered_holds'])) | set(map(int, fifth['numbered_holds']))
assert len(all_holds) == 28
assert sorted([q['no'] for q in bank['questions'] if q['no'] <= 173] + list(all_holds-resolved-resolved_later)) == list(range(1, 174))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Neural Control and Coordination'] == 338

final_batch = json.loads((R / 'review-data/biology-neural-dr-ali-v1-q174-237.json').read_text())
for field in ('source_pdf', 'source_sha256', 'source_render_manifest_git_blob_shas',
              'chapter', 'printed_key_pdf_page', 'printed_key_render_sha256', 'bank_file'):
    assert final_batch[field] == fifth[field]
assert final_batch['status'] == 'COMPLETE CHAPTER-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
last_hashes = {
    '540': 'f803470b92a711a20fd3b8eaf9fa5a8d1a1b09e66f28416ded22115474b4126b',
    '541': '631a2b52c4f866a25135006a971e434f15ede849310ba922811c18a441cf3cdd',
    '542': '8213e48aa75d0300515e0d4d86b52089aa04483b95fefa840a6433cc8478cd52',
    '543': '8ea43aedc2b33aad6c19bf3dd4fd53a1f64f496c6d16c75905d497ed87a31795',
    '544': '3eb02b82baad865aeadd87da141113be58ee2c888b947c4612c8bf87e747cf08',
    '545': '5c6272642a84562f0e97ab8926a2868663bfe4ec02e00debecf0cb453c840590',
    '546': '9b743506000cbb68a4fa284aa14ec01cf0608f84ccab1e5a8b95cf0ebe267f8e',
    '547': '9559e7d02dfd0e54ce6768faa59612b1b080d399c5a3aaf9527946733a66a93c',
}
assert final_batch['source_question_span'] == [174, 237]
assert final_batch['source_pdf_pages'] == list(range(540, 548)) and final_batch['source_page_render_sha256'] == last_hashes
# Printed grid p.548, including literal digit 4 for held Q235.
last_keys_string = 'cabdcaadcabdccddbacbcdccddbdcbacbcdbbdcaadbcdcabdcddcbdaaacbb4ad'
assert len(last_keys_string) == 64
last_keys = dict(zip(range(174, 238), last_keys_string))
assert final_batch['verified_printed_keys'] == {str(n): last_keys[n] for n in range(174, 238)}
assert set(map(int, final_batch['numbered_holds'])) == {174, 175, 176, 178, 179, 180, 185, 188, 189, 190, 194, 195, 200, 216, 222, 225, 235, 237}
assert sha(canon(final_batch['numbered_holds'])) == '941828587b8006e15de3f87f36d0ac871fd65490fba36d699e96ac03afe871fc'
assert final_batch['figures'] == {}
assert final_batch['numbered_holds']['235']['printed_key'] == '4'
assert all(h['printed_key'] == last_keys[int(n)] and h['reason'] and set(h['source_pdf_pages']) <= set(range(540, 548))
           for n, h in final_batch['numbered_holds'].items())
last_cards = [q for q in bank['questions'] if 174 <= q['no'] <= 237 and q['no'] not in {174,175,176}]
assert [q['no'] for q in last_cards] == [n for n in range(174, 238) if str(n) not in final_batch['numbered_holds']]
assert sha(canon(last_cards)) == final_batch['batch_questions_sha256'] == '81cc795fe7b83063b415b8e32fef58426c743f281fa22273ec42e611872ecfe1'
assert [row['printed_question'] for row in final_batch['published']] == [q['no'] for q in last_cards]
for q, row in zip(last_cards, final_batch['published']):
    n = q['no']
    expected = (540 if n <= 177 else 541 if n <= 182 else 542 if n <= 188 else 543 if n <= 193
                else 544 if n <= 202 else 545 if n <= 215 else 546 if n <= 224 else 547)
    assert q['id'] == q['qKey'] == row['id'] == f'neural-dr-ali-v1-q{n:03d}'
    assert q['a'] == row['printed_key'] == ord(last_keys[n])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == expected
    assert q['sourcePages'] == row['pdf_pages'] == [expected]
    assert q['sourcePdf'] == source and q['c'] == q['topic'] == chapter
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['lockOrder'] is True
    assert q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['s'] and len(q['o']) == 4 and sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(option.encode()) for option in q['o']] == row['ordered_choices_sha256']
for pg, digest in last_hashes.items():
    image = R / f'source-pdfs/dr-ali-review/volume-1-review-538-548/pdf-page-{int(pg):04}.jpg'
    if image.exists():
        assert sha(image.read_bytes()) == digest
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 21 · source-reviewed Q1–Q237; 35 holds excluded'
all_holds = batches[0][3] | batches[1][3] | set(map(int, third['numbered_holds'])) | set(map(int, fourth['numbered_holds'])) | set(map(int, fifth['numbered_holds'])) | set(map(int, final_batch['numbered_holds']))
assert len(all_holds) == 46 and len(all_holds-resolved-resolved_later) == 35 and len(bank['questions']) == 202
assert sorted([q['no'] for q in bank['questions']] + list(all_holds-resolved-resolved_later)) == list(range(1, 238))
index = json.loads((R / 'data/practice-bank-index.json').read_text())
# Independently resolved figure holds; historical Q1–Q22 batch is SHA-pinned above.
# The original source diagram and lettered alternatives remain visible in each crop.
import shutil, subprocess
expected_resolutions = {
    4: (522, 3, 'q004-organisation', [175,540,1170,1075], '88f3a4338768e785fe46a282ca8f58d1a1b0ef9671b56a3abc333af928bedf97'),
    5: (522, 1, 'q005-fibres', [170,1070,1060,1460], '451318e6e4eda39bc8d3b3d51633c19033f541cb7161ea9d9ea32f9299fa5514'),
    17: (524, 2, 'q017-neuron', [130,85,1090,720], '029da70af827bac6c692be15092bf368b636175e83e5da2c93a3a386b48bb477'),
    18: (524, 3, 'q018-cns', [130,710,1130,1055], '6dce4f115407d12feaa75ad9320cc59521853a8a2f42c0ba0d3ad974837fab0c'),
    22: (525, 2, 'q022-neuron', [100,608,1130,1456], '9c0e46e0a840faf97d0ea1ff20adfd5b64ffe68871ae3c30249e8bdfc2797a4a'),
}
assert set(expected_resolutions) == resolved-{19}
original = json.loads((R/'review-data/biology-neural-dr-ali-v1-q1-22.json').read_text())
for n,(page,key,suffix,xyxy,digest) in expected_resolutions.items():
    rec = json.loads((R/f'review-data/biology-neural-dr-ali-v1-q{n:03}-figure-resolution.json').read_text())
    q = next(q for q in bank['questions'] if q['no'] == n)
    ref=f'pdf-figures/biology-neural-dr-ali-v1-{suffix}.png'
    fig=rec['figure']; raw=(R/'images'/ref).read_bytes()
    assert rec['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
    assert rec['source_pdf']==source and rec['source_sha256']==original['source_sha256']
    assert rec['chapter']==chapter and rec['bank_file']==name
    assert rec['printed_question']==n and rec['source_pdf_page']==page and rec['source_pdf_pages']==[page]
    assert rec['source_page_render_sha256']=={str(page):original['source_page_render_sha256'][str(page)]}
    assert rec['printed_key_pdf_page']==548 and rec['printed_key_render_sha256']==original['printed_key_render_sha256']
    assert rec['printed_key']==key and original['numbered_holds'][str(n)]['printed_key']==chr(key+96)
    assert rec['original_hold_audit']=='biology-neural-dr-ali-v1-q1-22.json'
    assert rec['id']==q['id']==q['qKey']==f'neural-dr-ali-v1-q{n:03}'
    assert q['a']==key and q['acceptedCorrect']==[key-1]
    assert q['sourcePage']==page and q['sourcePages']==[page] and q['sourcePdf']==source
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['c']==q['topic']==chapter
    assert q['lockOrder'] is True and q['img']==[ref] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert rec['stem_sha256']==sha(q['q'].encode())
    assert rec['ordered_choices_sha256']==[sha(x.encode()) for x in q['o']]
    assert rec['question_sha256']==sha(canon(q))
    assert fig['ref']==ref and fig['source_page']==page and fig['source_crop_xyxy']==xyxy
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and fig['sha256']==sha(raw)==digest
    source_jpg=R/f'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-{page:04}.jpg'
    if shutil.which('convert') and source_jpg.exists():
        x0,y0,x1,y1=xyxy
        crop_pixels=subprocess.check_output(['convert',str(source_jpg),'-crop',f'{x1-x0}x{y1-y0}+{x0}+{y0}','+repage','-depth','8','gray:-'])
        committed_pixels=subprocess.check_output(['convert',str(R/'images'/ref),'-depth','8','gray:-'])
        assert crop_pixels==committed_pixels
# Four independently resolved source-figure holds from original PDF pp.530–531 and p.540.
new_resolutions={
    72:(third,[530,531],2,'biology-neural-dr-ali-v1-q55-92.json',[
        ('q072-reflex-diagram',530,[135,975,980,1425],'28b0fa50c26cde0da8d46379373baf6dcc9573911151040f3c71a610332e0889'),
        ('q072-reflex-choices',531,[140,100,1150,300],'7697d15c2331e380a4f940d5c39bae413cdbfaef02005abbd0c6082bbfbb09fe')]),
    174:(final_batch,[540],3,'biology-neural-dr-ali-v1-q174-237.json',[
        ('q174-breathing',540,[145,80,1055,505],'50d6818de346c99619ed888363358fa71ae5c5cc03be3d7fff288a7b7324ec12')]),
    175:(final_batch,[540],1,'biology-neural-dr-ali-v1-q174-237.json',[
        ('q175-memory',540,[140,500,1050,880],'f8008f5551ec0748d2af00351003f53f1ca3e976aebb935af15404a5fe18be42')]),
    176:(final_batch,[540],2,'biology-neural-dr-ali-v1-q174-237.json',[
        ('q176-heartbeat',540,[140,860,1080,1340],'f9f1bae185b0671d2d4f520b71af447beb8cfcd8d2314f6f59a0a686b7eb6bb2')]),
}
assert set(new_resolutions)==resolved_later-{26}
for n,(d,pages,key,prior,figs) in new_resolutions.items():
    rec=json.loads((R/f'review-data/biology-neural-dr-ali-v1-q{n:03}-figure-resolution.json').read_text())
    q=next(q for q in bank['questions'] if q['no']==n)
    refs=[f'pdf-figures/biology-neural-dr-ali-v1-{suffix}.png' for suffix,_,_,_ in figs]
    assert rec['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
    assert rec['source_pdf']==source and rec['source_sha256']==d['source_sha256']
    assert rec['chapter']==chapter and rec['bank_file']==name
    assert rec['printed_question']==n and rec['source_pdf_page']==pages[0] and rec['source_pdf_pages']==pages
    assert rec['source_page_render_sha256']=={str(pg):d['source_page_render_sha256'][str(pg)] for pg in pages}
    assert rec['printed_key_pdf_page']==548 and rec['printed_key_render_sha256']==d['printed_key_render_sha256']
    assert rec['printed_key']==q['a']==key and d['numbered_holds'][str(n)]['printed_key']==chr(key+96)
    assert rec['original_hold_audit']==prior and rec['id']==q['id']==q['qKey']==f'neural-dr-ali-v1-q{n:03}'
    assert q['acceptedCorrect']==[key-1] and q['sourcePage']==pages[0] and q['sourcePages']==pages
    assert q['sourcePdf']==source and q['source']=='dr-ali' and q['section']=='ex1b'
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==refs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert rec['stem_sha256']==sha(q['q'].encode())
    assert rec['ordered_choices_sha256']==[sha(o.encode()) for o in q['o']]
    assert rec['question_sha256']==sha(canon(q))
    assert len(rec['figures'])==len(figs)
    for recorded,(suffix,page,xyxy,digest) in zip(rec['figures'],figs):
        ref=f'pdf-figures/biology-neural-dr-ali-v1-{suffix}.png'
        raw=(R/'images'/ref).read_bytes()
        assert recorded['ref']==ref and recorded['source_page']==page and recorded['source_crop_xyxy']==xyxy
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and recorded['sha256']==sha(raw)==digest
        folder='522-537' if page<538 else '538-548'
        source_jpg=R/f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{page:04}.jpg'
        if shutil.which('convert') and source_jpg.exists():
            x0,y0,x1,y1=xyxy
            crop_pixels=subprocess.check_output(['convert',str(source_jpg),'-crop',f'{x1-x0}x{y1-y0}+{x0}+{y0}','+repage','-depth','8','gray:-'])
            committed_pixels=subprocess.check_output(['convert',str(R/'images'/ref),'-depth','8','gray:-'])
            assert crop_pixels==committed_pixels
# Q26 source p.526 retains all four printed resting-ion diagrams in order.
r26=json.loads((R/'review-data/biology-neural-dr-ali-v1-q026-figure-resolution.json').read_text())
q26=next(q for q in bank['questions'] if q['no']==26)
ref26='pdf-figures/biology-neural-dr-ali-v1-q026-resting-ion-options.png'
assert r26['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
assert r26['source_pdf']==source and r26['source_sha256']==original['source_sha256']
assert r26['chapter']==chapter and r26['original_hold_audit']=='biology-neural-dr-ali-v1-q23-54.json'
assert r26['bank_file']==name and r26['id']==q26['id']==q26['qKey']=='neural-dr-ali-v1-q026'
assert r26['printed_question']==26 and r26['source_pdf_page']==526 and r26['source_pdf_pages']==[526]
assert r26['source_page_render_sha256']=={'526':batches[1][6]['526']}
assert r26['printed_key_pdf_page']==548 and r26['printed_key_render_sha256']==original['printed_key_render_sha256']
assert r26['printed_key']==q26['a']==1 and json.loads((R/'review-data/biology-neural-dr-ali-v1-q23-54.json').read_text())['numbered_holds']['26']['printed_key']=='a'
assert q26['acceptedCorrect']==[0] and q26['sourcePage']==526 and q26['sourcePages']==[526]
assert q26['sourcePdf']==source and q26['source']=='dr-ali' and q26['section']=='ex1b'
assert q26['c']==q26['topic']==chapter and q26['lockOrder'] is True
assert q26['img']==[ref26] and q26['optionImages']==[[],[],[],[]]
assert q26['q'] and q26['s'] and len(q26['o'])==4 and all(q26['o'])
assert r26['stem_sha256']==sha(q26['q'].encode())
assert r26['ordered_choices_sha256']==[sha(o.encode()) for o in q26['o']]
assert r26['question_sha256']==sha(canon(q26))
f26=r26['figure'];raw26=(R/'images'/ref26).read_bytes()
assert f26['ref']==ref26 and f26['source_page']==526 and f26['source_crop_xyxy']==[105,260,1125,470]
assert raw26.startswith(b'\x89PNG\r\n\x1a\n') and f26['sha256']==sha(raw26)=='02160b62437ec83268bccf62f122afda8d272f706a88c64d418202b031305ee3'
source26=R/'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-0526.jpg'
if shutil.which('convert') and source26.exists():
    pixels=subprocess.check_output(['convert',str(source26),'-crop','1020x210+105+260','+repage','-depth','8','gray:-'])
    committed=subprocess.check_output(['convert',str(R/'images'/ref26),'-depth','8','gray:-'])
    assert pixels==committed
# Q19 ordered image alternatives are split across PDF pp.524–525.
r19=json.loads((R/'review-data/biology-neural-dr-ali-v1-q019-figure-resolution.json').read_text())
q19=next(q for q in bank['questions'] if q['no']==19)
assert r19['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
assert r19['source_pdf']==source and r19['source_sha256']==original['source_sha256']
assert r19['chapter']==chapter and r19['original_hold_audit']=='biology-neural-dr-ali-v1-q1-22.json'
assert r19['bank_file']==name and r19['id']==q19['id']==q19['qKey']=='neural-dr-ali-v1-q019'
assert r19['printed_question']==19 and r19['source_pdf_page']==524 and r19['source_pdf_pages']==[524,525]
assert r19['source_page_render_sha256']=={k:original['source_page_render_sha256'][k] for k in ('524','525')}
assert r19['printed_key_pdf_page']==548 and r19['printed_key_render_sha256']==original['printed_key_render_sha256']
assert r19['printed_key']==q19['a']==1 and original['numbered_holds']['19']['printed_key']=='a'
assert q19['acceptedCorrect']==[0] and q19['sourcePage']==524 and q19['sourcePages']==[524,525]
assert q19['sourcePdf']==source and q19['source']=='dr-ali' and q19['section']=='ex1b'
assert q19['c']==q19['topic']==chapter and q19['lockOrder'] is True
refs19=['pdf-figures/biology-neural-dr-ali-v1-q019-options-ab.png','pdf-figures/biology-neural-dr-ali-v1-q019-options-cd.png']
assert q19['img']==refs19 and q19['optionImages']==[[],[],[],[]]
assert q19['q'] and q19['s'] and len(q19['o'])==4 and all(q19['o'])
assert r19['stem_sha256']==sha(q19['q'].encode())
assert r19['ordered_choices_sha256']==[sha(o.encode()) for o in q19['o']]
assert r19['question_sha256']==sha(canon(q19))
assert len(r19['figures'])==2
for f,ref,page,xyxy,digest in zip(r19['figures'],refs19,[524,525],[[130,1040,1120,1435],[105,85,1135,410]],
    ['7b75540de528b07def0647d7a1b7659ff7dbddde52175b7fe351090a961d5302','724972f8901b58ee24ebf174765bf56555fdd1b91a37408fad5bd50228689714']):
    raw=(R/'images'/ref).read_bytes()
    assert f['ref']==ref and f['source_page']==page and f['source_crop_xyxy']==xyxy
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and f['sha256']==sha(raw)==digest
    source_jpg=R/f'source-pdfs/dr-ali-review/volume-1-review-522-537/pdf-page-{page:04}.jpg'
    if shutil.which('convert') and source_jpg.exists():
        x0,y0,x1,y1=xyxy
        crop_pixels=subprocess.check_output(['convert',str(source_jpg),'-crop',f'{x1-x0}x{y1-y0}+{x0}+{y0}','+repage','-depth','8','gray:-'])
        committed_pixels=subprocess.check_output(['convert',str(R/'images'/ref),'-depth','8','gray:-'])
        assert crop_pixels==committed_pixels
assert len({q['no'] for q in bank['questions'] if q['no']<=22})==20
assert {q['no'] for q in bank['questions'] if q['no']<=22} | (batches[0][3]-resolved)==set(range(1,23))
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Neural Control and Coordination'] == 338
print('PASS Volume 1 Neural Q1–Q237: 202 scored, 35 holds; production unverified')
