#!/usr/bin/env python3
"""Guard Volume 1 Chapter 7 source/key-checked starting cells without certifying the PDF."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-structural-organisation-in-animals-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
bank = json.loads((R / 'data' / name).read_text())
audit = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q1-15.json').read_text())
assert bank['sourceId'] == 'dr-ali' and bank['sourceLabel'] == 'Dr. Ali'
assert bank['exercise'] == 'ex1b' and bank['exerciseLabel'] == 'Volume 1 · Chapter 7 · source-reviewed (Q1–Q382 complete; 23 holds excluded)'
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Structural Organisation in Animals'
assert bank['sourcePdf'] == audit['source_pdf'] == source
assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
assert audit['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert audit['source_render_manifest_git_blob_shas'] == {'137-152': 'b52e0c0d36b84b81f7b1f132b8500891477a65b6', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert audit['source_question_span'] == [1, 15] and audit['source_pdf_pages'] == [147, 148]
assert audit['source_page_render_sha256'] == {'147': '40d36d726baffa0900cdaa9ac7d9c2ac2f0dad57228297a8d9dbd1494a3c3b03', '148': 'c4bbe9c3eafb1437a882d3f754eeb6ffc57adb5d9d42338ee08038cbb2166105'}
assert audit['printed_key_pdf_page'] == 182 and audit['printed_key_render_sha256'] == 'c3cc56ee97c63e7554d87476ab99b616901d9b978f6057320f701a96cecd0dab'
keys = 'babdddbbbbccdcd'
assert audit['verified_printed_keys'] == {str(n): keys[n-1] for n in range(1, 16)}
assert audit['numbered_holds'] == {} and audit['figures'] == {}
assert len(bank['questions']) == 359
qs = bank['questions'][:15]
assert len(qs) == 15 and [q['no'] for q in qs] == list(range(1, 16))
assert audit['batch_questions_sha256'] == sha(canon(qs)) == 'ed2a83dfb243384f4acfc9195a94e2bf5860288afadc4bbe05dad8a97125d2cb'
assert [row['printed_question'] for row in audit['published']] == list(range(1, 16))
for q, row in zip(qs, audit['published']):
    n = q['no'];page = 148 if n >= 13 else 147
    pages = [147, 148] if n == 13 else [page]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in {**audit['source_page_render_sha256'], '182': audit['printed_key_render_sha256']}.items():
    folder = 'volume-1-review-137-152' if int(page) <= 152 else 'volume-1-review-169-184'
    render = R / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
second = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q16-30.json').read_text())
assert second['status'] == audit['status'] and second['source_pdf'] == source
assert second['chapter'] == bank['chapter'] and second['bank_file'] == name
assert second['source_sha256'] == audit['source_sha256']
assert second['source_render_manifest_git_blob_shas'] == audit['source_render_manifest_git_blob_shas']
assert second['source_question_span'] == [16, 30] and second['source_pdf_pages'] == [148, 149]
assert second['source_page_render_sha256'] == {'148': audit['source_page_render_sha256']['148'], '149': '6596857355a17771db9554b630534e14a1f3342e070ee62cf81e48427c9b3aba'}
assert second['printed_key_pdf_page'] == 182 and second['printed_key_render_sha256'] == audit['printed_key_render_sha256']
second_keys = 'bababdabddaccbc'
assert second['verified_printed_keys'] == {str(n): second_keys[n-16] for n in range(16, 31)}
assert sha(canon(second['numbered_holds'])) == '73877c5662ef6a7a7a16ca5f01db6796b8ca5f086317a2bc95799fd3a2e04f07'
assert list(second['numbered_holds']) == ['16'] and second['numbered_holds']['16']['printed_key'] == 'b'
assert second['numbered_holds']['16']['reason'] and second['numbered_holds']['16']['source_pdf_pages'] == [148]
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q017-gland-epithelium.png'
assert second['figures'] == {ref: 'cccdb789ce6d8f204cfffa795e63d0a999bc1f7aeb307b2b315517bb125e4e66'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == second['figures'][ref]
second_cards = bank['questions'][15:29]
assert [q['no'] for q in second_cards] == list(range(17, 31))
assert second['batch_questions_sha256'] == sha(canon(second_cards)) == '0876cd806da367b92d949e9e2286463c5915b4559a95017c131eef643bda9ef0'
assert [row['printed_question'] for row in second['published']] == [q['no'] for q in second_cards]
for q, row in zip(second_cards, second['published']):
    n = q['no']; page = 148 if n == 17 else 149
    pages = [148, 149] if n == 18 else [page]
    refs = [ref] if n == 17 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(second_keys[n-16])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render149 = R / 'source-pdfs/dr-ali-review/volume-1-review-137-152/pdf-page-0149.jpg'
if render149.exists(): assert sha(render149.read_bytes()) == second['source_page_render_sha256']['149']
# Subsequent source batches pin exact keyed cells, ordered card bytes and inspected figures.
for label, lo, hi, keys, digest, held_digest, held, pages, page_digests, figure_digests in [
    ('31-47', 31, 47, 'dddaaacdadcdbccda', 'f701b837bcb0a960fc5affb8c9d1947abc1819285e3524ac896a21db1fc52948', None, set(), [149, 150, 151], {'149': '6596857355a17771db9554b630534e14a1f3342e070ee62cf81e48427c9b3aba', '150': 'e079292ee06183710c4ac0811528a54fd56b21a33b30075134b63286d88e6ba6', '151': '01ef80ef43f80893efb44b50e1532c8ae879e3e35d088837c30e041a28e4b314'}, {'q038-areolar-tissue': '4615eac37e30bd99390d328133439299bd6b5ccf04736cff43637ac76efd3544', 'q039-connective-tissues': 'd28de39c36294dbab8477f83e1e9eecf65b223718e67a62fad8a4c12c8e5aaa6', 'q040-adipocytes': '7079b0067d568ed2b9dbe828a9733a88b7305e8221e30e823ae1b979252946f0', 'q047-cartilage-bone': '11dad650eb90429caed0cce885840eeb7af3f768d590c30fd80ff52a264ca974'}),
    ('48-57', 48, 57, 'caaccabaaa', 'b25ba9a4be2ed1c00daaf4fcc00838f7aa32cfb28069044a51e05e2c0b02abc2', '3bfa545e5443573d1c5e9867fb55b8f3ac76a2b6dcf3d2c4f687206ea493edc3', {49}, [152], {'152': '2bafaa28291c19f52c9176054efd8f51c5de78f007539baef1c407f41caaa791'}, {'q048-blood-elements': 'e2084bcb2705e22262cc811a69ed1569edec2622144c5a314e59dc50b88646e7'}),
]:
    later = json.loads((R / f'review-data/biology-structural-animals-dr-ali-v1-q{label}.json').read_text())
    assert later['status'] == audit['status'] and later['source_pdf'] == source
    assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
    assert later['source_sha256'] == audit['source_sha256']
    assert later['source_render_manifest_git_blob_shas'] == audit['source_render_manifest_git_blob_shas']
    assert later['source_question_span'] == [lo, hi] and later['source_pdf_pages'] == pages
    assert later['source_page_render_sha256'] == page_digests
    assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
    assert len(keys) == hi-lo+1 and later['verified_printed_keys'] == {str(n): keys[n-lo] for n in range(lo, hi+1)}
    assert {int(n) for n in later['numbered_holds']} == held
    if held_digest is not None: assert sha(canon(later['numbered_holds'])) == held_digest
    for n, hold in later['numbered_holds'].items():
        assert hold['printed_key'] == keys[int(n)-lo] and hold['reason'] and hold['source_pdf_pages']
    refs_expected = {f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png': digest for tag, digest in figure_digests.items()}
    assert later['figures'] == refs_expected
    for ref, figsha in refs_expected.items():
        blob = (R / 'images' / ref).read_bytes()
        assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == figsha
    cards = [q for q in bank['questions'] if lo <= q['no'] <= hi]
    assert [q['no'] for q in cards] == [n for n in range(lo, hi+1) if n not in held]
    assert later['batch_questions_sha256'] == sha(canon(cards)) == digest
    assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
    for q, row in zip(cards, later['published']):
        n = q['no']; page = 150 if n <= 38 else 151 if n <= 47 else 152
        pages_for_card = [149, 150] if n == 31 else [150, 151] if n == 39 else [page]
        refs = [f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png' for tag in figure_digests if tag.startswith(f'q{n:03}-')]
        assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-lo])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages_for_card
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page, expected in page_digests.items():
        render = R / f'source-pdfs/dr-ali-review/volume-1-review-137-152/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == expected
# Chapter 7 continues on a separately SHA-pinned source render range.
for label, lo, hi, keys, digest, page_digest, fig_digests in [
    ('58-67', 58, 67, 'ccddcacbac', 'a7a65b4a8bcf0997cd60b5e52cf886d74ba68b7e2261463318c61ea195867921', '4b9415f1cf4934b7958cad6e976fccd8544e513a33f38ca2469d03d87b408db7', {'q058-muscle-types': '7c52a413946b2dcfcc4b7bd09dab4fdc8a77b3930651139e006af2b0828a9fc4'}),
    ('68-78', 68, 78, 'dcbbabaddda', 'd195c17ce1c07d89c006f6e3913d118b7fc6a1dc6caf59c1e4644e4ebc340071', 'fc069d20950d1d7bc9983528638081fcd9f784acead28b6ec5d4907ff8614561', {}),
]:
    later = json.loads((R / f'review-data/biology-structural-animals-dr-ali-v1-q{label}.json').read_text())
    page = 153 if lo == 58 else 154
    assert later['status'] == audit['status'] and later['source_pdf'] == source
    assert later['source_sha256'] == audit['source_sha256'] and later['chapter'] == bank['chapter'] and later['bank_file'] == name
    assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
    assert later['source_question_span'] == [lo, hi] and later['source_pdf_pages'] == [page]
    assert later['source_page_render_sha256'] == {str(page): page_digest}
    assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
    assert later['verified_printed_keys'] == {str(n): keys[n-lo] for n in range(lo, hi+1)}
    assert later['numbered_holds'] == {}
    refs_expected = {f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png': digest for tag, digest in fig_digests.items()}
    assert later['figures'] == refs_expected
    for ref, figsha in refs_expected.items():
        blob = (R / 'images' / ref).read_bytes()
        assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == figsha
    cards = [q for q in bank['questions'] if lo <= q['no'] <= hi]
    assert [q['no'] for q in cards] == list(range(lo, hi+1))
    assert later['batch_questions_sha256'] == sha(canon(cards)) == digest
    assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
    for q, row in zip(cards, later['published']):
        n = q['no']
        refs = [f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png' for tag in fig_digests if tag.startswith(f'q{n:03}-')]
        assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-lo])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{page:04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == page_digest
# Q79–Q89 straddles three source pages; Q82 remains individually held.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q79-89.json').read_text())
keys = 'bddadacbcac'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [79, 89] and later['source_pdf_pages'] == [154, 155, 156]
assert later['source_page_render_sha256'] == {'154': 'fc069d20950d1d7bc9983528638081fcd9f784acead28b6ec5d4907ff8614561', '155': 'b3470d910a9630053c66231b3ce3d575f280060c96c6742eb872afc8a8339f81', '156': '3e05357b2bf22c2f89ac96164a33de26fea8bb58ac42c718e8ceda05fd72e7a5'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-79] for n in range(79,90)}
assert list(later['numbered_holds']) == ['82'] and later['numbered_holds']['82']['printed_key'] == 'a'
assert later['numbered_holds']['82']['source_pdf_pages'] == [155, 156] and later['numbered_holds']['82']['reason']
assert sha(canon(later['numbered_holds'])) == '24df7e7508fce25be7cf75ae8d4710dbfc120f82ce19b5647b77f68b6c117fd3'
fig_digests = {'q079-earthworm-dorsal': '74a61c625e3e4c4f7dbec5c2780e9314b1b853a197d8016d96400f38a33bb0d4', 'q080-earthworm-ventral': '1fa2a39468364815ab7d50391aa16adb22ea256c0e69ef4fe021004582708f66'}
refs_expected = {f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png': digest for tag, digest in fig_digests.items()}
assert later['figures'] == refs_expected
for ref, figsha in refs_expected.items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == figsha
cards = [q for q in bank['questions'] if 79 <= q['no'] <= 89]
assert [q['no'] for q in cards] == [n for n in range(79,90) if n != 82]
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'ebb8c19fc276b20702ceb5fac11f2536df360d61b50396553c03b75f2c4d0269'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];page = 155 if n <= 82 else 156
    pages = [154, 155] if n == 79 else [page]
    refs = [f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png' for tag in fig_digests if tag.startswith(f'q{n:03}-')]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-79])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Q90 figure originates on p.156; choices and subsequent cells are on p.157.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q90-103.json').read_text())
keys = 'ccbbbdcccaccdd'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [90, 103] and later['source_pdf_pages'] == [156, 157]
assert later['source_page_render_sha256'] == {'156': '3e05357b2bf22c2f89ac96164a33de26fea8bb58ac42c718e8ceda05fd72e7a5', '157': '777b7d91d8e88170eaeecc6a33772ea0d59d1b79362a1d760f1e0fca0f93fa51'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-90] for n in range(90,104)}
assert later['numbered_holds'] == {}
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q090-earthworm-alimentary.png'
assert later['figures'] == {ref: '0fc613e1065ec2b06891159fe4dee5130b2ad6dfb8dd5625a99f27584cd0b0f1'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 90 <= q['no'] <= 103]
assert [q['no'] for q in cards] == list(range(90,104))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '3d7950029edc3986857a6ed6aec2359e004aeaf2d3de260e1617355338d61e17'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [156,157] if n == 90 else [157];refs = [ref] if n == 90 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-90])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 157 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Q106 is withheld after cross-checking the contradictory segment-3 statement in Q111.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q104-112.json').read_text())
keys = 'aabcccdaa'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [104, 112] and later['source_pdf_pages'] == [157, 158]
assert later['source_page_render_sha256'] == {'157': '777b7d91d8e88170eaeecc6a33772ea0d59d1b79362a1d760f1e0fca0f93fa51', '158': '191f8cf5e00e6401c05140807712a8ededd9916499e8c646252b122131e53a34'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-104] for n in range(104,113)}
assert list(later['numbered_holds']) == ['106'] and later['numbered_holds']['106']['printed_key'] == 'b'
assert later['numbered_holds']['106']['source_pdf_pages'] == [158] and later['numbered_holds']['106']['reason']
assert sha(canon(later['numbered_holds'])) == '639c54fdf0662d52cc39a087cfbc134f7026d3e412af8d0971ea971209087a27'
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q104-earthworm-circulation.png'
assert later['figures'] == {ref: '3d8c8dbc12ddc9eae728571e1b603434957bf2f0b3b71ebd130af4797fa3bd22'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 104 <= q['no'] <= 112]
assert [q['no'] for q in cards] == [n for n in range(104,113) if n != 106]
assert later['batch_questions_sha256'] == sha(canon(cards)) == '32ccb4a01d6ec7dbab023baab7c76dc8ae76ea1ee2102b23df46cc16ae7f62b7'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [157,158] if n == 104 else [158];refs = [ref] if n == 104 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-104])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 158 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Q119 remains unscored: literal sense organs conflict with the previous source cell.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q113-124.json').read_text())
keys = 'baadadccaabb'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [113, 124] and later['source_pdf_pages'] == [158, 159]
assert later['source_page_render_sha256'] == {'158': '191f8cf5e00e6401c05140807712a8ededd9916499e8c646252b122131e53a34', '159': 'd240b0736d81e7231439c7278f2d216f698fbfe359b51fb6c718cb2359c509d3'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-113] for n in range(113,125)}
assert list(later['numbered_holds']) == ['119'] and later['numbered_holds']['119']['printed_key'] == 'c'
assert later['numbered_holds']['119']['source_pdf_pages'] == [159] and later['numbered_holds']['119']['reason']
assert sha(canon(later['numbered_holds'])) == 'c8503f4848a62ff729eee7e87e5edf4cd55352d9abbaa805e8de315af90e1668'
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q113-earthworm-nephridia.png'
assert later['figures'] == {ref: '27b29dc9dc54ecd97eaaf97eac3e167516cb5ee4ea011134ebf5e03bf3ba4593'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 113 <= q['no'] <= 124]
assert [q['no'] for q in cards] == [n for n in range(113,125) if n != 119]
assert later['batch_questions_sha256'] == sha(canon(cards)) == '2d8de4c9d942af4a4a58798332eac43b6926b6947a7ba2d5b731e0837333894a'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [158,159] if n == 113 else [159];refs = [ref] if n == 113 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-113])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 159 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Prostate-gland location Q127 is withheld; printed key disagrees with segment 16–20.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q125-142.json').read_text())
keys = 'aabbdcccbabbabddca'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [125, 142] and later['source_pdf_pages'] == [160]
assert later['source_page_render_sha256'] == {'160': '2aaa51a6af18c8a8e14f91044598c81656fffd543d53c71a12469ed73cca5809'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-125] for n in range(125,143)}
assert list(later['numbered_holds']) == ['127'] and later['numbered_holds']['127']['printed_key'] == 'b'
assert later['numbered_holds']['127']['source_pdf_pages'] == [160] and later['numbered_holds']['127']['reason']
assert sha(canon(later['numbered_holds'])) == 'ef18ad337118fea698c8521cf825b3097e532ace75c8817cc8ecc6d5a51aa5ab'
assert later['figures'] == {}
cards = [q for q in bank['questions'] if 125 <= q['no'] <= 142]
assert [q['no'] for q in cards] == [n for n in range(125,143) if n != 127]
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'a15d68802a28de779f04e708321d41fe27684b0a0e8f5a3a54e28f5db87f4a87'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-125])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 160 and q['sourcePages'] == row['pdf_pages'] == [160]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render160 = R / 'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-0160.jpg'
if render160.exists(): assert sha(render160.read_bytes()) == later['source_page_render_sha256']['160']
# Q143–Q151 completes the earthworm figure and begins inspected cockroach cells.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q143-151.json').read_text())
keys = 'aabcdcdab'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [143, 151] and later['source_pdf_pages'] == [161]
assert later['source_page_render_sha256'] == {'161': '0e716d10c3f1c7175fae74c89024aca7842ab6d2ecda80b0975fc3b065c3828b'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-143] for n in range(143,152)}
assert later['numbered_holds'] == {}
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q143-earthworm-reproductive.png'
assert later['figures'] == {ref: '6cc72ea8c9a84da4cb870e0808dcc6f1e82cb4ba7a39cd50b90e293aa629db14'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 143 <= q['no'] <= 151]
assert [q['no'] for q in cards] == list(range(143,152))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '4deac81b98a850a92c6788df69158220179956f4bc41fe1d2727af6a44144cf3'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];refs = [ref] if n == 143 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-143])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 161 and q['sourcePages'] == row['pdf_pages'] == [161]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render161 = R / 'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-0161.jpg'
if render161.exists(): assert sha(render161.read_bytes()) == later['source_page_render_sha256']['161']
# Q152 is withheld because the diagram leader points to a hind leg, not keyed cerci.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q152-159.json').read_text())
keys = 'cacdcddd'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [152, 159] and later['source_pdf_pages'] == [162]
assert later['source_page_render_sha256'] == {'162': '8866dd49ba8a349cfae12cce458b7edf3adffab69d68f2cf5adcedf27882263c'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-152] for n in range(152,160)}
assert list(later['numbered_holds']) == ['152'] and later['numbered_holds']['152']['printed_key'] == 'c'
assert later['numbered_holds']['152']['source_pdf_pages'] == [162] and later['numbered_holds']['152']['reason']
assert sha(canon(later['numbered_holds'])) == '1719230943404411fa802358bb7885110b0905c0379e4ec0c18c7f450826d8a0'
assert later['figures'] == {}
cards = [q for q in bank['questions'] if 152 <= q['no'] <= 159]
assert [q['no'] for q in cards] == list(range(153,160))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '5686aed118dc8bdb8999d6f52f2d63f60f441a3d7a4c6337af94681e3d28c032'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-152])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 162 and q['sourcePages'] == row['pdf_pages'] == [162]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render162 = R / 'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-0162.jpg'
if render162.exists(): assert sha(render162.read_bytes()) == later['source_page_render_sha256']['162']
# The head and isolated mouthparts diagrams pin two independently inspected crops.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q160-164.json').read_text())
keys = 'bccac'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [160, 164] and later['source_pdf_pages'] == [163]
assert later['source_page_render_sha256'] == {'163': 'dc5dcf89b06a6b13c918bf9bf46733c2a4520a00472e7f58283cdb9c2d446afa'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-160] for n in range(160,165)}
assert later['numbered_holds'] == {}
fig_digests = {'q160-cockroach-head': 'c2d04b790ab1eb19fa019d2efca7bac11c6fd8ec9a9bbf5de9b1e7dfc673c034', 'q161-cockroach-mouthparts': 'd6827e002b2ea6016d5ed1753900d69ad812976876e26ac9394f7cf5c1c56a4b'}
refs_expected = {f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png': digest for tag, digest in fig_digests.items()}
assert later['figures'] == refs_expected
for ref, figsha in refs_expected.items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == figsha
cards = [q for q in bank['questions'] if 160 <= q['no'] <= 164]
assert [q['no'] for q in cards] == list(range(160,165))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '5a98a7d3d6145dc05ea06318a8aef4ec5ff125bcf760ee401d9b6d8909fa40ff'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];refs = [f'pdf-figures/biology-structural-animals-dr-ali-v1-{tag}.png' for tag in fig_digests if tag.startswith(f'q{n:03}-')]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-160])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 163 and q['sourcePages'] == row['pdf_pages'] == [163]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render163 = R / 'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-0163.jpg'
if render163.exists(): assert sha(render163.read_bytes()) == later['source_page_render_sha256']['163']
# The Q174 printed solution describes a different order, so the cockroach cell is held.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q165-180.json').read_text())
keys = 'cdddaacadcdaacbd'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [165, 180] and later['source_pdf_pages'] == [163, 164]
assert later['source_page_render_sha256'] == {'163': 'dc5dcf89b06a6b13c918bf9bf46733c2a4520a00472e7f58283cdb9c2d446afa', '164': '690e7eeb53041e39daef9b9cc9ae3e399678097b967de3ef093676bac40104fd'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-165] for n in range(165,181)}
assert list(later['numbered_holds']) == ['174'] and later['numbered_holds']['174']['printed_key'] == 'c'
assert later['numbered_holds']['174']['source_pdf_pages'] == [164, 182] and later['numbered_holds']['174']['reason']
assert sha(canon(later['numbered_holds'])) == '77e4b2d8b71697fdb2be75b19271d93d797e5b1f674fb31637ca329445e5a407'
assert later['figures'] == {}
cards = [q for q in bank['questions'] if 165 <= q['no'] <= 180]
assert [q['no'] for q in cards] == [n for n in range(165,181) if n != 174]
assert later['batch_questions_sha256'] == sha(canon(cards)) == '399d7a20754b7baf369e8d60407357d291d981ba59791516b23b69fc9c1f6cd4'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [163,164] if n == 165 else [164]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-165])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 164 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Q185 has two correct nested locations; the Q183 source diagram is retained.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q181-188.json').read_text())
keys = 'bdbddcbb'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [181, 188] and later['source_pdf_pages'] == [164, 165]
assert later['source_page_render_sha256'] == {'164': '690e7eeb53041e39daef9b9cc9ae3e399678097b967de3ef093676bac40104fd', '165': '99caeadbf30e20cdfc0cc1b87ac1d312fc23ceaa0bcb8b68e7573983fe9ab953'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-181] for n in range(181,189)}
assert list(later['numbered_holds']) == ['185'] and later['numbered_holds']['185']['printed_key'] == 'd'
assert later['numbered_holds']['185']['source_pdf_pages'] == [165] and later['numbered_holds']['185']['reason']
assert sha(canon(later['numbered_holds'])) == '70e97b96d0f50fc0b19b34f0325dfd602a1419f7663f34bc7797500374e63967'
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q183-cockroach-alimentary.png'
assert later['figures'] == {ref: 'd7ad33f3ded18c7f75ce619fe6bf76d4139af09941bb9ae258798beb88854134'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 181 <= q['no'] <= 188]
assert [q['no'] for q in cards] == [n for n in range(181,189) if n != 185]
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'b2c72184e454199feac72b5809f140fce29a68943065a1d961707bba8d2bcc55'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [164,165] if n == 181 else [165];refs = [ref] if n == 183 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-181])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 165 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Q189–Q199 are keyed against p.182, with the circulatory figure SHA pinned.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q189-199.json').read_text())
keys = 'ddccacdccaa'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [189, 199] and later['source_pdf_pages'] == [166]
assert later['source_page_render_sha256'] == {'166': '8c4bf2c8e1b701d9c8d6e1ec4b08dbdba296892780bc1b121e22e91685eed5ac'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-189] for n in range(189,200)}
assert later['numbered_holds'] == {}
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q191-cockroach-circulation.png'
assert later['figures'] == {ref: 'c9c0f075bc27c9729d26cec2690e6d8f2753fb3b8f5845a93a6645bfad0c4f39'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 189 <= q['no'] <= 199]
assert [q['no'] for q in cards] == list(range(189,200))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '39080b86c881473957404a40391f499dd48f5293bcbae35af2dd5b7ee04aad9b'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];refs = [ref] if n == 191 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-189])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 166 and q['sourcePages'] == row['pdf_pages'] == [166]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render166 = R / 'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-0166.jpg'
if render166.exists(): assert sha(render166.read_bytes()) == later['source_page_render_sha256']['166']
# Q200–Q216 continue cockroach cells across p.166–167 without promoting OCR.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q200-216.json').read_text())
keys = 'bdddbacabccbdddcd'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [200, 216] and later['source_pdf_pages'] == [166, 167]
assert later['source_page_render_sha256'] == {'166': '8c4bf2c8e1b701d9c8d6e1ec4b08dbdba296892780bc1b121e22e91685eed5ac', '167': 'ae957a735047fc4bb5039334269e1699ebb86c78bc094a62d5d8c24d6c973da1'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-200] for n in range(200,217)}
assert later['numbered_holds'] == {} and later['figures'] == {}
cards = [q for q in bank['questions'] if 200 <= q['no'] <= 216]
assert [q['no'] for q in cards] == list(range(200,217))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '4b3ebaec3f29f460f7e4ea99a1fae9446d9cd7565d6c83a2a107eaea5e5bb684'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [166,167] if n == 200 else [167]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-200])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 167 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# The bounded p.153–168 review ends with Q227 and its male-reproductive diagram.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q217-227.json').read_text())
keys = 'abbbbcababb'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'153-168': 'a0e42c388c5956cb6474b2fad2bb4cb66a2e4ed9', '169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [217, 227] and later['source_pdf_pages'] == [168]
assert later['source_page_render_sha256'] == {'168': 'e39752e4a96e17dd4d4a472aa9100b2ea84c15b6338c7e5253d0603c49a90882'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-217] for n in range(217,228)}
assert later['numbered_holds'] == {}
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q222-cockroach-male-reproductive.png'
assert later['figures'] == {ref: '236532d22da1092a9dd5fb5ce3f55a2aa07b8ed658b144108ee4f4501208bd75'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 217 <= q['no'] <= 227]
assert [q['no'] for q in cards] == list(range(217,228))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '590cdb58147968bf3c62b10b84a51a3e7b98b4b145d62518914c5d9e4e88a470'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];refs = [ref] if n == 222 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-217])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 168 and q['sourcePages'] == row['pdf_pages'] == [168]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render168 = R / 'source-pdfs/dr-ali-review/volume-1-review-153-168/pdf-page-0168.jpg'
if render168.exists(): assert sha(render168.read_bytes()) == later['source_page_render_sha256']['168']
# The p.169–184 source render range now supplies both Q228–Q239 and the key.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q228-239.json').read_text())
keys = 'dbabbbadaaca'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [228, 239] and later['source_pdf_pages'] == [169]
assert later['source_page_render_sha256'] == {'169': 'b06948babe1c8b71c92445418cc0b33a9e716fe6a4c3b4259910de67c7f4562c'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-228] for n in range(228,240)}
assert list(later['numbered_holds']) == ['239'] and later['numbered_holds']['239']['printed_key'] == 'a'
assert later['numbered_holds']['239']['source_pdf_pages'] == [169] and later['numbered_holds']['239']['reason']
assert sha(canon(later['numbered_holds'])) == '3103a67940b0b4a14e5bce09a55075bbfe839a3ebe3a479cb2fa4854b15e34cc'
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q236-female-cockroach-reproductive.png'
assert later['figures'] == {ref: '27c68a62c04926875e07c73acf18f0557f39df70e522dea09ea087cc3445eea0'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 228 <= q['no'] <= 239]
assert [q['no'] for q in cards] == list(range(228,239))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '6a30f7b74702dabf0dd1f3b480f9e36e0062672bb849df7f92cae10b4eb50f49'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];refs = [ref] if n == 236 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-228])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 169 and q['sourcePages'] == row['pdf_pages'] == [169]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render169 = R / 'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-0169.jpg'
if render169.exists(): assert sha(render169.read_bytes()) == later['source_page_render_sha256']['169']
# Frog Q241 and Q251 are individually held for weak causality / nested answers.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q240-255.json').read_text())
keys = 'acdccbdaabbdbbda'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [240, 255] and later['source_pdf_pages'] == [169, 170]
assert later['source_page_render_sha256'] == {'169': 'b06948babe1c8b71c92445418cc0b33a9e716fe6a4c3b4259910de67c7f4562c', '170': 'c4bd12df76d2ce4c39a0c3beb243959bae84cb88be350a3936d434af13426ed4'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-240] for n in range(240,256)}
assert list(later['numbered_holds']) == ['241', '251']
assert later['numbered_holds']['241']['printed_key'] == 'c' and later['numbered_holds']['251']['printed_key'] == 'd'
assert all(hold['source_pdf_pages'] == [170] and hold['reason'] for hold in later['numbered_holds'].values())
assert sha(canon(later['numbered_holds'])) == 'b74e96d0ffaeebc3f8200ecdf4df3dfdca7455eae3d248a5b9495938d3174e22'
assert later['figures'] == {}
cards = [q for q in bank['questions'] if 240 <= q['no'] <= 255]
assert [q['no'] for q in cards] == [n for n in range(240,256) if n not in (241,251)]
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'e7e5a8b1e932efaadd10f9c3ed19806976ea21f8ef9057f2c8de8bdae848ddf8'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [169,170] if n == 240 else [170]
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-240])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 170 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Frog Q256 and Q267 are individually held for mismatched body and lymph anatomy.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q256-267.json').read_text())
keys = 'aaabcaccacbd'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [256, 267] and later['source_pdf_pages'] == [170, 171]
assert later['source_page_render_sha256'] == {'170': 'c4bd12df76d2ce4c39a0c3beb243959bae84cb88be350a3936d434af13426ed4', '171': '3bf630d6c650c3fa99963ab38229aaffdf924c2c953c2e3b0590086e16f6471f'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-256] for n in range(256,268)}
assert list(later['numbered_holds']) == ['256', '267']
assert later['numbered_holds']['256']['printed_key'] == 'a' and later['numbered_holds']['256']['source_pdf_pages'] == [170,171]
assert later['numbered_holds']['267']['printed_key'] == 'd' and later['numbered_holds']['267']['source_pdf_pages'] == [171]
assert all(hold['reason'] for hold in later['numbered_holds'].values())
assert sha(canon(later['numbered_holds'])) == '2e500334e98ef1cc9eb9a12d80dcb970a3e04bb502b14c28f5d7fc09e39fd795'
assert later['figures'] == {}
cards = [q for q in bank['questions'] if 256 <= q['no'] <= 267]
assert [q['no'] for q in cards] == list(range(257,267))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '859fef36203fda9760b2dc97c19ecc9cc94fb1d5cdf05ff7f6dabfac6d08f618'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-256])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 171 and q['sourcePages'] == row['pdf_pages'] == [171]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Frog Q276 is withheld: its keyed supposedly false forebrain statement is true.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q268-282.json').read_text())
keys = 'dcccbaaaaaddacc'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [268, 282] and later['source_pdf_pages'] == [171, 172]
assert later['source_page_render_sha256'] == {'171': '3bf630d6c650c3fa99963ab38229aaffdf924c2c953c2e3b0590086e16f6471f', '172': '2c3c58b8f0ae939c86cb0754b7ed032163cb2069a3324c3b5c432979d515cb5a'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-268] for n in range(268,283)}
assert list(later['numbered_holds']) == ['276'] and later['numbered_holds']['276']['printed_key'] == 'a'
assert later['numbered_holds']['276']['source_pdf_pages'] == [172] and later['numbered_holds']['276']['reason']
assert sha(canon(later['numbered_holds'])) == '0167efed25028726862e172aa8cd87bb002f89664bec7e094cdc2b5758a9a0c3'
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q268-frog-internal-organs.png'
assert later['figures'] == {ref: 'e28a7c06e6d6e41d582d6d6519d38a75a6e07ea9ffa479d76777bc8e776c2d28'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 268 <= q['no'] <= 282]
assert [q['no'] for q in cards] == [n for n in range(268,283) if n != 276]
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'e31185d33d3f384f372473bd7004cce8c077119039036d853eddb9baa8274cf7'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [171,172] if n == 268 else [172];refs = [ref] if n == 268 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-268])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 172 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Female frog Q287 has two false premises although its key names only one.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q283-287.json').read_text())
keys = 'bddcb'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [283, 287] and later['source_pdf_pages'] == [172, 173]
assert later['source_page_render_sha256'] == {'172': '2c3c58b8f0ae939c86cb0754b7ed032163cb2069a3324c3b5c432979d515cb5a', '173': 'c873ef035611b754b691bd7efc021cd088c22c07edbe6bef49702ee21844b854'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-283] for n in range(283,288)}
assert list(later['numbered_holds']) == ['287'] and later['numbered_holds']['287']['printed_key'] == 'b'
assert later['numbered_holds']['287']['source_pdf_pages'] == [173] and later['numbered_holds']['287']['reason']
assert sha(canon(later['numbered_holds'])) == '47869dd303aac1bd312827a59da76b0f4fb277f4e451ffde3ec61165b808511e'
ref = 'pdf-figures/biology-structural-animals-dr-ali-v1-q286-male-frog-reproductive.png'
assert later['figures'] == {ref: 'dd7579020eb14da4319f389f69bb2aa880fcf2cbc7f1f0bdc8a9c09f93e0a176'}
blob = (R / 'images' / ref).read_bytes()
assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == later['figures'][ref]
cards = [q for q in bank['questions'] if 283 <= q['no'] <= 287]
assert [q['no'] for q in cards] == list(range(283,287))
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'c104424020bbe63227425e10b145dc759b9ed70f045b955a97fb923ce4d0ef08'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [172,173] if n == 283 else [173];refs = [ref] if n == 286 else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-283])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 173 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Female reproductive anatomy and frog external-form diagrams inspected against p.173–174.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q288-295.json').read_text())
keys = 'adddadab'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [288, 295] and later['source_pdf_pages'] == [173, 174]
assert later['source_page_render_sha256'] == {'173': 'c873ef035611b754b691bd7efc021cd088c22c07edbe6bef49702ee21844b854', '174': '7797556bb016f00cdd8230a0c6fce842f400cdfec434a7056ecf6670a324e11b'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-288] for n in range(288,296)}
assert later['numbered_holds'] == {}
refs = {288: 'pdf-figures/biology-structural-animals-dr-ali-v1-q288-female-frog-reproductive.png', 292: 'pdf-figures/biology-structural-animals-dr-ali-v1-q292-frog-external.png'}
assert later['figures'] == {refs[288]: 'd3497b2f820996461ca53b58c8711763298b8405b6f6491e49d12e8e5a32eb2c', refs[292]: 'efe427af4590b0868768b6cd1a84843644163d3a258c766a7ae35fcb9a719c86'}
for ref, digest in later['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
cards = [q for q in bank['questions'] if 288 <= q['no'] <= 295]
assert [q['no'] for q in cards] == list(range(288,296))
assert later['batch_questions_sha256'] == sha(canon(cards)) == 'a2026996adadf029cf1a9a0bcd2f5987b150065eeda5e54a014564fac034401b'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no'];pages = [173,174] if n == 288 else [174];imgs = [refs[n]] if n in refs else []
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-288])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 174 and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == imgs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in later['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Source p.175: connective, epithelial and muscle tissue cells Q296–Q312.
later = json.loads((R / 'review-data/biology-structural-animals-dr-ali-v1-q296-312.json').read_text())
keys = 'cbabccadddccddcaa'
assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
assert later['source_question_span'] == [296, 312] and later['source_pdf_pages'] == [175]
assert later['source_page_render_sha256'] == {'175': '79b20d1dbfad2aebefd9c64969bd775a290f7f56391f634e26d07238e4fff0c8'}
assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
assert later['verified_printed_keys'] == {str(n): keys[n-296] for n in range(296,313)}
assert later['numbered_holds'] == later['figures'] == {}
cards = [q for q in bank['questions'] if 296 <= q['no'] <= 312]
assert [q['no'] for q in cards] == list(range(296,313))
assert later['batch_questions_sha256'] == sha(canon(cards)) == '9076001725e60c4c84b349074280b9a9f3ddcf31c355c9bb4598c9e554bf6844'
assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
for q, row in zip(cards, later['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-296])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 175 and q['sourcePages'] == row['pdf_pages'] == [175]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render = R / 'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-0175.jpg'
if render.exists(): assert sha(render.read_bytes()) == later['source_page_render_sha256']['175']
# Bounded blood, cockroach and earthworm review; four ambiguous cells remain unscored.
for first, last, keystr, approved, digest, held, hold_digest, render_hashes in [
    (313, 325, 'bddacadbddadd', list(range(313,325)), '31c15129e2df1c524f4296b192684b457810e5333a9e933891317cfb471a8499', [325], 'b7e88b85915be80d0c9b1a27f8254932f8ddd4112e20511bbbf6c46170e330f3', {'176': '43f0df6f8fdceabf567ea23e126649947cd4460c4e2f5211619d78ca3cf3adb9'}),
    (326, 337, 'adbcaacaddba', [326,328,329,331,332,333,335,336,337], '64d82cc90b9f6ade5bde0e30937fae5aab54e3609131b5b0c9b9022f298da1d3', [327,330,334], '97ac62afc484e4b8e036e49d2e8e32b8617c592f6681971cd041e03e6d212423', {'176': '43f0df6f8fdceabf567ea23e126649947cd4460c4e2f5211619d78ca3cf3adb9', '177': 'e5615126ae2a9fde9b452ba181a055f053af6371793c141354886d58befd9edc'}),
]:
    later = json.loads((R / f'review-data/biology-structural-animals-dr-ali-v1-q{first}-{last}.json').read_text())
    assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
    assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
    assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
    assert later['source_question_span'] == [first, last] and later['source_pdf_pages'] == [int(p) for p in render_hashes]
    assert later['source_page_render_sha256'] == render_hashes
    assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
    assert later['verified_printed_keys'] == {str(n): keystr[n-first] for n in range(first,last+1)}
    assert list(map(int,later['numbered_holds'])) == held and later['figures'] == {}
    assert sha(canon(later['numbered_holds'])) == hold_digest
    for n in held:
        h = later['numbered_holds'][str(n)]
        assert h['reason'] and h['printed_key'] == keystr[n-first]
        assert h['source_pdf_pages'] == ([176] if n == 325 else [177])
    cards = [q for q in bank['questions'] if first <= q['no'] <= last]
    assert [q['no'] for q in cards] == approved
    assert later['batch_questions_sha256'] == sha(canon(cards)) == digest
    assert [row['printed_question'] for row in later['published']] == approved
    for q, row in zip(cards, later['published']):
        n = q['no'];page = 176 if n <= 325 else 177;pages = [176,177] if n == 326 else [page]
        assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keystr[n-first])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page, expected in render_hashes.items():
        render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == expected
# Final frog/cockroach diagrams independently cropped from pp.178–179.
for first,last,keystr,digest,page,render_hash,ref,figure_hash in [
    (338,347,'daccbbbbcd','198f6a4b3b7478025ba54c6bc055f04220d12faaa83f3f17a14cae5f06b75233',178,'799d90577591787906635c8737d1507678b07b7d9cecee60191be40463bada75','pdf-figures/biology-structural-animals-dr-ali-v1-q339-animal-tissue-sketches.png','e41910d490139ff1f494601ccb6f7574885aac8067e4149bac47fd2a927994e7'),
    (348,354,'acbbdba','ade9111ab537e1464f0d312bdb2ba10de2ccafb58ad651d0cbe2091912b60e4a',179,'36993b4a1cc70ddb20ccf05a054871c29c4cd3bff354a19f8622f2c93c50216d','pdf-figures/biology-structural-animals-dr-ali-v1-q348-skeletal-muscle.png','eddfc3069fd3da35baeab15474fb8602dcc8c3083873cb86926c78ab266006ed'),
]:
    later = json.loads((R / f'review-data/biology-structural-animals-dr-ali-v1-q{first}-{last}.json').read_text())
    assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
    assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
    assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
    assert later['source_question_span'] == [first, last] and later['source_pdf_pages'] == [page]
    assert later['source_page_render_sha256'] == {str(page): render_hash}
    assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
    assert later['verified_printed_keys'] == {str(n): keystr[n-first] for n in range(first,last+1)}
    assert later['numbered_holds'] == {} and later['figures'] == {ref: figure_hash}
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == figure_hash
    cards = [q for q in bank['questions'] if first <= q['no'] <= last]
    assert [q['no'] for q in cards] == list(range(first,last+1))
    assert later['batch_questions_sha256'] == sha(canon(cards)) == digest
    assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
    for q, row in zip(cards, later['published']):
        n = q['no'];img = [ref] if n == (339 if first==338 else 348) else []
        assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keystr[n-first])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == img and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{page:04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == render_hash
# Complete Chapter 7 question span: Q1–Q382, with every unscored cell numbered.
for first,last,keystr,digest,page,render_hash,held,hold_hash in [
    (355,368,'ddbcccdcccdccd','6985520e18899ff185bf711ccd8d8e86f1847fe142bb0798bd5b1fa952b6b976',180,'bf4d1f256bfdc3ed89091c5851477263ed40618f6cfd32f1a4bf5d13c3de1a99',[357,367],'a3677e1d2b1f06d7445042f939e0c7aa7a44c82a9c5fa8b22af477c44023b5ad'),
    (369,382,'cccbbadccddddb','b8813ab3c2c64c5c99e3eb4e416123fa069794ed03ba4582c07c24beeb98f20e',181,'fa553d8c7e4d9b509184146be92cf40077a8d68502a57a382072bf3b17f14337',[377],'8e65fbcb9648ae7b9ee0341870eec76390245a52a1d1bf1cb9754d6b077cc330'),
]:
    later = json.loads((R / f'review-data/biology-structural-animals-dr-ali-v1-q{first}-{last}.json').read_text())
    assert later['status'] == audit['status'] and later['source_pdf'] == source and later['source_sha256'] == audit['source_sha256']
    assert later['chapter'] == bank['chapter'] and later['bank_file'] == name
    assert later['source_render_manifest_git_blob_shas'] == {'169-184': '420eb156d49d5b96c30f9e78ac61008a7e80f57b'}
    assert later['source_question_span'] == [first, last] and later['source_pdf_pages'] == [page]
    assert later['source_page_render_sha256'] == {str(page): render_hash}
    assert later['printed_key_pdf_page'] == 182 and later['printed_key_render_sha256'] == audit['printed_key_render_sha256']
    assert later['verified_printed_keys'] == {str(n): keystr[n-first] for n in range(first,last+1)}
    assert list(map(int,later['numbered_holds'])) == held and later['figures'] == {}
    assert sha(canon(later['numbered_holds'])) == hold_hash
    for n in held:
        h = later['numbered_holds'][str(n)]
        assert h['reason'] and h['printed_key'] == keystr[n-first] and h['source_pdf_pages'] == [page]
    cards = [q for q in bank['questions'] if first <= q['no'] <= last]
    assert [q['no'] for q in cards] == [n for n in range(first,last+1) if n not in held]
    assert later['batch_questions_sha256'] == sha(canon(cards)) == digest
    assert [row['printed_question'] for row in later['published']] == [q['no'] for q in cards]
    for q,row in zip(cards,later['published']):
        n=q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'structural-animals-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keystr[n-first])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == bank['chapter']
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-169-184/pdf-page-{page:04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == render_hash
assert {q['no'] for q in bank['questions']} | {16,49,82,106,119,127,152,174,185,239,241,251,256,267,276,287,325,327,330,334,357,367,377} == set(range(1,383))
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Structural Organisation in Animals'] == 1422
print('PASS Volume 1 Structural Organisation in Animals Q1–Q382: 359 cards, twenty-three holds, twenty-five figures, source pp.147–181 and printed key p.182; PDF incomplete')
