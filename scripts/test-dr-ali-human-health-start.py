#!/usr/bin/env python3
"""Pin source-reviewed Dr. Ali Human Health cards, key digests and unscored holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-human-health-and-disease-dr-ali-ex1.json'
bank = json.loads((R/'data'/name).read_text())
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_hash = '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
page_hashes = {
    '178': '13b2e81b12e0a8871b7bafe053fb2a49052b0a9079983ece55c12c8e0bbc35a1',
    '179': 'a9bb1f2d12c96744dccbc8c590a4c70f3af4dbe545cf50a45082c56c6b2763c0',
    '180': '74bfd5e2975787520daba5c2d5a63d6727f1e73940bb0736e013243f5794aac0',
    '181': '7e91b72a03ded362113bb61cb6599db5adba141a1b2835d627fe3a225d341b62',
    '182': 'a1c1d5d4f9e0834e073acea71ff980ed1bb919d9f5e2f6470c5c5341d5998177',
    '183': '0c5fe385c85f8968b5de0db03351bdc8fcedfa22062f60829fc4055fc6b40055',
    '184': '9929d3e2aad05a226b3499459928cc722071a2a586fab30b38b06046d0cbe391',
    '185': '4db89e6db8a0eff7b68803b606e9997266ce52c32ec505a55cc431b69b5cb843',
    '186': 'd71541b07c2526868f2e6e656b180d9f88b600b650604fa85001aa212663a7fe',
    '187': 'b98e29d2097c89e2a2995168e552078f257706e36c8c0aea59a8f29486b5b224',
    '188': '8aa154ae0c41ae3891af34cdad9d5e7731431cdbe1f8edb93411e589059e4a72',
    '189': '31dd74321f9511204d0b62dabf4e8a168027c07457c0a7104037fd2167fd41a8',
    '190': '6ed97b40d8c4bc1d7e5f320c32705a87f766c888ff8104d184b80fc95471e1d5',
    '191': '70387a8590284a7352e8146b1917f6433b47ab7995d736214761082b14222329',
    '192': '30bc23ad2157dd57e11291d23a9c7b4b45abd4e288d16936a81259915e7ea600',
    '193': '302c9e5fad1d97a85e843c0eea95e3c4fd36e93ed10c143eb9d13cf54ccf53b5',
    '194': 'b3473d57c68674e45c635d5d280acb4cf2a15162ddf1e2596847cfd39b4f4dcd',
    '195': 'eff067645d3c98eb9d80a60639c3f3bb087b0539e497e679872326d8bb0a1572',
    '196': '063aa64ca51fa3812ad7139e15a265b421b271ddd71283c4a5ed4f68d9307d31',
    '197': '4ec44a74af88c94e828dbf63428e724f926b7e8360e95efe99d1362364dd833c',
    '198': '115fd50ddb66493fd0033e666d1e7bd9fb3a5e73116b8fd739dd67a02ae8143d',
    '199': '63a6427caebb679ddcafeeff0ef5981eba222bf43b501d24ec6ee542d6e1e920',
}
key_hash = '63a6427caebb679ddcafeeff0ef5981eba222bf43b501d24ec6ee542d6e1e920'
spans = [
    (1, 29, [178,179], 'acbbbbabddbaacbddbbaaabdbbdcc', (3,6,9,10,17), '4b3fe12f2de0ed86985e721c79d2f38d30aa9f993c4ddbdd074ddc59c124fc1f'),
    (30, 54, [180,181], 'ddaccdaaccbaadaddbcbddadc', (30,34,38,43,44,45,52), '7264915e48903a0432c49c621440ce986b7d2d0dd497fc0c9513b93848c2f34e'),
    (55, 79, [182,183], 'acddcbddbcdccdbccabccdabb', (55,56,57,59,60,64,75), 'a9d51649951daaa00168e588bf33ced2be59461d779cd8cd0a1ff8bd813d2043'),
    (80, 93, [184], 'babcbdddbbcbaa', (85,88,93), '4fdc8a39fcc20dee80942845e0c666aa33b9d3d36fe32589811f50e0ba9efc7a'),
    (94, 108, [185], 'cbdbaddaacdacba', (100,102,104,105,107), '8ad552ca09b3936d113b1989a96a1a2ce4ccdd5f6e79fc044995ad4c7711f59c'),
    (109, 127, [186], 'ccabb dadddb bddddddc'.replace(' ',''), (110,112,114,115,118), '25b1c487bebcbf061bd3903ee9559f957de72998f76d7ba3de3dab7f434894e6'),
    (128, 144, [187], 'ddcdddddddbddcabb', (132,134,137), 'bcdf78f92089b77d878d3a70d52741f9ad66ecc93b28aec0d9853aedd6c40544'),
    (145, 158, [188], 'dbbaaabaccdcac', (147,149,150,152,158), 'cae31995cc22dc96812b0a19a930cf2e02e544b96beed8d65359848e7fb38b27'),
    (159, 187, [189,190], 'ddddbaddadbdddd aaccabaddacdcd'.replace(' ',''), (159,160,161,162,164,167,174,178,181,182,183,185,186), 'b04293092977556d0922294b862a92f83aaababb8f8ecd068084d6e4b75b797a'),
    (188, 199, [190,191,192], 'bdabcaaddadb', (188,192,194,197), 'c51d368712ecb12e2ca38aa5b81542dc7a90a5bd8e6ec058cd1f116292c55788'),
    (200, 215, [192,193,194], 'bcccbccbcddcacac', (200,201,202,206,208,212,215), 'e7b93a4e966ad29a826a902c6870d2953659deb5d7536099c384ad1ed0ff324f'),
    (216, 224, [195,196], 'ddbbbabaa', (217,218,219,220,223,224), '5f2aba8ddb571a788a50009a765a04ea4aea453c0cfee9f6641c79e37d0407e1'),
    (225, 244, [197], 'bbbcdbaccdddccbccddd', (225,227,236,241,244), 'ed1bddaae5e041575d468bc39e9f4be3dc105fb3a0a47d6d8431e5f1d81bbf8e'),
    (245, 261, [198,199], 'cdcadababacbdabaa', (245,250,254,256,258,259), '83aa49f542aa894d39ba7836988dfd469f578b88083b7b1cdb0c029788ae566b'),
]
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Human Health and Disease'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 8 · source-reviewed (Q1–Q261; 81 holds excluded)'
questions = bank['questions']
assert len(questions) == 180 and len({q['id'] for q in questions}) == 180
holds = set()
for first, last, pages, key_string, held, digest in spans:
    assert len(key_string) == last-first+1, (first, key_string)
    audit = json.loads((R/f'review-data/biology-human-health-and-disease-dr-ali-v2-q{first}-{last}.json').read_text())
    rows = [q for q in questions if first <= q['no'] <= last]
    keys = dict(zip(map(str,range(first,last+1)),key_string))
    assert audit['status'] == 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert (audit['source_pdf'], audit['source_sha256'], audit['source_render_manifest_git_blob_sha'], audit['key_render_manifest_git_blob_sha']) == (source,source_hash,'d0ef70ce27e6d71feb903bac85b285bfc0e62c06' if first >= 245 else '209b2b5df65fa6ba68b178d5f74a2595eca60cfa' if first >= 55 else '13e8a3a4b21abfad0483759fc755c30619540515','d0ef70ce27e6d71feb903bac85b285bfc0e62c06')
    assert (audit['chapter'],audit['bank_file'],audit['source_question_span']) == (bank['chapter'],name,[first,last])
    assert audit['source_pdf_pages'] == pages and audit['source_page_render_sha256'] == {str(n):page_hashes[str(n)] for n in pages}
    assert audit['printed_key_pdf_page'] == 199 and audit['printed_key_render_sha256'] == key_hash
    assert audit['verified_printed_keys'] == keys
    assert list(audit['numbered_holds']) == list(map(str,held)) and all(audit['numbered_holds'].values())
    holds.update(held)
    assert [q['no'] for q in rows] == [n for n in range(first,last+1) if n not in held]
    assert audit['batch_questions_sha256'] == digest == sha(canon(rows))
    assert list(audit['figures']) == (['193'] if first == 188 else ['203','205'] if first == 200 else ['222'] if first == 216 else [])
    assert [r['printed_question'] for r in audit['published']] == [q['no'] for q in rows]
    for q, row in zip(rows,audit['published']):
        n = q['no']
        page = 178 if n<=15 else 179 if n<=29 else 180 if n<=45 else 181 if n<=54 else 182 if n<=65 else 183 if n<=79 else 184 if n<=93 else 185 if n<=108 else 186 if n<=127 else 187 if n<=144 else 188 if n<=158 else 189 if n<=173 else 190 if n<=187 else 191 if n<=193 else 192 if n<=199 else 193 if n<=204 else 194 if n<=215 else 195 if n<=220 else 196 if n<=224 else 197 if n<=244 else 198 if n<=260 else 199
        assert q['id'] == q['qKey'] == row['id'] == f'hhd-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[str(n)])-96
        assert q['acceptedCorrect'] == [q['a']-1] and q['lockOrder'] is True
        assert q['c'] == bank['chapter'] and q['source'] == 'dr-ali' and q['section'] == 'ex1'
        assert q['sourcePdf'] == source and q['sourcePage'] == row['pdf_page'] == page
        assert q['sourcePages'] == row['pdf_pages'] == [page]
        ref = audit['figures'][str(n)]['ref'] if str(n) in audit['figures'] else None
        assert q['img'] == ([ref] if ref else []) and q['optionImages'] == [[],[],[],[]]
        if ref:
            fig = audit['figures'][str(n)]
            assert fig['printed_question'] == n and fig['source_page'] == page
            assert fig['source_crop_xyxy'] == {193:[300,2475,2500,3300], 203:[1030,1380,1750,2210], 205:[1810,300,2550,890], 222:[330,1940,1870,2390]}[n]
            assert sha((R/'images'/ref).read_bytes()) == fig['sha256']
            assert fig['source_page_sha256'] == page_hashes[str(page)]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
    for page in pages:
        folder = 'volume-2-review-198-199' if page >= 198 else 'volume-2-review-182-197' if page >= 182 else 'volume-2-review-166-181'
        render = R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == page_hashes[str(page)]
assert holds == set(range(1,262)) - {q['no'] for q in questions} and len(holds) == 81
key_render = R/'source-pdfs/dr-ali-review/volume-2-review-198-199/pdf-page-0199.jpg'
if key_render.exists(): assert sha(key_render.read_bytes()) == key_hash
index = json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name) == 1 and index['chapterCounts']['Biology|Human Health and Disease'] == 1501
print('PASS Dr. Ali Human Health and Disease Q1–Q261: 180 source/key-reviewed cards, 81 individually numbered holds; chapter numbering complete; later chapters unreviewed')
