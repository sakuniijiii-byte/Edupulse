#!/usr/bin/env python3
"""Pin Chapter 16's source-render/key provenance, cards, figures and numbered holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
name = 'biology-environmental-issues-dr-ali-ex1.json'
source = 'DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
bank = json.loads((R / 'data' / name).read_text())
assert bank['subject'] == 'Biology' and bank['chapter'] == 'Environmental Issues'
assert bank['sourceId'] == 'dr-ali' and bank['sourcePdf'] == source
assert bank['exerciseLabel'] == 'Volume 2 · Chapter 16 · source-reviewed (Q1–Q131; 56 holds excluded)'
qs = bank['questions']
assert len(qs) == 75
batches = [
    ((1, 21), 'cbbaacdbababaabcaaccc', [332, 333], 13, 8,
     '58a0532083f03a044c31be689b037f0e0f9d7cdce8292a710fe925b59a9a9987',
     '864c407b741a1e3e5088bd87715d162ea210e355c59093761761ff752b3e8e11'),
    ((22, 46), 'abcdaaaddcacbbdcadbcbcdda', [334, 335], 17, 8,
     'f04aaca5a2ef40f5a22f87c75860e9024036a6dd6e51a4d5a17c37c81bbe1f8f',
     'd62b48072df0f705a3af6416b25587d36e852568b08a51bcead6d32703621331'),
    ((47, 61), 'cabdaaaaccababd', [335, 336, 337], 11, 4,
     '2c5ac5c77c57fba52c004591a4eead72020bc9e4c79b74fd6110bc53f07c56ef',
     '89ea7fd55d1884ab7dec55f20d6bd8a355dffeac44f9d6ed8cb9f14389c20e13'),
    ((62, 100), 'acbdadcdbbbdacdaddddadbdccdbacaacacdccd', list(range(337, 343)), 14, 25,
     '6840b9e68f877c07896ccd23c590a0a5765d115de54b56cc21cd547d17251131',
     '705aea2a897b69527e7b863b882cd8297714003312d9a523d3b458e514af0ab2'),
    ((101, 131), 'acddccbdabdcdaaddbbcbdbcddabdac', [342, 343, 344, 345], 20, 11,
     'ee1f6b16871ea273e30f30de5f1ec5a35be3e81e23129be301bac40d76f93462',
     '77436072d2a63f1ddece264f4ef55801f25b886ecb7d9a560057ba95d9e3edfe'),
]
# Keys are copied from the p.345 printed answer grid, including those for held cells.
assert [len(keys) for _, keys, *_ in batches] == [21, 25, 15, 39, 31]
page_hashes = {
    '337': '670b370287fd0bbbe0943acccfd5c16969ac8470f01add81c2c60a3de5cb9d0d',
    '338': 'fbc6dbd0d28ca0ca47ec4a18282f9f3b085f8fcb3af853ce753b01640c8799b4',
    '339': '54c0404034f74514c2d86aa15a37fde945cba9e67cb879fda3c654d09c21edef',
    '340': 'e5e64616a6c21bfa4c90b2df4cb076ea1ee170c3651707e9c7d49de6e7ac882b',
    '341': '4757462e2a0c5a9c19a34b841cbcc87b7e88ef7a5ce8a9abb8f465e739b35f81',
    '342': '62d295450a1129e3f24f74af66fe57457074fed78a0d2ced73152b57923b0024',
    '343': 'e162480632ae9e135a5c0b9a7f1a1534998bd1a18d10e7d529a59b5b44c5a577',
    '344': '860027359ef28f4c6563f21396d701c3a0ff1ece2e332e58215cac394c9c962a',
    '345': '1b8f2ed134a80998487e6bcf9773593a2fb5715099679dda83a248c390203dbb',
}
all_holds = set()
all_figures = {}
for (start, end), keys, pages, approved_count, hold_count, digest, holds_digest in batches:
    path = R / f'review-data/biology-environmental-issues-dr-ali-v2-q{start}-{end}.json'
    ledger = json.loads(path.read_text())
    assert ledger['status'] == ('PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED' if start < 62 else 'SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED')
    assert ledger['chapter'] == bank['chapter'] and ledger['bank_file'] == name
    assert ledger['source_pdf'] == source and ledger['source_question_span'] == [start, end]
    assert ledger['source_sha256'] == '2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
    assert ledger['source_render_manifest_git_blob_sha'] == '7aea6b80e09ff6397110d9b54878bdf71a3781a3'
    assert ledger['printed_key_pdf_page'] == 345
    assert ledger['printed_key_render_sha256'] == '1b8f2ed134a80998487e6bcf9773593a2fb5715099679dda83a248c390203dbb'
    assert ledger['source_pdf_pages'] == pages and set(ledger['source_page_render_sha256']) == set(map(str, pages))
    for page in pages:
        if page >= 337: assert ledger['source_page_render_sha256'][str(page)] == page_hashes[str(page)]
    assert ledger['verified_printed_keys'] == dict(zip(map(str, range(start, end+1)), keys))
    holds = ledger['numbered_holds']
    assert len(holds) == hold_count and all(holds.values())
    assert sha(canon(holds)) == holds_digest
    held = {int(n) for n in holds}
    assert all(start <= n <= end for n in held) and not all_holds.intersection(held)
    all_holds.update(held)
    cards = [q for q in qs if start <= q['no'] <= end]
    assert len(cards) == approved_count and ledger['batch_questions_sha256'] == digest == sha(canon(cards))
    assert set(range(start, end+1)) == held | {q['no'] for q in cards}
    assert [row['printed_question'] for row in ledger['published']] == [q['no'] for q in cards]
    for q, row in zip(cards, ledger['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'environmental-issues-dr-ali-v2-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(keys[n-start])-96 and q['acceptedCorrect'] == [q['a']-1]
        assert q['sourcePage'] == row['pdf_page'] and q['sourcePages'] == row['pdf_pages']
        assert set(q['sourcePages']).issubset(pages) and q['sourcePage'] in q['sourcePages']
        assert q['source'] == 'dr-ali' and q['section'] == 'ex1' and q['sourcePdf'] == source
        assert q['c'] == q['topic'] == bank['chapter'] and q['lockOrder'] is True
        assert q['img'] == row['figure_refs'] and q['optionImages'] == [[], [], [], []]
        assert q['q'] and q['s'] and len(q['o']) == 4 and all(q['o'])
        assert sha(q['q'].encode()) == row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']] == row['ordered_choices_sha256']
        for ref in q['img']: assert ref in ledger['figures']
    for page, page_digest in ledger['source_page_render_sha256'].items():
        render = R / f'source-pdfs/dr-ali-review/volume-2-review-331-345/pdf-page-{int(page):04}.jpg'
        if render.exists(): assert sha(render.read_bytes()) == page_digest
    keyrender = R / 'source-pdfs/dr-ali-review/volume-2-review-331-345/pdf-page-0345.jpg'
    if keyrender.exists(): assert sha(keyrender.read_bytes()) == ledger['printed_key_render_sha256']
    for ref, figure_digest in ledger['figures'].items():
        blob = (R / 'images' / ref).read_bytes()
        assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob) == figure_digest
        assert ref not in all_figures
        all_figures[ref] = figure_digest
assert [q['no'] for q in qs] == [n for n in range(1, 132) if n not in all_holds]
assert len(all_holds) == 56 and len(all_figures) == 3
idx = json.loads((R / 'data/practice-bank-index.json').read_text())
assert idx['files'].count(name) == 1 and idx['chapterCounts']['Biology|Environmental Issues'] == 115
print('PASS Dr. Ali Environmental Issues Q1–Q131: 75 cards, 56 numbered holds, three source figures and p.345 key')
