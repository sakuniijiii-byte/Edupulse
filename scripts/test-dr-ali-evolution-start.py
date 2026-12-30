#!/usr/bin/env python3
"""Pin the first source-reviewed Dr. Ali Vol. 2 Evolution cards and numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-evolution-dr-ali-ex1.json'
bank = json.loads((R/'data'/name).read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_hash = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
source_blob = '1d5dedc942cfb0519af8fdd5cbf953230e69b545'
key_blob = '13e8a3a4b21abfad0483759fc755c30619540515'
page_hashes = {
    '150': '690bbf1cbb6f970e5bc1b3564201311f95d26e08a8352b14e161a11bb8205f64',
    '151': '10411efc5670cbb6710dcacbce14cee79793b438ce15ddffbe96d5c07bedbf1f',
    '152': '9fff4d7c6928d93248d3fcfb393c71399e71ee45ccb03faec42dd39a9ada5523',
    '153': '525efb1ef15300243bbb18222f20b9e169d7890b96421b4fce342424df615532',
    '154': 'd8cc66c894ac6fad0dc5aaf4c02aba048a3c3ac1f9f154e6b56f03e571f20f57',
    '155': '28b39bb4608a751daadb5ed3ecc13f13ef9b476599ba914364756a499d1569f6',
    '156': '7e2fe13b5f399daaf01fbe2650bae62fd655919ebba7f4bbf8ab5ba32540e5ae',
    '157': '149eeae251fff6d4b7f824519eb08a41eb3dc31ae9364f033bef30869c96cb6d',
    '158': 'a749a305f1e039da623754cd90c4fac326562befabfd093c2d1ef9a367138617',
    '159': '21f00bd75150fc2b726c1521f441cf89b5d2927cf78d67dd185abbaff42442cf',
    '160': '4bf1f82b4bc96bfcbf06b299269f4c6b0fe52792dd312a915e12788002814c7a',
    '161': '18414815df8fab6abc403095b6a992da962f2f77b91db96d605682eff80a9e3e',
    '162': 'cec672ccddc0c21c7d67729f8878723c807a9ae9585aa25515e6a3f9612ae60f',
    '163': '91511d5b16ae8d7a3b75cc64f6d02efa7cf17f42b3ed025a03374957e03469dc',
    '164': 'fbdbf0e25ee892e209db1c2de4f374a3de8a6afdacd7153f9168fa80898f7a61',
    '165': 'f7796672ed204bbade9f2b8c15a5a4d051291e36214acd2dc647ce615bcb972c',
    '166': '548ba5b67706f43d0a4375576caf5be8807db439389808c143fee7128b0eaeb4',
    '167': '939944b2cb7b25546c8366433d83c8b51431b5789c210200ab3552825a0fba78',
    '168': 'aa654a3cab978c86a2d3654e06852b687073fe936e576b0bd3689ae0df56c14f',
    '169': 'afca058f8ca1f7341624315e13158e3bc6a8929dfce9e7222d32415c967cef19',
    '170': '8ec34bd6f55692092328c927c4c6b61e215e42699d73a54a56971a52d2fff5af',
    '171': '5f2dd4f7bb675ec5d8a1bc190d2f24fa8b875cc4bbdf67b5dc572d520431af1e',
    '172': '45c307e699a1f07bee792accc4f71ba9f3ae010f570bdab78bf2a8abd50c39e8',
    '173': '12ef63f1722991e14335935621fe5e31259631ed2a257bb559bbe22dda56a733',
    '174': '79c88b5900a6cea18fc19bbe4c9c60b649ebfb3d4b028472c778de6033e0b072',
    '175': '9ac2fee69aaf9e24495734f9476eda01fd478b7aa655c9b107ba89f39fe2ffdc',
    '176': 'abab2f8f04c6ad19471bb6aefd7c6e31da92d9b3e20515ecc34083049abc8e98',
}
# The key row is from PDF p.177, not the page's printed footer (176).
key_hash = '5b3fb4c845ce1be13576e53ed23bc0bb55787b63ae472d85dc97152873d8f9e5'
spans = [
    (1, 14, 150, 'dabacadabccbdc', (1,3,5,6,7,8,9,10,12,13), '1caba1339f5dd794e5a572518eb99c9461b28e067d04452820420242f6053fde'),
    (15, 28, 151, 'ddaa ddacabc ccc'.replace(' ', ''), (15,17,19,25,27), '6dcd20d6833e61f908ab6a945034ae4848359876b99b51f98749037e3f4b5baf'),
    (29, 42, 152, 'bccdbaaddddcaa', (29,31,38,39,41), 'f8918d436ab83e886c5799817321ba0d64a0b7afe3ca1a63b3034dc09d3ae0b8'),
    (43, 69, 153, 'baccdbcacdadadacbcdccbbadab', (57,59,61,65,68), '209134657a7c3a1f76277f0d6fa80503a03d8134738275fdd505f2fa2d4026b4'),
    (70, 82, 155, 'abcacbddccbab', (71,72,74), '213c1bd6d2925a2b0cb45fcf4bbc8bd6c43d246dcb7640981b53e413ba3ecd1c'),
    (83, 91, 155, 'dcacaaaad', (84,86,88,89,91), '2a204a385087fef9f0facda21113710870a9577dcccb145380cf28a8e80ed652'),
    (92, 98, 157, 'adcbdcd', (97,), 'bee5d3e86dcaee1501fe9dcbd4d029441330f31e8f450d9c97ae63dc3d6ece91'),
    (99, 118, 159, 'cabcaccabcadddcbd bbc'.replace(' ', ''), (99,102,105,106,109,112,114), '073a58ffc9ac4a51b48c8b2252db42dc9b3458a6aad23356325eb751d8589020'),
    (119, 135, 162, 'aabacbaabbabdbadc', (123,125,126,128), 'bd30789b8c6bf87e8cf5c7b92c8e3954cff6031031599c23f652a7e5e40315a0'),
    (136, 153, 163, 'accdbcdbbbcd d bbbab'.replace(' ', ''), (142,145,146,148,149,150,152), '350604513daa36df4ed9cd27117af7599d0834f4e1eef02cfbbb1802f9b1a726'),
    (154, 169, 166, 'bdabacddaaaaacbc', (154,155,156,157,159,160,161,163), 'd95b31f59183a78faa0c31bba04638404db2bbcf2fdc2995b92e72248e2db697'),
    (170, 194, 167, 'bbaddcadbadadbdbbaadbdddc', (171,177,178,183,185), 'a53b4cca9f2e15f8c6b966fdecf2563c2e26e40d0109becef583f370dda04dbe'),
    (195, 222, 169, 'cbdbdbbbcbadadbcadadddaccada', (195,204,205,215,216,221), '7cdd55447e125f688e6713b820be7f34c71664dc0e04413699bd9b02301261a2'),
    (223, 249, 172, 'dbdcdaaaabcbccaaacdcbdbcdbc', (226,230,237,241,245,247), '0745562c7a61bff0972ed7ddf15a509a213ac8f3cb6913f19d927c4b86523cd5'),
    (250, 276, 174, 'abccc bacdbdddabdcadaaadba ba'.replace(' ', ''), (252,253,256,260,263,267,269,272,275,276), '6467ba6194996ead08cb3206872dd5950301f8087af9c357e6d5f2b34c416946'),
]
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Evolution'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 7 · source-reviewed (Q1–Q276; 87 holds excluded)'
questions = bank['questions']
assert len(questions) == 189 and len({q['no'] for q in questions}) == 189
assert len({q['id'] for q in questions}) == 189
holds = set()
for first, last, page, key_string, held, digest in spans:
    assert len(key_string) == last - first + 1, (first, key_string)
    audit = json.loads((R/f'review-data/biology-evolution-dr-ali-v2-q{first}-{last}.json').read_text())
    rows = [q for q in questions if first <= q['no'] <= last]
    assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert (audit['source_pdf'], audit['source_sha256'], audit['source_render_manifest_git_blob_sha'], audit['key_render_manifest_git_blob_sha']) == (source, source_hash, key_blob if first >= 154 else source_blob, key_blob)
    assert (audit['chapter'], audit['bank_file'], audit['source_question_span']) == ('Evolution', name, [first,last])
    expected_pages = [153,154] if first == 43 else [155,156,157] if first == 83 else [157,158,159] if first == 92 else [159,160,161] if first == 99 else [162,163] if first == 119 else [163,164,165] if first == 136 else [166,167] if first == 154 else [167,168,169] if first == 170 else [169,170,171] if first == 195 else [172,173] if first == 223 else [174,175,176] if first == 250 else [page]
    assert audit['source_pdf_pages'] == expected_pages and audit['source_page_render_sha256'] == {str(n):page_hashes[str(n)] for n in expected_pages}
    assert audit['printed_key_pdf_page'] == 177 and audit['printed_key_render_sha256'] == key_hash
    assert audit['verified_printed_keys'] == dict(zip(map(str,range(first,last+1)), key_string))
    assert list(audit['numbered_holds']) == list(map(str,held)) and all(audit['numbered_holds'].values())
    holds.update(held)
    assert len(rows) + len(held) == len(key_string)
    assert [q['no'] for q in rows] == [n for n in range(first,last+1) if n not in held]
    assert audit['batch_questions_sha256'] == digest == sha(canon(rows))
    figures = audit['figures']
    if first not in (92,250): assert figures == {}
    elif first == 92: assert list(figures) == ['92','93','95','96']
    else: assert list(figures) == ['261','262']
    assert [r['printed_question'] for r in audit['published']] == [q['no'] for q in rows]
    for q, row in zip(rows, audit['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'evo-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(audit['verified_printed_keys'][str(n)])-96
        assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
        assert q['c'] == 'Evolution' and q['source'] == 'dr-ali' and q['section'] == 'ex1'
        item_page = 154 if 56 <= n <= 69 else 156 if n in (85,87) else 157 if n in (90,92,93) else 158 if n in (94,95,96) else 159 if n in (98,100) else 160 if 101 <= n <= 108 else 161 if 110 <= n <= 118 else 162 if 119 <= n <= 124 else 163 if 127 <= n <= 136 else 164 if 137 <= n <= 144 else 165 if 147 <= n <= 153 else 166 if n == 158 else 167 if 162 <= n <= 170 else 168 if 172 <= n <= 183 else 169 if 184 <= n <= 194 else 170 if 196 <= n <= 206 else 171 if 207 <= n <= 222 else 172 if 223 <= n <= 234 else 173 if 235 <= n <= 249 else 174 if 250 <= n <= 260 else 175 if 261 <= n <= 267 else 176 if 268 <= n <= 276 else page
        assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == item_page
        assert q['sourcePages'] == row['pdf_pages'] == ([153,154] if n == 55 else [155,156] if n == 83 else [157,158] if n == 93 else [163,164] if n == 136 else [167,168] if n == 170 else [172,173] if n == 235 else [174,175] if n == 261 else [item_page])
        ref = figures[str(n)]['ref'] if str(n) in figures else None
        assert q['img'] == ([ref] if ref else []) and q['optionImages'] == [[],[],[],[]]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
        if ref:
            fig = figures[str(n)]
            assert fig['printed_question'] == n and fig['source_page'] == (175 if n in (261,262) else 158 if n != 92 else 157)
            assert len(fig['source_crop_xyxy']) == 4 and all(isinstance(x,int) for x in fig['source_crop_xyxy'])
            raw = (R/'images'/ref).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == fig['sha256']
    for source_page in expected_pages:
        folder = 'volume-2-review-166-181' if source_page >= 166 else 'volume-2-review-150-165'
        render = R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{source_page:04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == page_hashes[str(source_page)]
assert holds == set(range(1,277)) - {q['no'] for q in questions} and len(holds) == 87
key_render = R/'source-pdfs/dr-ali-review/volume-2-review-166-181/pdf-page-0177.jpg'
if key_render.exists(): assert sha(key_render.read_bytes()) == key_hash
index = json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Evolution'] == 1594
print('PASS Dr. Ali Evolution Q1–Q276: 189 source/key-reviewed cards, 87 individually numbered holds; chapter numbering complete; later chapters unreviewed')
