#!/usr/bin/env python3
"""Pin initial Volume 1 Anatomy cells against the source page, key and hold."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda obj: json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
keys = 'dadbbdccdabcd'
assert len(keys) == 13
bank = json.loads((R / 'data' / name).read_text())
ledger = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q1-13.json').read_text())
assert bank['subject'] == 'Biology' and bank['chapter'] == ledger['chapter'] == 'Morphology and Anatomy of Flowering Plants'
assert bank['sourceId'] == 'dr-ali' and bank['exercise'] == 'ex1b'
assert bank['sourcePdf'] == ledger['source_pdf'] == source
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 6 · source-reviewed (Q1–Q238; 30 holds excluded)'
assert ledger['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['bank_file'] == name and ledger['source_question_span'] == [1, 13]
assert ledger['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas'] == {'121-136': 'f983281c316f068e5d46a79416972e028340a248', '137-152': 'b52e0c0d36b84b81f7b1f132b8500891477a65b6'}
assert ledger['source_pdf_pages'] == [121] and ledger['source_page_render_sha256'] == {'121': '660a5c081e8a16a201b433ba4fc891467dfd000e812045f4626d91cade7814eb'}
assert ledger['printed_key_pdf_page'] == 146 and ledger['printed_key_render_sha256'] == '5cba6925136d1044b225312c0e2ac282109a0cc765c53fa46659c07e189b00d3'
assert ledger['verified_printed_keys'] == {str(n): keys[n-1] for n in range(1, 14)}
assert sha(canon(ledger['numbered_holds'])) == '2d669faa0ab5aa425e58e9f7f60b6ebbe4e3ac35887cf3433b6c8f2047db93b6'
assert list(ledger['numbered_holds']) == ['2']
assert len(bank['questions']) == 208
qs = bank['questions'][:12]
assert len(qs) == 12 and [q['no'] for q in qs] == [n for n in range(1, 14) if n != 2]
assert ledger['batch_questions_sha256'] == sha(canon(qs)) == 'c9e6369b2b0409ff32287faad0ee49cae6807bd80b98ccc9bfe29473a565dff2'
assert [row['printed_question'] for row in ledger['published']] == [q['no'] for q in qs]
for q, row in zip(qs, ledger['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(keys[n-1])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 121 and q['sourcePages'] == row['pdf_pages'] == [121]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for folder, page, digest in [('volume-1-review-121-136', 121, ledger['source_page_render_sha256']['121']), ('volume-1-review-137-152', 146, ledger['printed_key_render_sha256'])]:
    render = R / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == digest
next_ledger = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q14-26.json').read_text())
assert next_ledger['status'] == ledger['status'] and next_ledger['source_pdf'] == source
assert next_ledger['chapter'] == bank['chapter'] and next_ledger['bank_file'] == name
assert next_ledger['source_sha256'] == ledger['source_sha256']
assert next_ledger['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert next_ledger['source_question_span'] == [14, 26] and next_ledger['source_pdf_pages'] == [121, 122]
assert next_ledger['source_page_render_sha256'] == {'121': ledger['source_page_render_sha256']['121'], '122': 'fb3e1fffd06ea5ceef160f5ac61268206a77b6d02800471408067f4c4ae9fb15'}
assert next_ledger['printed_key_pdf_page'] == 146 and next_ledger['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
next_keys = 'cbcbbcddbbcdc'
assert next_ledger['verified_printed_keys'] == {str(n): next_keys[n-14] for n in range(14, 27)}
assert next_ledger['numbered_holds'] == {} and next_ledger['figures'] == {}
new = bank['questions'][12:25]
assert [q['no'] for q in new] == list(range(14, 27))
assert next_ledger['batch_questions_sha256'] == sha(canon(new)) == 'c1021d107f018ce5dba90acf9da8dab5aa87bbb4d0ab55ba45873831b30f940a'
assert [row['printed_question'] for row in next_ledger['published']] == list(range(14, 27))
for q, row in zip(new, next_ledger['published']):
    n = q['no']; page = 121 if n == 14 else 122
    pages = [121, 122] if n == 14 else [122]
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(next_keys[n-14])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render122 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0122.jpg'
if render122.exists(): assert sha(render122.read_bytes()) == next_ledger['source_page_render_sha256']['122']
third = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q27-39.json').read_text())
assert third['status'] == ledger['status'] and third['source_pdf'] == source
assert third['chapter'] == bank['chapter'] and third['bank_file'] == name
assert third['source_sha256'] == ledger['source_sha256']
assert third['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert third['source_question_span'] == [27, 39] and third['source_pdf_pages'] == [122, 123]
assert third['source_page_render_sha256'] == {'122': next_ledger['source_page_render_sha256']['122'], '123': '01af8a820130bf5289cccc9d8e29f0b8c222dc14d8564c46f66a242ece2c3fb3'}
assert third['printed_key_pdf_page'] == 146 and third['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
third_keys = 'adcacacdadbac'
assert third['verified_printed_keys'] == {str(n): third_keys[n-27] for n in range(27, 40)}
assert sha(canon(third['numbered_holds'])) == '0e4ee0fa8ff24827bb258df44dbc869c7d1ad3ed1d03d129f29c248323d95e46'
held = {int(n) for n in third['numbered_holds']}
assert held == {32, 37, 39} and third['figures'] == {}
more = bank['questions'][25:35]
assert [q['no'] for q in more] == [n for n in range(27, 40) if n not in held]
assert third['batch_questions_sha256'] == sha(canon(more)) == '252d0c0c7cb581d9c380ae64f6576ba39c3297d5fb5d023984fa6cbf8f6aa84b'
assert [row['printed_question'] for row in third['published']] == [q['no'] for q in more]
for q, row in zip(more, third['published']):
    n = q['no']; page = 122 if n == 27 else 123
    pages = [122, 123] if n == 27 else [123]
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(third_keys[n-27])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render123 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0123.jpg'
if render123.exists(): assert sha(render123.read_bytes()) == third['source_page_render_sha256']['123']
fourth = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q40-49.json').read_text())
assert fourth['status'] == ledger['status'] and fourth['source_pdf'] == source
assert fourth['chapter'] == bank['chapter'] and fourth['bank_file'] == name
assert fourth['source_sha256'] == ledger['source_sha256']
assert fourth['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert fourth['source_question_span'] == [40, 49] and fourth['source_pdf_pages'] == [123, 124]
assert fourth['source_page_render_sha256'] == {'123': third['source_page_render_sha256']['123'], '124': 'd790a612e7c34a53db56736d9b2e33f596d3a6519b243d425406f1c7d315faf8'}
assert fourth['printed_key_pdf_page'] == 146 and fourth['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
fourth_keys = 'abddcddcbd'
assert fourth['verified_printed_keys'] == {str(n): fourth_keys[n-40] for n in range(40, 50)}
assert fourth['numbered_holds'] == {} and fourth['figures'] == {}
last = bank['questions'][35:45]
assert [q['no'] for q in last] == list(range(40, 50))
assert fourth['batch_questions_sha256'] == sha(canon(last)) == 'a784a77067c59f3960ddf8d712be7dd58c3d6b0cf4237a6a5f5b67b196668ee1'
assert [row['printed_question'] for row in fourth['published']] == [q['no'] for q in last]
for q, row in zip(last, fourth['published']):
    n = q['no']; page = 123 if n == 40 else 124
    pages = [123, 124] if n == 40 else [124]
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(fourth_keys[n-40])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render124 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0124.jpg'
if render124.exists(): assert sha(render124.read_bytes()) == fourth['source_page_render_sha256']['124']
fifth = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q50-62.json').read_text())
assert fifth['status'] == ledger['status'] and fifth['source_pdf'] == source
assert fifth['chapter'] == bank['chapter'] and fifth['bank_file'] == name
assert fifth['source_sha256'] == ledger['source_sha256']
assert fifth['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert fifth['source_question_span'] == [50, 62] and fifth['source_pdf_pages'] == [125]
assert fifth['source_page_render_sha256'] == {'125': '8c46b8e42dbf09ddd7b0ea78e4cf8a6f9b3935498b192cbed535e887843e6f33'}
assert fifth['printed_key_pdf_page'] == 146 and fifth['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
fifth_keys = 'bbddcbdbbcddb'
assert fifth['verified_printed_keys'] == {str(n): fifth_keys[n-50] for n in range(50, 63)}
assert sha(canon(fifth['numbered_holds'])) == '78f29dd44c2bf90135b63f98ab99e1065ea89ce0903ae5155b133c808126c328'
assert list(fifth['numbered_holds']) == ['51', '61'] and fifth['figures'] == {}
final_batch = bank['questions'][45:56]
assert [q['no'] for q in final_batch] == [n for n in range(50, 63) if n not in (51, 61)]
assert fifth['batch_questions_sha256'] == sha(canon(final_batch)) == '313ed0d69d5974018f3087fd043bfb4571693aa6dd88324fd0cc7e7cd3d848da'
assert [row['printed_question'] for row in fifth['published']] == [q['no'] for q in final_batch]
for q, row in zip(final_batch, fifth['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(fifth_keys[n-50])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 125 and q['sourcePages'] == row['pdf_pages'] == [125]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render125 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0125.jpg'
if render125.exists(): assert sha(render125.read_bytes()) == fifth['source_page_render_sha256']['125']
sixth = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q63-76.json').read_text())
assert sixth['status'] == ledger['status'] and sixth['source_pdf'] == source
assert sixth['chapter'] == bank['chapter'] and sixth['bank_file'] == name
assert sixth['source_sha256'] == ledger['source_sha256']
assert sixth['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert sixth['source_question_span'] == [63, 76] and sixth['source_pdf_pages'] == [126]
assert sixth['source_page_render_sha256'] == {'126': '31a4183d1571848f8926c39c1b91edc869dcf735e303a2a27b2764f8808e5d07'}
assert sixth['printed_key_pdf_page'] == 146 and sixth['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
sixth_keys = 'cadacadddaccdd'
assert sixth['verified_printed_keys'] == {str(n): sixth_keys[n-63] for n in range(63, 77)}
assert sha(canon(sixth['numbered_holds'])) == 'be666bdc3f9ffb82fe3a4111171f25425183b9dacfa4d684480e65190fab9ab0'
assert list(sixth['numbered_holds']) == ['70', '74'] and sixth['figures'] == {}
tail = bank['questions'][56:68]
assert [q['no'] for q in tail] == [n for n in range(63, 77) if n not in (70, 74)]
assert sixth['batch_questions_sha256'] == sha(canon(tail)) == '8e1b7d7602d40cad33f08b18942352666893115c12e74aa5ec65449908e88cca'
assert [row['printed_question'] for row in sixth['published']] == [q['no'] for q in tail]
for q, row in zip(tail, sixth['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(sixth_keys[n-63])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 126 and q['sourcePages'] == row['pdf_pages'] == [126]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render126 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0126.jpg'
if render126.exists(): assert sha(render126.read_bytes()) == sixth['source_page_render_sha256']['126']
seventh = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q77-87.json').read_text())
assert seventh['status'] == ledger['status'] and seventh['source_pdf'] == source
assert seventh['chapter'] == bank['chapter'] and seventh['bank_file'] == name
assert seventh['source_sha256'] == ledger['source_sha256']
assert seventh['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert seventh['source_question_span'] == [77, 87] and seventh['source_pdf_pages'] == [126, 127]
assert seventh['source_page_render_sha256'] == {'126': sixth['source_page_render_sha256']['126'], '127': '3c620dac5a7620612100ec3a3262cacb91de2ff447bf9549b853fbab8e2d461a'}
assert seventh['printed_key_pdf_page'] == 146 and seventh['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
seventh_keys = 'aaabbacdaba'
assert seventh['verified_printed_keys'] == {str(n): seventh_keys[n-77] for n in range(77, 88)}
assert seventh['numbered_holds'] == {}
figures = {'pdf-figures/biology-anatomy-dr-ali-v1-q082-vascular-bundles.png': 'db795430f45d305c1e7a2e71412827a19ff5515994d99b81aac0b238e4d2b136', 'pdf-figures/biology-anatomy-dr-ali-v1-q083-vascular-bundles.png': '34d1d3c2086786bbdab3c4cbdad9dddbb3f3c93bdbe3246f324a122af5be8f71'}
assert seventh['figures'] == figures
for ref, digest in figures.items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
seventh_cards = bank['questions'][68:79]
assert [q['no'] for q in seventh_cards] == list(range(77, 88))
assert seventh['batch_questions_sha256'] == sha(canon(seventh_cards)) == '7363c8a321b4a36cc5d2a0d89a2fc5a23681cc16753517299783841999c1cb38'
assert [row['printed_question'] for row in seventh['published']] == [q['no'] for q in seventh_cards]
for q, row in zip(seventh_cards, seventh['published']):
    n = q['no']; page = 126 if n == 77 else 127
    pages = [126, 127] if n == 77 else [127]
    refs = [f'pdf-figures/biology-anatomy-dr-ali-v1-q{n:03}-vascular-bundles.png'] if n in (82, 83) else []
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(seventh_keys[n-77])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render127 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0127.jpg'
if render127.exists(): assert sha(render127.read_bytes()) == seventh['source_page_render_sha256']['127']
eighth = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q88-97.json').read_text())
assert eighth['status'] == ledger['status'] and eighth['source_pdf'] == source
assert eighth['chapter'] == bank['chapter'] and eighth['bank_file'] == name
assert eighth['source_sha256'] == ledger['source_sha256']
assert eighth['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert eighth['source_question_span'] == [88, 97] and eighth['source_pdf_pages'] == [128]
assert eighth['source_page_render_sha256'] == {'128': '005ec2fb6e671281a30c8cf35486672e4ac4f09e5fd96022257a869ef319e475'}
assert eighth['printed_key_pdf_page'] == 146 and eighth['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
eighth_keys = 'dccbccdccd'
assert eighth['verified_printed_keys'] == {str(n): eighth_keys[n-88] for n in range(88, 98)}
assert eighth['numbered_holds'] == {} and eighth['figures'] == {}
eighth_cards = bank['questions'][79:89]
assert [q['no'] for q in eighth_cards] == list(range(88, 98))
assert eighth['batch_questions_sha256'] == sha(canon(eighth_cards)) == '70c290cd39bdf95ba158366750d2dd30fe3384df6e7bd3ac2fd59d4331900be7'
assert [row['printed_question'] for row in eighth['published']] == [q['no'] for q in eighth_cards]
for q, row in zip(eighth_cards, eighth['published']):
    n = q['no']
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(eighth_keys[n-88])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == 128 and q['sourcePages'] == row['pdf_pages'] == [128]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
render128 = R / 'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-0128.jpg'
if render128.exists(): assert sha(render128.read_bytes()) == eighth['source_page_render_sha256']['128']
# Subsequent batches must retain complete numbered dispositions and pinned source/key cells.
for label, lo, hi, keys, digest, hold_digest, held, pages, page_digests in [
    ('98-110', 98, 110, 'baabdabdacaad', 'cecfcfe9693b341d112fba226e0fda58f8da5eb0a2c5915d1b999d628525f4a3', 'dbcfbcd2c1493547a57436048053a793c99e9015004eccca378787e0ed3eaf23', {98, 104}, [128, 129], {'128': '005ec2fb6e671281a30c8cf35486672e4ac4f09e5fd96022257a869ef319e475', '129': '29f63136697a622c1e7e823e4cc1b2a6164791c923b15cba448b661887ab78ad'}),
    ('111-119', 111, 119, 'dbdccbadc', 'a358033963a35702f12163f0126bb716cb167729178a8b12b380746194a02255', '37ef1779b09cbb482ca7fffbb7d2f5a849dac5b57479e90184762f8a04655c27', {112, 113, 118}, [130], {'130': '079f1c995e9211917943790cd2d64f7423912af1d6607388953aca1cc5e7d825'}),
    ('120-133', 120, 133, 'bacabbcaddbcba', '2c49fdba78a56eb4e9bcc0e1c08da1aea5eb6a90c5f61f9790c3cf6ac3195ef4', '6fd971fec088508f71cafb58211882fd0850a75663631d0d72c2743dfd98fd8a', {123, 126}, [130, 131], {'130': '079f1c995e9211917943790cd2d64f7423912af1d6607388953aca1cc5e7d825', '131': '5a00325cbe6fde7bb9d685ee829cb3b99975852f9a1c4d544b21fb03e20a9c0e'}),
]:
    audit = json.loads((R / f'review-data/biology-anatomy-dr-ali-v1-q{label}.json').read_text())
    assert audit['status'] == ledger['status'] and audit['source_pdf'] == source
    assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
    assert audit['source_sha256'] == ledger['source_sha256']
    assert audit['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
    assert audit['source_question_span'] == [lo, hi] and audit['source_pdf_pages'] == pages
    assert audit['source_page_render_sha256'] == page_digests
    assert audit['printed_key_pdf_page'] == 146 and audit['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
    assert len(keys) == hi-lo+1 and audit['verified_printed_keys'] == {str(n): keys[n-lo] for n in range(lo, hi+1)}
    assert sha(canon(audit['numbered_holds'])) == hold_digest
    assert {int(n) for n in audit['numbered_holds']} == held and audit['figures'] == {}
    for n, hold in audit['numbered_holds'].items():
        assert hold['printed_key'] == keys[int(n)-lo] and hold['reason'] and hold['source_pdf_pages']
    cards = [q for q in bank['questions'] if lo <= q['no'] <= hi]
    assert [q['no'] for q in cards] == [n for n in range(lo, hi+1) if n not in held]
    assert sha(canon(cards)) == digest == audit['batch_questions_sha256']
    assert [row['printed_question'] for row in audit['published']] == [q['no'] for q in cards]
    for q, row in zip(cards, audit['published']):
        n = q['no']; page = 129 if n <= 110 else 130 if n <= 119 else 131
        source_pages = [128, 129] if n == 98 else [130, 131] if n == 120 else [page]
        assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-lo])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == source_pages
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page, expected in page_digests.items():
        render = R / f'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == expected
ninth = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q134-149.json').read_text())
assert ninth['status'] == ledger['status'] and ninth['source_pdf'] == source
assert ninth['chapter'] == bank['chapter'] and ninth['bank_file'] == name
assert ninth['source_sha256'] == ledger['source_sha256']
assert ninth['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert ninth['source_question_span'] == [134, 149] and ninth['source_pdf_pages'] == [131, 132, 133, 134]
assert ninth['source_page_render_sha256'] == {'131': '5a00325cbe6fde7bb9d685ee829cb3b99975852f9a1c4d544b21fb03e20a9c0e', '132': '719260d9f38643e6c171f0452215224fc63724864f710d0982d2d80baccc3b88', '133': '0b65f55e85153b1618424e13459c0a6e6dc0b1c85be8ba4feda4c7f035d40fba', '134': 'eb01ca199d2dcf62dac647cc1ef4d76111e759a433d0f655e6b5b508ec8106f0'}
assert ninth['printed_key_pdf_page'] == 146 and ninth['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
ninth_keys = 'dabacbbaccacabbd'
assert ninth['verified_printed_keys'] == {str(n): ninth_keys[n-134] for n in range(134, 150)}
assert sha(canon(ninth['numbered_holds'])) == 'bf9b7762fba1d5a58cee0cc2afcfdfaca466f09f167b485a694d9e79e3ca2c9d'
assert {int(n) for n in ninth['numbered_holds']} == {142, 146}
for n, hold in ninth['numbered_holds'].items():
    assert hold['printed_key'] == ninth_keys[int(n)-134] and hold['reason'] and hold['source_pdf_pages']
figure_shas = {
    'q144-monocot-stem-bundle': '508b1d55b9339766e971fd31f078188996f6399a20b31ef3d51c457488ae0ccf',
    'q145-root-apex': '69ac2fd0ce0053e656733946c64c72c2775804127cef62538f9af7508b5a5b92',
    'q147-dicot-stem': '7e890cf67495f469a748388d61b2c64dd915f88b020cdf7760a125940a83fc66',
    'q148-dicot-leaf': 'b4bb8b9b7201dc01e82fe5c2912e2895dbe014208e77a8cdfbf41259d4cabb03',
    'q149-dicot-root': '5784abcd834f2cd93ab88c2f5da6d2261f058c50597e8476b5832340b85b5be0',
}
assert ninth['figures'] == {f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png': digest for tag, digest in figure_shas.items()}
for ref, digest in ninth['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
ninth_cards = bank['questions'][118:132]
assert [q['no'] for q in ninth_cards] == [n for n in range(134, 150) if n not in (142, 146)]
assert ninth['batch_questions_sha256'] == sha(canon(ninth_cards)) == '75de3feceac44ed6e49d9eac556f27d4f7fff320ddd7471b4670bedaa95cbf03'
assert [row['printed_question'] for row in ninth['published']] == [q['no'] for q in ninth_cards]
for q, row in zip(ninth_cards, ninth['published']):
    n = q['no']; page = 132 if n <= 144 else 133 if n <= 147 else 134
    pages = [131, 132] if n == 134 else [133, 134] if n == 147 else [page]
    refs = [f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png' for tag in figure_shas if tag.startswith(f'q{n:03}-')]
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(ninth_keys[n-134])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in ninth['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-121-136/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
tenth = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q150-162.json').read_text())
assert tenth['status'] == ledger['status'] and tenth['source_pdf'] == source
assert tenth['chapter'] == bank['chapter'] and tenth['bank_file'] == name
assert tenth['source_sha256'] == ledger['source_sha256']
assert tenth['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert tenth['source_question_span'] == [150, 162] and tenth['source_pdf_pages'] == [135, 136, 137]
assert tenth['source_page_render_sha256'] == {'135': 'e2689c03e7b82b2fb495258b1bd7710099669ea8fa6095abab48ec4221275541', '136': '31416b86ca1b1382445b6872d2f1627b03213aac0b7d78acd3fb8918daaa28a5', '137': 'a606d375bf100590d1dc532002e9da19ec3561d4c3db924f823ed6f7f245da48'}
assert tenth['printed_key_pdf_page'] == 146 and tenth['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
tenth_keys = 'aaaaaaadadcad'
assert tenth['verified_printed_keys'] == {str(n): tenth_keys[n-150] for n in range(150, 163)}
assert sha(canon(tenth['numbered_holds'])) == '8911e2b7f846cda51867413f975abcb30181a1e61efccc40d9bb0402fa999a25'
assert {int(n) for n in tenth['numbered_holds']} == {151, 154, 155, 159}
for n, hold in tenth['numbered_holds'].items():
    assert hold['printed_key'] == tenth_keys[int(n)-150] and hold['reason'] and hold['source_pdf_pages']
tenth_figure_shas = {
    'q150-monocot-stem': 'c05758d512342e7a3f3441b8d3c9f28c8522c4f3abbb835648a56b6f6f1e8d07',
    'q152-shoot-apex': '1451e7fcd03e026dca148b7b4a72aeeab786d0052da0f754d4d8f528904b2f76',
    'q153-simple-tissues': '0602b33204773c67dcb71caab949796d9d34d7fc3e195e6d359fe91f35da1021',
    'q156-dicot-secondary-growth': 'a8a00c0d22b524bdc65ac657f9f00725a28f0ed6d13ba84ccd3f5bbc0ed921c8',
    'q157-lenticel': '5bfce2e7fc2d8feddecf512130b0d9a0fe6add675ee1e11bdf36516c657c81ae',
    'q158-old-dicot-root': '73ecc61d8f755f84368fbb36a9b0e27da0bb203e443b09d9a4c5019a94ec7e4a',
}
assert tenth['figures'] == {f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png': digest for tag, digest in tenth_figure_shas.items()}
for ref, digest in tenth['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
tenth_cards = bank['questions'][132:141]
assert [q['no'] for q in tenth_cards] == [n for n in range(150, 163) if n not in (151, 154, 155, 159)]
assert tenth['batch_questions_sha256'] == sha(canon(tenth_cards)) == '857312bc4bcec7de317ffd3d506fafc4681d0632fbbaabb5a18c6e815499c7f4'
assert [row['printed_question'] for row in tenth['published']] == [q['no'] for q in tenth_cards]
for q, row in zip(tenth_cards, tenth['published']):
    n = q['no']; page = 135 if n <= 152 else 136 if n <= 156 else 137
    refs = [f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png' for tag in tenth_figure_shas if tag.startswith(f'q{n:03}-')]
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(tenth_keys[n-150])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in tenth['source_page_render_sha256'].items():
    folder = 'volume-1-review-121-136' if int(page) <= 136 else 'volume-1-review-137-152'
    render = R / f'source-pdfs/dr-ali-review/{folder}/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
eleventh = json.loads((R / 'review-data/biology-anatomy-dr-ali-v1-q163-180.json').read_text())
assert eleventh['status'] == ledger['status'] and eleventh['source_pdf'] == source
assert eleventh['chapter'] == bank['chapter'] and eleventh['bank_file'] == name
assert eleventh['source_sha256'] == ledger['source_sha256']
assert eleventh['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
assert eleventh['source_question_span'] == [163, 180] and eleventh['source_pdf_pages'] == [137, 138, 139]
assert eleventh['source_page_render_sha256'] == {'137': 'a606d375bf100590d1dc532002e9da19ec3561d4c3db924f823ed6f7f245da48', '138': '378f0521f74101f285ddf9f412f98805b2f96a8d6724d1d228d888dcd63996ea', '139': 'e5bbfd8854133ce5737153a35aa471b26b239c84a47c060a7f843daf0c85af12'}
assert eleventh['printed_key_pdf_page'] == 146 and eleventh['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
eleventh_keys = 'dadbdcadddabdbacba'
assert eleventh['verified_printed_keys'] == {str(n): eleventh_keys[n-163] for n in range(163, 181)}
assert sha(canon(eleventh['numbered_holds'])) == '4279907fad87d18a84b5cf5b5c8c1dbb5646b97e57b199ec9073603a3e8a712d'
assert {int(n) for n in eleventh['numbered_holds']} == {165, 167, 180}
for n, hold in eleventh['numbered_holds'].items():
    assert hold['printed_key'] == eleventh_keys[int(n)-163] and hold['reason'] and hold['source_pdf_pages']
eleventh_figure_shas = {
    'q164-stomatal-apparatus': 'baee73e65679368e8f45842c11421045b8fde92ab8ec1026391dd0e184dfac1c',
    'q168-dicot-stem-labels': '1c21faa7c339f41ed2837c16624a7c5d1da0a093612b4fff0dd93c35ceba1cc3',
    'q173-root-zones': '66c9a5c5fef746626d603f830722d704de643ffd75d62c5b1d1452dd8277e322',
}
assert eleventh['figures'] == {f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png': digest for tag, digest in eleventh_figure_shas.items()}
for ref, digest in eleventh['figures'].items():
    blob = (R / 'images' / ref).read_bytes()
    assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
eleventh_cards = bank['questions'][141:156]
assert [q['no'] for q in eleventh_cards] == [n for n in range(163, 181) if n not in (165, 167, 180)]
assert eleventh['batch_questions_sha256'] == sha(canon(eleventh_cards)) == '81f664a8c07a750820468a2ce83634c6d66658ddcc33f0bf7520c14731644818'
assert [row['printed_question'] for row in eleventh['published']] == [q['no'] for q in eleventh_cards]
for q, row in zip(eleventh_cards, eleventh['published']):
    n = q['no']; page = 138 if n <= 168 else 139
    pages = [137, 138] if n == 163 else [page]
    refs = [f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png' for tag in eleventh_figure_shas if tag.startswith(f'q{n:03}-')]
    assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
    assert q['a'] == row['printed_key'] == ord(eleventh_keys[n-163])-96 and q['acceptedCorrect'] == [q['a']-1]
    assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == pages
    assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
    assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
    assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
    assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
    assert sha(q['q'].encode()) == row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
for page, expected in eleventh['source_page_render_sha256'].items():
    render = R / f'source-pdfs/dr-ali-review/volume-1-review-137-152/pdf-page-{int(page):04}.jpg'
    if render.exists(): assert sha(render.read_bytes()) == expected
# Terminal Anatomy source ranges: complete question-number disposition, not complete PDF publication.
for label, lo, hi, keystring, batch_digest, hold_digest, held, pages, page_digests, figure_digests in [
    ('181-201', 181, 201, 'ddabccbccaddbabbdaacc', 'a943123ee745bdaed58adaed22da8203864d544f6c2ce1122b12a833c01b875d', '86bf81a20d22d0599faa8d9096c1b69942a269cb044fe4a4b06cfacf1ae2fdc7', {181, 182, 184, 189}, [140, 141], {'140': 'cc56559637baa7733ee5c4269443f8870b303967a5d74224a33808d8e0cddcd2', '141': '5fe96d4a6072e4dfd8adf6303e19c0f07b252b4d94fc267e0c15655774d177cc'}, {'q192-shoot-apex': '921b39299cdc771ca0edbc6d5f3aeea43cad5e0e1d2a3006d3e2895dc3c81595'}),
    ('202-222', 202, 222, 'accbbadabbcaccbbbaddb', 'fa2efc7fee1b3f6655c94a01cba897c1d90d92b59fa4b9f6072b9af30ac0ed28', None, set(), [142, 143], {'142': '594fbb387828927e2a6a1d1bd581113da5c895fe8edd7a30fdb1f214a9933ca3', '143': '301e79cf3b81dd0b17d8bcca717e4692476d2ffaa1281773e4c04584bf49e669'}, {'q215-isobilateral-leaf': '510d70feba6aacc959f3c7b8db71960348011c75a27c2b1a87b69fb347c417dc'}),
    ('223-238', 223, 238, 'ddacbcbdcbacbdbd', '47a95fbdbfc884960b575e8bc23bd1c31ef3e70d54fc66c13217482e0d63ba99', '039d1a02e0da241038297e67cf2e4350ffca3542eac4a3191b8d2004a0831f0f', {226, 236}, [144, 145], {'144': '59c017c2cc10f60a1a18e17c84404ace93c05a72208a486718a3d41ebbfd9af1', '145': 'c2b094dc5e524f24c8a4dbbde3aeb776ab590193268ffb72f082de2c042de12d'}, {}),
]:
    audit = json.loads((R / f'review-data/biology-anatomy-dr-ali-v1-q{label}.json').read_text())
    expected_status = 'LOCAL SOURCE-VERIFIED CHAPTER NUMBERING / PRODUCTION UNVERIFIED' if lo == 223 else ledger['status']
    assert audit['status'] == expected_status and audit['source_pdf'] == source
    assert audit['chapter'] == bank['chapter'] and audit['bank_file'] == name
    assert audit['source_sha256'] == ledger['source_sha256']
    assert audit['source_render_manifest_git_blob_shas'] == ledger['source_render_manifest_git_blob_shas']
    assert audit['source_question_span'] == [lo, hi] and audit['source_pdf_pages'] == pages
    assert audit['source_page_render_sha256'] == page_digests
    assert audit['printed_key_pdf_page'] == 146 and audit['printed_key_render_sha256'] == ledger['printed_key_render_sha256']
    assert len(keystring) == hi-lo+1 and audit['verified_printed_keys'] == {str(n): keystring[n-lo] for n in range(lo, hi+1)}
    assert {int(n) for n in audit['numbered_holds']} == held
    if hold_digest is not None: assert sha(canon(audit['numbered_holds'])) == hold_digest
    for n, hold in audit['numbered_holds'].items():
        assert hold['printed_key'] == keystring[int(n)-lo] and hold['reason'] and hold['source_pdf_pages']
    refs_expected = {f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png': digest for tag, digest in figure_digests.items()}
    assert audit['figures'] == refs_expected
    for ref, digest in refs_expected.items():
        blob = (R / 'images' / ref).read_bytes()
        assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == digest
    cards = [q for q in bank['questions'] if lo <= q['no'] <= hi]
    assert [q['no'] for q in cards] == [n for n in range(lo, hi+1) if n not in held]
    assert audit['batch_questions_sha256'] == sha(canon(cards)) == batch_digest
    assert [row['printed_question'] for row in audit['published']] == [q['no'] for q in cards]
    for q, row in zip(cards, audit['published']):
        n = q['no']; page = 140 if n <= 192 else 141 if n <= 201 else 142 if n <= 212 else 143 if n <= 222 else 144 if n <= 236 else 145
        refs = [f'pdf-figures/biology-anatomy-dr-ali-v1-{tag}.png' for tag in figure_digests if tag.startswith(f'q{n:03}-')]
        assert q['id'] == q['qKey'] == row['id'] == f'anatomy-dr-ali-v1-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keystring[n-lo])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] == page and q['sourcePages'] == row['pdf_pages'] == [page]
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1b' and q['sourcePdf'] == source
        assert q['c'] == bank['chapter'] and q['topic'] == 'Anatomy of Flowering Plants'
        assert q['lockOrder'] is True and q['img'] == row['figure_refs'] == refs and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page, expected in page_digests.items():
        render = R / f'source-pdfs/dr-ali-review/volume-1-review-137-152/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == expected
assert set(range(1, 239)) == {q['no'] for q in bank['questions']} | {int(n) for label in ('1-13', '14-26', '27-39', '40-49', '50-62', '63-76', '77-87', '88-97', '98-110', '111-119', '120-133', '134-149', '150-162', '163-180', '181-201', '202-222', '223-238') for n in json.loads((R / f'review-data/biology-anatomy-dr-ali-v1-q{label}.json').read_text())['numbered_holds']}
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants'] == 2189
print('PASS Volume 1 Anatomy Q1–Q238: 208 cards, 30 holds, eighteen figures, source pp.121–145 and printed key p.146')
