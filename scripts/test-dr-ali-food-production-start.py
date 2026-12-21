#!/usr/bin/env python3
"""Pin verified Dr. Ali Volume 2 Chapter 9 cells and separately held printed numbers."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-strategies-for-enhancement-in-food-production-dr-ali-ex1.json'
bank = json.loads((R/'data'/name).read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_hash = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
source_blob = '6b21d7b97260b82f004db2035ed5d644ae3fc386'
key_blob = '366035df54597eb6205e62533c09a91125a60266'
page_hashes = {
    '200': '03b6e0b91d4db8ef16449fab457102c4585ad55e9354325ae1d9ac931046b08b',
    '201': '95fac80ab1d33a0e0dea4e887da8421c6a95e56dbd86a382798b1965fbde9e8b',
    '202': '3dfaecddf0bd3914199a493415c4eeb909a69700ed8d0872e97b6473bc6dba7f',
    '203': 'a82973ae067f519fee34ca14bd7fcccfad9007522f580736020971d3f9e5b653',
    '204': '1f335bacce2e3431a7ec7126723ceedc6b0364ee4d57d28ad529a2e658bb3c5a',
    '205': '03e3dce22ba454c5da2a3fc8b7593fd3a9f19e818db080bc7b2fb42718e20ceb',
    '206': '15ffed954fb581470624f363430fe73b95d4d8295c33ec47843490317ba15bd8',
    '207': 'e8e73b4f404a50e6a3c367c828188912f814f6b006559989d6e87a317ecce730',
}
key_hash = '94157d1885ddb4a9f52a3ef01b4dd014bc24cb5d0f2041ea79426baf3d098dd5'
spans = [
    (1, 40, [200,201,202], 'adddcaaabcabbcaaddaabddaacbbbdbccccbdbca',
     (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,22,23,25,26,27,28,29,30,31,33,35,36,38,39,40),
     '390e4ea81890be433365c81bd54e6c0e61c7c8e4f8cb000c78a26db0bba83d90'),
    (41, 83, [202,203,204,205], 'aadaccabddcddbaadbdddbcbabcbbcbcaddbadadacb',
     (41,42,43,44,46,47,48,49,50,52,53,55,56,58,59,60,63,65,67,69,70,71,72,73,74,75,76,77,78,79,80,81,83),
     '6225532d01a076b8f069aa44d560d4aabd35fd6d83ff1fd6f9643d8efe8aa32d'),
    (84, 109, [206,207], 'adbbcdcbbcabdcbaabcccaadcd',
     (84,85,87,88,89,91,92,93,94,95,96,97,98,99,100,101,103,104,105,106,107,108,109),
     '4e662b6ce42ec036879b81cbe4b58348130cda4ef8958d825286d713071c9398'),
]
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Strategies for Enhancement in Food Production'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 9 · source-number-reviewed (Q1–Q220; 201 holds excluded; no printed key after Q109)'
questions = bank['questions']
assert len(questions) == 19 and len({q['id'] for q in questions}) == 19
holds = set()
for first, last, pages, grid, held, digest in spans:
    assert len(grid) == last-first+1
    audit = json.loads((R/f'review-data/biology-strategies-for-food-production-dr-ali-v2-q{first}-{last}.json').read_text())
    keys = dict(zip(map(str,range(first,last+1)),grid))
    rows = [q for q in questions if first<=q['no']<=last]
    assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert (audit['source_pdf'],audit['source_sha256'],audit['source_render_manifest_git_blob_sha'],audit['key_render_manifest_git_blob_sha']) == (source,source_hash,source_blob,key_blob)
    assert (audit['chapter'],audit['bank_file'],audit['source_question_span']) == (bank['chapter'],name,[first,last])
    assert audit['source_pdf_pages'] == pages and audit['source_page_render_sha256'] == {str(n):page_hashes[str(n)] for n in pages}
    assert audit['printed_key_pdf_page'] == 217 and audit['printed_key_render_sha256'] == key_hash
    assert audit['verified_printed_keys'] == keys
    assert list(audit['numbered_holds']) == list(map(str,held)) and all(audit['numbered_holds'].values())
    holds.update(held)
    assert [q['no'] for q in rows] == [n for n in range(first,last+1) if n not in held]
    assert audit['batch_questions_sha256'] == digest == sha(canon(rows))
    assert audit['figures'] == {}
    assert [r['printed_question'] for r in audit['published']] == [q['no'] for q in rows]
    for q,row in zip(rows,audit['published']):
        n=q['no'];page=200 if n<=15 else 201 if n<=28 else 202 if n<=42 else 203 if n<=54 else 204 if n<=68 else 205 if n<=83 else 206 if n<=96 else 207
        assert q['id'] == q['qKey'] == row['id'] == f'food-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[str(n)])-96
        assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
        assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
        assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == page
        assert q['sourcePages'] == row['pdf_pages'] == [page]
        assert q['img'] == [] and q['optionImages'] == [[],[],[],[]]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page in pages:
        render=R/f'source-pdfs/dr-ali-review/volume-2-review-200-215/pdf-page-{page:04}.jpg'
        if render.exists():assert sha(render.read_bytes()) == page_hashes[str(page)]
missing = json.loads((R/'review-data/biology-strategies-for-food-production-dr-ali-v2-q110-220-unkeyed.json').read_text())
assert missing['status'] == 'SOURCE NUMBERING REVIEWED / NO PRINTED KEY FOR Q110–Q220 / NO CARDS PUBLISHED / PRODUCTION UNVERIFIED'
assert (missing['source_pdf'],missing['source_sha256'],missing['source_render_manifest_git_blob_shas']) == (source,source_hash,{'200-215':source_blob,'216-218':key_blob})
assert missing['source_question_span'] == [110,220] and missing['source_pdf_pages'] == list(range(207,218))
assert missing['printed_key_pdf_page'] == 217 and missing['printed_key_render_sha256'] == key_hash
assert missing['last_printed_key_question'] == 109 and missing['verified_printed_keys'] == {} and missing['published'] == [] and missing['bank_file'] == name
unkeyed_ranges = {207:(110,110),208:(111,117),209:(118,132),210:(133,143),211:(144,160),212:(161,167),213:(168,174),214:(175,182),215:(183,191),216:(192,206),217:(207,220)}
assert missing['source_page_question_ranges'] == {str(page):list(pair) for page,pair in unkeyed_ranges.items()}
missing_hashes = {207:'e8e73b4f404a50e6a3c367c828188912f814f6b006559989d6e87a317ecce730',208:'902d17b3d92c21c86dde3d50afc78f5d2058509750382e52fc9e3b71b34a7227',209:'35f55d8dc73dbfbf5faea9607fa3cca15d660f3b1328ea82a03b9b5f5ce3fbad',210:'31baedc6042f1206fa78db9ebe0d0404b657f1f895ba91521c80f44ae7815329',211:'c274faeb579f84c266caceb41f53dcb8276bf74790c93df46252b034e9893f34',212:'4fe039afad30fd07bcb078c29fde6b57e46148ffd8185f9d4d57d176071120b7',213:'affca2a29e36a81f0fbbe9f8f49ca83e4ff7e092e9ef2aa43def404a64542d2f',214:'b39ad0084e8ee18b74ee7ce97d02fee232fa5f69bed2bf8a815ffe40cb2e86db',215:'560654cde80c721ec5ec6c45fba731368462fa3096fa3729a0fd325394d9e0c1',216:'7eadc7c5aae0e9c2130a66832890826b0e79eec4348af5884330d487f69d20cc',217:key_hash}
assert missing['source_page_render_sha256'] == {str(page):digest for page,digest in missing_hashes.items()}
for page,digest in missing_hashes.items():
    folder = 'volume-2-review-200-215' if page<=215 else 'volume-2-review-216-218'
    render = R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists():assert sha(render.read_bytes())==digest
assert sha(canon(missing['numbered_holds'])) == '8d18f740c877c8ba3a6766076148bf43d08fb84f322fec6338cb87715cbdf5d2'
assert list(missing['numbered_holds']) == list(map(str,range(110,221)))
for page,(first,last) in unkeyed_ranges.items():
    for n in range(first,last+1):
        row=missing['numbered_holds'][str(n)]
        assert row['source_page']==page and f'Q{n}' in row['reason'] and f'p.{page}' in row['reason'] and 'no key' in row['reason']
holds.update(range(110,221))
assert holds == set(range(1,221)) - {q['no'] for q in questions} and len(holds) == 201
key_render=R/'source-pdfs/dr-ali-review/volume-2-review-216-218/pdf-page-0217.jpg'
if key_render.exists():assert sha(key_render.read_bytes()) == key_hash
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Strategies for Enhancement in Food Production']==20
print('PASS Dr. Ali food production Q1–Q220: 19 source/key-reviewed cards, 201 individually numbered holds; Q110–Q220 lack printed keys and are unscored; chapter numbering reviewed')
