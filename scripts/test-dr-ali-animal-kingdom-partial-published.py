#!/usr/bin/env python3
"""Guard 208 source-reviewed Q1–Q275 cards and 67 numbered source holds.

Historical batches remain pinned to their original audits; twenty-three figure holds have
independent resolution audits. Held source cells remain unapproved. When ignored
source renders exist locally, check their bytes against the tracked fingerprints.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
AUDITS = [ROOT / f'review-data/biology-animal-kingdom-dr-ali-q{lo}-{hi}.json'
          for lo, hi in ((1, 9), (10, 18), (19, 28), (30, 38), (40, 51), (52, 63), (64, 74), (75, 88), (89, 101), (102, 117), (118, 128), (129, 135), (136, 142), (143, 161), (162, 172), (173, 188), (189, 202), (203, 213), (214, 232), (233, 245), (246, 258), (259, 275))]
RENDERS = ROOT / 'source-pdfs/dr-ali-review/animal-kingdom'
SOURCE_SHA = 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
BANK_FILE = 'biology-animal-kingdom-dr-ali-ex1.json'
BATCHES = ([1, 3, 4, 6, 7, 8, 9], [10, 11, 13, 14, 15, 17],
           [19, 20, 21, 22, 24, 25, 26, 27, 28],
           [30, 31, 32, 34, 35, 36, 37, 38],
           [40, 41, 42, 44, 45, 47, 48, 49, 50, 51],
           [52, 53, 54, 56, 58, 61],
           [64, 65, 70, 71, 72, 73, 74],
           [77, 78, 79, 80, 84, 85, 86],
           [93, 94, 95, 98, 99, 100],
           [105, 106, 107, 111, 112, 113, 114, 117],
           [119, 120, 121, 122, 124, 125, 126, 127, 128],
           [130, 131, 133, 134, 135],
           [140, 141],
           [145, 146, 148, 149, 150, 151, 152, 153, 154, 155, 157, 158, 160],
           list(range(162, 173)),
           [174, 175, 176, 178, 179, 180, 181, 182, 185, 186, 187, 188],
           [190, 191, 192, 193, 194, 196, 198, 200, 201, 202],
           [204, 205, 206, 207, 209, 213],
           [214, 215, 222, 223, 225, 226, 227, 229, 230, 231, 232],
           [233, 234, 235, 236, 237, 238, 239, 241, 242, 243, 244, 245],
           [246, 247, 248, 249, 250, 252, 255, 256, 257, 258],
           [259, 265, 266, 267, 269, 270, 271, 273, 274, 275])
KEYS = dict(zip(range(1, 276), 'adcabdcda' + 'dbbdbdadc' + 'dbccddbdcb' + 'b' + 'bdcdcdcdd' + 'd' + 'bdcdddabadda' + 'ddbcdaaddbac' + 'bdddcddbadb' + 'cbbdddad dabdda'.replace(' ', '') + 'aacdbcacbcbdd' + 'daddabbcaccadadb' + 'acccaaabbdc' + 'adbbcac' + 'aabccca' + 'badbdadacaabacbcaca' + 'cbadddbccbc' + 'caddcddcdcabbcbd' + 'baaaaaccbcdbbb' + 'aaaacddaddb' + 'ddcdcaadaabaaaddbcb' + 'accdcbbaadadb' + 'cacbabbdbabcc' + 'baabcaacbaaaacbca'))


def digest(value):
    return hashlib.sha256(value).hexdigest()


def main():
    bank = json.loads((DATA / BANK_FILE).read_text())
    audits = [json.loads(p.read_text()) for p in AUDITS]
    catalog = json.loads((DATA / 'practice-bank-index.json').read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['subject'] == 'Biology'
    assert bank['chapter'] == 'Animal Kingdom' and bank['exercise'] == 'ex1'
    assert bank['sourcePdf'] == 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
    assert list(KEYS) == list(range(1, 276))
    qs = bank['questions']
    historical = [n for batch in BATCHES for n in batch]
    resolved = {16: (70, 1, (146, 824, 910, 1224), 1),
                57: (74, 1, (285, 686, 440, 910), 5),
                68: (75, 3, (200, 480, 831, 719), 6),
                76: (76, 2, (156, 165, 523, 337), 7),
                81: (76, 1, (155, 808, 1167, 961), 7),
                89: (77, 1, (175, 545, 1055, 755), 8),
                90: (77, 1, (190, 817, 910, 1262), 8),
                103: (79, 1, (165, 200, 1060, 560), 9),
                110: (80, 1, (145, 145, 955, 480), 9),
                118: (81, 1, (155, 145, 770, 425), 10)}
    assert [q['no'] for q in qs] == sorted(historical + list(resolved) + [29, 39, 129, 136, 137, 138, 139, 144, 203, 208, 218, 220, 221])
    assert bank['exerciseLabel'] == 'Chapter 4 · source-reviewed (Q1–Q275; 67 holds excluded)'
    for batch, audit in zip(BATCHES, audits):
        assert audit['source_sha256'] == SOURCE_SHA
        assert audit['source_pdf'] == bank['sourcePdf'] and audit['chapter'] == bank['chapter']
        assert audit['bank_file'] == BANK_FILE and audit['printed_key_pdf_page'] == 97
        lo, hi = audit['source_question_span']
        assert batch == [q['no'] for q in qs if lo <= q['no'] <= hi and q['no'] not in resolved and q['no'] not in {129,136,137,138,139,144,203,208,218,220,221}]
        assert batch == [r['printed_question'] for r in audit['published']]
        key_field = f'verified_printed_keys_q{lo}_to_q{hi}'
        assert audit[key_field] == {str(n): KEYS[n] for n in range(lo, hi + 1)}
        part = [q for q in qs if q['no'] in batch]
        digest_field = 'bank_questions_sha256' if lo == 1 else 'batch_questions_sha256'
        assert digest(json.dumps(part, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()) == audit[digest_field]
        for q, row in zip(part, audit['published']):
            n = q['no']; page = audit['source_pdf_page']
            assert q['id'] == q['qKey'] == row['id'] == f'ak-dr-ali-q{n:03}'
            assert q['a'] == row['printed_key'] == ord(KEYS[n]) - ord('a') + 1
            assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
            assert len(q['o']) == len(q['optionImages']) == 4 and all(q['o'])
            assert q['img'] == [] and q['optionImages'] == [[], [], [], []]
            assert q['c'] == 'Animal Kingdom' and q['source'] == 'dr-ali' and q['section'] == 'ex1'
            reviewed_pages = {page, *map(int, audit.get('additional_pages_render_sha256', {}))}
            assert q['sourcePdf'] == bank['sourcePdf'] and q['sourcePage'] == row['pdf_page']
            assert q['sourcePage'] in reviewed_pages
            if 'pdf_pages' in row:
                assert q['sourcePages'] == row['pdf_pages']
                assert set(q['sourcePages']) <= reviewed_pages | {audit.get('continuation_page', page)}
            assert q['s'] and f'Q{n} · PDF p.{q["sourcePage"]}' in q['note']
            assert digest(q['q'].encode()) == row['stem_sha256']
            assert [digest(x.encode()) for x in q['o']] == row['ordered_choices_sha256']
    held = {2, 5, 12, 18, 23, 33, 43, 46, 55, 59, 60, 62, 63, 66, 67, 69, 75, 82, 83, 87, 88, 91, 92, 96, 97, 101, 102, 104, 108, 109, 115, 116, 123, 132, 142, 143, 147, 156, 159, 161, 173, 177, 183, 184, 189, 195, 197, 199, 210, 211, 212, 216, 217, 219, 224, 228, 240, 251, 253, 254, 260, 261, 262, 263, 264, 268, 272}
    assert [{int(n) for n in a['new_numbered_holds']} for a in audits] == [{2}, {12, 18}, {23}, {33}, set(), {55, 59, 62}, {69}, {75, 82, 87, 88}, {91, 97, 101}, {102, 108, 109, 115, 116}, set(), {132}, {142}, {159}, set(), {183, 184}, {189, 195, 197, 199}, {210}, {219, 224, 228}, set(), {251}, {268}]
    assert [{int(n) for n in a['previously_held_in_span']} for a in audits] == [{5}, {16}, set(), set(), {43, 46}, {57, 60, 63}, {66, 67, 68}, {76, 81, 83}, {89, 90, 92, 96}, {103, 104, 110}, {118, 123}, {129}, {136, 137, 138, 139}, {143, 144, 147, 156, 161}, set(), {173, 177}, set(), {203, 208, 211, 212}, {216, 217, 218, 220, 221}, {240}, {253, 254}, {260, 261, 262, 263, 264, 272}]
    assert len(qs) == 208 and len(held) == 67
    assert {q['no'] for q in qs}.isdisjoint(held)
    assert {q['no'] for q in qs} | held == set(range(1, 276))
    assert catalog['files'].count(BANK_FILE) == 1
    assert catalog['chapterCounts']['Biology|Animal Kingdom'] == 1589
    report = (ROOT / 'BIOLOGY-DR-ALI-ANIMAL-KINGDOM-SOURCE-REVIEW.md').read_text()
    listed = {int(n) for n in re.findall(r'^\| Q(\d+) \(PDF', report, re.M)}
    assert held <= listed and len(listed) == 67
    assert listed.isdisjoint({q['no'] for q in qs})
    # Supplemental source-faithful figure releases leave the historical batch
    # digests and hold records intact. Their own audits pin the complete cards.
    for n, (page, answer, crop, batch_index) in resolved.items():
        fig_audit = json.loads((ROOT / f'review-data/biology-animal-kingdom-dr-ali-q{n}-figure-resolution.json').read_text())
        q = next(q for q in qs if q['no'] == n)
        assert fig_audit['source_sha256'] == SOURCE_SHA
        assert fig_audit['source_pdf'] == bank['sourcePdf'] and fig_audit['chapter'] == bank['chapter']
        assert fig_audit['original_hold_audit'] == AUDITS[batch_index].name
        assert fig_audit['bank_file'] == BANK_FILE and fig_audit['printed_question'] == n
        assert fig_audit['source_pdf_page'] == q['sourcePage'] == page
        assert fig_audit['printed_key_pdf_page'] == 97
        assert KEYS[n] == chr(ord('a') + answer - 1) and fig_audit['printed_key'] == q['a'] == answer
        assert q['id'] == q['qKey'] == fig_audit['id'] == f'ak-dr-ali-q{n:03}'
        assert q['acceptedCorrect'] == [answer - 1] and q['lockOrder'] is True
        assert q['sourcePages'] == [page] and q['sourcePdf'] == bank['sourcePdf']
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1'
        assert len(q['o']) == len(q['optionImages']) == 4 and all(q['o'])
        assert q['optionImages'] == [[], [], [], []]
        assert q['s'] and f'Q{n} · PDF p.{page}' in q['note']
        assert digest(q['q'].encode()) == fig_audit['stem_sha256']
        assert [digest(x.encode()) for x in q['o']] == fig_audit['ordered_choices_sha256']
        assert digest(json.dumps(q, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()) == fig_audit['question_sha256']
        fig = fig_audit['figure']
        assert fig['ref'] == f'animal-kingdom-dr-ali-ex1-q{n}.png' and q['img'] == [fig['ref']]
        assert fig['source_page'] == page and fig['source_crop_xyxy'] == list(crop)
        raw = (ROOT / 'images' / fig['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and digest(raw) == fig['sha256']
        for number, expected in [(page, fig_audit['source_page_render_sha256']),
                                 (97, fig_audit['printed_key_render_sha256'])]:
            image = RENDERS / f'pdf-page-{number:04}.jpg'
            if image.exists():
                assert digest(image.read_bytes()) == expected
    # Figure-and-table cross-page holds Q29/Q39 are resolved independently of
    # their historical audit spans, preserving the original batch digests.
    for n, pages, answer, crop, figure_sha, old_audit in (
        (29, [71,72], 2, [80,1195,1180,1530],
         'ad109ccca301ff2a55a78b9bd1cfc6453121b8ea7b6c0145f1c1f701cc983226',
         'biology-animal-kingdom-dr-ali-q19-28.json'),
        (39, [72,73], 4, [65,1110,1185,1490],
         '239e2014c46d2128eef6aaefe318fb2322aff81d2fd261d9a59413a6eb833d36',
         'biology-animal-kingdom-dr-ali-q30-38.json')):
        audit = json.loads((ROOT / f'review-data/biology-animal-kingdom-dr-ali-q{n}-figure-resolution.json').read_text())
        q = next(q for q in qs if q['no']==n)
        assert audit['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
        assert audit['source_pdf']==bank['sourcePdf'] and audit['source_sha256']==SOURCE_SHA
        assert audit['chapter']==bank['chapter']=='Animal Kingdom'
        assert audit['original_hold_audit']==old_audit and audit['bank_file']==BANK_FILE
        assert audit['printed_question']==n and audit['id']==q['id']==q['qKey']==f'ak-dr-ali-q{n:03}'
        assert q['sourcePage']==audit['source_pdf_page']==pages[0]
        assert q['sourcePages']==audit['source_pdf_pages']==pages
        assert audit['printed_key_pdf_page']==97 and audit['printed_key_render_sha256']=='7bd7d2da0e3b0a0c5a5bc6b074e128b5b7bbd71142eacd15686d7bce1ad5c84f'
        assert KEYS[n]==chr(ord('a')+answer-1) and q['a']==audit['printed_key']==answer
        assert q['acceptedCorrect']==[answer-1] and q['lockOrder'] is True
        assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==bank['sourcePdf']
        assert q['c']==bank['chapter'] and q['optionImages']==[[],[],[],[]]
        assert len(q['o'])==4 and all(q['o']) and q['s']
        assert digest(q['q'].encode())==audit['stem_sha256']
        assert [digest(o.encode()) for o in q['o']]==audit['ordered_choices_sha256']
        assert digest(json.dumps(q,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['question_sha256']
        fig=audit['figure']
        assert fig['ref']==f'animal-kingdom-dr-ali-ex1-q{n}.png' and q['img']==[fig['ref']]
        assert fig['source_page']==pages[0] and fig['source_crop_xyxy']==crop
        assert fig['sha256']==figure_sha==digest((ROOT/'images'/fig['ref']).read_bytes())
        page_sha={71:'dcf927560bbaa3eabab7ae2374e8f5320596baf84624696f1b36869803413429',
                  72:'2cc4d7fb41d01e2af7ead44ffdc1e7a12868283d9a1f9db44aa7d4279776ecdb',
                  73:'d5ded622f451d85851520cf7d329734d9bd8aec3f94c7c40a84e0f0cac431309'}
        assert audit['source_page_render_sha256']=={str(pg):page_sha[pg] for pg in pages}
        for pg in pages:
            image=RENDERS/f'pdf-page-{pg:04}.jpg'
            if image.exists():assert digest(image.read_bytes())==page_sha[pg]
        image=RENDERS/'pdf-page-0097.jpg'
        if image.exists():assert digest(image.read_bytes())==audit['printed_key_render_sha256']
    # Independent figure resolutions for the p.81-to-p.82 turn and pp.82–83.
    page_sha={81:'2b7d90b8b96081394e0be2b1d3626ac21176f41f8993cd5f55a639d5f31b0ae3',
              82:'5c3966e31c792f404275923169f66af44ab7866cf9856fb48df046134c59d928',
              83:'7095beb36a0f0fe654dff92eaccae30304ad332ba791f66aac07bd33987847f9'}
    for n, pages, answer, crop, figure_sha, batch_idx in (
        (129,[81,82],1,[150,1195,1100,1515],
         'd9a32e1a644deb46f1ffe000e85a71fd7b3cf5458abfc3e739613dfec34b6358',11),
        (136,[82],1,[130,1010,820,1265],
         'dbaa2218e38e231b52fb5b73d45a6a6170fc801d5655de94f1a103c26aacc8a9',12),
        (137,[83],1,[385,120,875,450],
         'ab00cd8af24af02e1aeea2834861c67555b319bbd9cd7dd6be688afe083e83ae',12),
        (138,[83],2,[285,535,975,925],
         '27e7c1b7d85243e45c4aad6bd9989a239406b5e7d2714257ee32e38497c7b320',12),
        (139,[83],3,[440,970,875,1240],
         '27a4e2e91757388624de31fc2142b70a2d3a616d98811c99513f07308285b44f',12)):
        audit=json.loads((ROOT/f'review-data/biology-animal-kingdom-dr-ali-q{n}-figure-resolution.json').read_text())
        q=next(q for q in qs if q['no']==n)
        assert audit['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
        assert audit['source_pdf']==bank['sourcePdf'] and audit['source_sha256']==SOURCE_SHA
        assert audit['original_hold_audit']==AUDITS[batch_idx].name and audit['bank_file']==BANK_FILE
        assert audit['chapter']==q['c']==bank['chapter'] and audit['printed_question']==n
        assert audit['id']==q['id']==q['qKey']==f'ak-dr-ali-q{n:03}'
        assert audit['source_pdf_page']==q['sourcePage']==pages[0]
        assert audit['source_pdf_pages']==q['sourcePages']==pages
        assert audit['source_page_render_sha256']=={str(pg):page_sha[pg] for pg in pages}
        assert audit['printed_key_pdf_page']==97
        assert audit['printed_key_render_sha256']=='7bd7d2da0e3b0a0c5a5bc6b074e128b5b7bbd71142eacd15686d7bce1ad5c84f'
        assert KEYS[n]==chr(ord('a')+answer-1) and q['a']==audit['printed_key']==answer
        assert q['acceptedCorrect']==[answer-1] and q['lockOrder'] is True
        assert q['sourcePdf']==bank['sourcePdf'] and q['source']=='dr-ali' and q['section']=='ex1'
        assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and all(q['o']) and q['s']
        assert digest(q['q'].encode())==audit['stem_sha256']
        assert [digest(o.encode()) for o in q['o']]==audit['ordered_choices_sha256']
        assert digest(json.dumps(q,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['question_sha256']
        fig=audit['figure']
        assert fig['ref']==f'animal-kingdom-dr-ali-ex1-q{n}.png' and q['img']==[fig['ref']]
        assert fig['source_page']==pages[0] and fig['source_crop_xyxy']==crop
        raw=(ROOT/'images'/fig['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and fig['sha256']==figure_sha==digest(raw)
        for pg in pages:
            image=RENDERS/f'pdf-page-{pg:04}.jpg'
            if image.exists():assert digest(image.read_bytes())==page_sha[pg]
    # Classification flowchart and later source-diagram resolutions.
    page_sha={84:'cb77b17e2c59143857f065a97bd63743521bb19fd08b510959b4361acb65c430',
              89:'a6fac755eabae0a4b1534541aeb56ac76fa605f94d55eac37add911df71bf0ed',
              90:'64eb4f050e9727a136d654b576cd22a1cc3884b330582f52ce7de63759051371',
              91:'0ae3169c33957153e07b2ae20e68e27b503750506df5bfad39e7a842295fdf1e',
              92:'25ed680875d4b54ae8127b41dd0cfa2b1c0bc921766720511fe41b3f42ec2590'}
    for n,pages,answer,crop,figure_sha,batch_idx in (
        (144,[84],1,[45,505,1155,1115],
         'c8f91265cb347f2d4d100eabdc5ceaf31b7a6e52a0e973c7d38328d7864921e9',13),
        (203,[89],1,[440,380,825,575],
         '8c14d8de5b9192b197b76bff2ddd51f9581768c927468331e724f090aae041e8',17),
        (208,[89,90],4,[480,1310,815,1480],
         'fd40877b1fe5784953d29cc2ff80b2bace1786851483f4c2618e5fe3242c7f18',17),
        (218,[91],3,[450,700,780,845],
         '0f5408ff2931ae2b00d55dc55afc054ec3deb0f3823b84644d439ad80d08dba1',18),
        (220,[91,92],1,[130,1188,1010,1433],
         '15853f8c32d662752706d0b66fc7ce2dae5c3ba11759286cc73d521aff204056',18),
        (221,[92],4,[530,180,770,450],
         '0268babd7029710d298bb72648559b0ffc37327a1b600b555097c6b7fb1456f2',18)):
        audit=json.loads((ROOT/f'review-data/biology-animal-kingdom-dr-ali-q{n}-figure-resolution.json').read_text())
        q=next(q for q in qs if q['no']==n)
        assert audit['status']=='LOCAL FIGURE-HOLD RESOLUTION / PRODUCTION UNVERIFIED'
        assert audit['source_pdf']==bank['sourcePdf'] and audit['source_sha256']==SOURCE_SHA
        assert audit['original_hold_audit']==AUDITS[batch_idx].name and audit['bank_file']==BANK_FILE
        assert audit['chapter']==q['c']==bank['chapter'] and audit['printed_question']==n
        assert audit['id']==q['id']==q['qKey']==f'ak-dr-ali-q{n:03}'
        assert audit['source_pdf_page']==q['sourcePage']==pages[0]
        assert audit['source_pdf_pages']==q['sourcePages']==pages
        assert audit['source_page_render_sha256']=={str(pg):page_sha[pg] for pg in pages}
        assert audit['printed_key_pdf_page']==97
        assert audit['printed_key_render_sha256']=='7bd7d2da0e3b0a0c5a5bc6b074e128b5b7bbd71142eacd15686d7bce1ad5c84f'
        assert KEYS[n]==chr(ord('a')+answer-1) and q['a']==audit['printed_key']==answer
        assert q['acceptedCorrect']==[answer-1] and q['lockOrder'] is True
        assert q['sourcePdf']==bank['sourcePdf'] and q['source']=='dr-ali' and q['section']=='ex1'
        assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and all(q['o']) and q['s']
        assert digest(q['q'].encode())==audit['stem_sha256']
        assert [digest(o.encode()) for o in q['o']]==audit['ordered_choices_sha256']
        assert digest(json.dumps(q,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['question_sha256']
        fig=audit['figure']
        assert fig['ref']==f'animal-kingdom-dr-ali-ex1-q{n}.png' and q['img']==[fig['ref']]
        assert fig['source_page']==pages[0] and fig['source_crop_xyxy']==crop
        raw=(ROOT/'images'/fig['ref']).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and fig['sha256']==figure_sha==digest(raw)
        for pg in pages:
            image=RENDERS/f'pdf-page-{pg:04}.jpg'
            if image.exists():assert digest(image.read_bytes())==page_sha[pg]
    hold_recheck=json.loads((ROOT/'review-data/biology-animal-kingdom-dr-ali-q264-hold-recheck.json').read_text())
    assert hold_recheck['source_sha256']==SOURCE_SHA and hold_recheck['source_pdf']==bank['sourcePdf']
    assert hold_recheck['printed_question']==264 and hold_recheck['status']=='HOLD / NOT SCORED'
    assert hold_recheck['source_pdf_page']==95 and hold_recheck['source_page_render_sha256']=='2fbec8ab39a4e39a915a8eb2c0ffcc5d1e7858c242bbce1eb9d7b919d51999dd'
    assert hold_recheck['printed_key_pdf_page']==97 and hold_recheck['printed_key_render_sha256']=='7bd7d2da0e3b0a0c5a5bc6b074e128b5b7bbd71142eacd15686d7bce1ad5c84f'
    assert hold_recheck['printed_key']=='a'==KEYS[264] and hold_recheck['competing_source_option']=='d'
    assert 264 in held and all(q['no']!=264 for q in qs)
    assert 'scorpion' in hold_recheck['reason'].lower() and 'operculum' in hold_recheck['reason'].lower()
    image=RENDERS/'pdf-page-0095.jpg'
    if image.exists():assert digest(image.read_bytes())==hold_recheck['source_page_render_sha256']
    for audit in audits:
        page = audit['source_pdf_page']
        images = [(page, audit['source_page_render_sha256']),
                  (97, audit['printed_key_render_sha256'])]
        if 'continuation_page_render_sha256' in audit:
            images.append((audit['continuation_page'], audit['continuation_page_render_sha256']))
        if 'preceding_page_render_sha256' in audit:
            images.append((audit['preceding_page'], audit['preceding_page_render_sha256']))
        for number, expected in audit.get('additional_pages_render_sha256', {}).items():
            images.append((int(number), expected))
        for number, expected in images:
            image = RENDERS / f'pdf-page-{number:04}.jpg'
            if image.exists():
                assert digest(image.read_bytes()) == expected
    key_draft = RENDERS / 'printed-key-draft.json'
    if key_draft.exists():
        draft = json.loads(key_draft.read_text())
        assert draft['source_sha256'] == SOURCE_SHA
        assert all(draft['answers'][str(n)] == letter for n, letter in KEYS.items())
    print('PASS Dr. Ali Animal Kingdom: 208 exact-order cards (including 23 source-cropped figures) + 67 numbered chapter holds = 275 source cells; held cells unapproved')


if __name__ == '__main__':
    main()
