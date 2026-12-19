#!/usr/bin/env python3
"""Guard thirteen source-reviewed Q1–Q18 cards and five held source cells.

Q19–Q275 remain unapproved. When the ignored source renders exist locally,
check their bytes against the tracked, source-reviewed audit fingerprints.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
AUDITS = [ROOT / 'review-data/biology-animal-kingdom-dr-ali-q1-9.json',
          ROOT / 'review-data/biology-animal-kingdom-dr-ali-q10-18.json']
RENDERS = ROOT / 'source-pdfs/dr-ali-review/animal-kingdom'
SOURCE_SHA = 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
BANK_FILE = 'biology-animal-kingdom-dr-ali-ex1.json'
BATCHES = ([1, 3, 4, 6, 7, 8, 9], [10, 11, 13, 14, 15, 17])
KEYS = dict(zip(range(1, 19), 'adcabdcda' + 'dbbdbdadc'))


def digest(value):
    return hashlib.sha256(value).hexdigest()


def main():
    bank = json.loads((DATA / BANK_FILE).read_text())
    audits = [json.loads(p.read_text()) for p in AUDITS]
    catalog = json.loads((DATA / 'practice-bank-index.json').read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['subject'] == 'Biology'
    assert bank['chapter'] == 'Animal Kingdom' and bank['exercise'] == 'ex1'
    assert bank['sourcePdf'] == 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
    assert list(KEYS) == list(range(1, 19))
    qs = bank['questions']
    assert [q['no'] for q in qs] == [n for batch in BATCHES for n in batch]
    for batch, audit in zip(BATCHES, audits):
        assert audit['source_sha256'] == SOURCE_SHA
        assert audit['source_pdf'] == bank['sourcePdf'] and audit['chapter'] == bank['chapter']
        assert audit['bank_file'] == BANK_FILE and audit['printed_key_pdf_page'] == 97
        lo, hi = audit['source_question_span']
        assert batch == [q['no'] for q in qs if lo <= q['no'] <= hi]
        assert batch == [r['printed_question'] for r in audit['published']]
        key_field = 'verified_printed_keys_q1_to_q9' if lo == 1 else 'verified_printed_keys_q10_to_q18'
        assert audit[key_field] == {str(n): KEYS[n] for n in range(lo, hi + 1)}
        part = [q for q in qs if q['no'] in batch]
        digest_field = 'bank_questions_sha256' if lo == 1 else 'batch_questions_sha256'
        assert digest(json.dumps(part, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()) == audit[digest_field]
        for q, row in zip(part, audit['published']):
            n = q['no']; page = audit['source_pdf_page'] if lo == 1 else 70
            assert q['id'] == q['qKey'] == row['id'] == f'ak-dr-ali-q{n:03}'
            assert q['a'] == row['printed_key'] == ord(KEYS[n]) - ord('a') + 1
            assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
            assert len(q['o']) == len(q['optionImages']) == 4 and all(q['o'])
            assert q['img'] == [] and q['optionImages'] == [[], [], [], []]
            assert q['c'] == 'Animal Kingdom' and q['source'] == 'dr-ali' and q['section'] == 'ex1'
            assert q['sourcePdf'] == bank['sourcePdf'] and q['sourcePage'] == row['pdf_page'] == page
            assert q['s'] and f'Q{n} · PDF p.{page}' in q['note']
            assert digest(q['q'].encode()) == row['stem_sha256']
            assert [digest(x.encode()) for x in q['o']] == row['ordered_choices_sha256']
    held = {2, 5, 12, 16, 18}
    assert set(map(int, audits[0]['new_numbered_holds'])) == {2}
    assert set(map(int, audits[0]['previously_held_in_span'])) == {5}
    assert set(map(int, audits[1]['new_numbered_holds'])) == {12, 18}
    assert set(map(int, audits[1]['previously_held_in_span'])) == {16}
    assert {q['no'] for q in qs}.isdisjoint(held)
    assert {q['no'] for q in qs} | held == set(range(1, 19))
    assert catalog['files'].count(BANK_FILE) == 1
    assert catalog['chapterCounts']['Biology|Animal Kingdom'] == 205
    report = (ROOT / 'BIOLOGY-DR-ALI-ANIMAL-KINGDOM-SOURCE-REVIEW.md').read_text()
    listed = {int(n) for n in re.findall(r'^\| Q(\d+) \(PDF', report, re.M)}
    assert held <= listed and len(listed) == 57
    assert listed.isdisjoint({q['no'] for q in qs})
    for audit in audits:
        page = audit['source_pdf_page'] if audit['source_question_span'][0] == 1 else 70
        images = [(page, audit['source_page_render_sha256']),
                  (97, audit['printed_key_render_sha256'])]
        if 'continuation_page_render_sha256' in audit:
            images.append((71, audit['continuation_page_render_sha256']))
        for number, expected in images:
            image = RENDERS / f'pdf-page-{number:04}.jpg'
            if image.exists():
                assert digest(image.read_bytes()) == expected
    key_draft = RENDERS / 'printed-key-draft.json'
    if key_draft.exists():
        draft = json.loads(key_draft.read_text())
        assert draft['source_sha256'] == SOURCE_SHA
        assert all(draft['answers'][str(n)] == letter for n, letter in KEYS.items())
    print('PASS Dr. Ali Animal Kingdom Q1–Q18: 13 exact-order cards + 5 numbered holds; Q19–Q275 not approved')


if __name__ == '__main__':
    main()
