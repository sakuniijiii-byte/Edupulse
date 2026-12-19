#!/usr/bin/env python3
"""Fail closed on the seven page-69 Dr. Ali Animal Kingdom cards and two held cells.

The 266 later cells are NOT approved by this test. If ignored source renders are
available locally, cross-check their hashes as well as the tracked audit digest.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
AUDIT = ROOT / 'review-data/biology-animal-kingdom-dr-ali-q1-9.json'
RENDERS = ROOT / 'source-pdfs/dr-ali-review/animal-kingdom'
SOURCE_SHA = 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
BANK_FILE = 'biology-animal-kingdom-dr-ali-ex1.json'
RELEASED = [1, 3, 4, 6, 7, 8, 9]
KEYS = dict(zip(range(1, 10), 'adcabdcda'))


def digest(value):
    return hashlib.sha256(value).hexdigest()


def main():
    bank = json.loads((DATA / BANK_FILE).read_text())
    audit = json.loads(AUDIT.read_text())
    catalog = json.loads((DATA / 'practice-bank-index.json').read_text())
    assert bank['sourceId'] == 'dr-ali' and bank['chapter'] == audit['chapter'] == 'Animal Kingdom'
    assert bank['subject'] == 'Biology' and bank['exercise'] == 'ex1'
    assert bank['sourcePdf'] == audit['source_pdf'] == 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
    assert audit['source_sha256'] == SOURCE_SHA
    assert audit['source_question_span'] == [1, 9] and audit['source_pdf_page'] == 69
    assert audit['printed_key_pdf_page'] == 97
    assert audit['verified_printed_keys_q1_to_q9'] == {str(n): letter for n, letter in KEYS.items()}
    assert list(map(int, audit['new_numbered_holds'])) == [2]
    assert list(map(int, audit['previously_held_in_span'])) == [5]
    assert audit['new_numbered_holds']['2']['printed_key'] == 4
    assert set(RELEASED).isdisjoint({2, 5}) and set(RELEASED) | {2, 5} == set(range(1, 10))
    assert audit['remaining_source_questions'] == 266
    qs = bank['questions']
    assert [q['no'] for q in qs] == RELEASED == [r['printed_question'] for r in audit['published']]
    assert digest(json.dumps(qs, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()) == audit['bank_questions_sha256']
    for q, row in zip(qs, audit['published']):
        n = q['no']
        assert q['id'] == q['qKey'] == row['id'] == f'ak-dr-ali-q{n:03}'
        assert q['a'] == row['printed_key'] == ord(KEYS[n]) - ord('a') + 1
        assert q['acceptedCorrect'] == [q['a'] - 1] and q['lockOrder'] is True
        assert len(q['o']) == len(q['optionImages']) == 4 and all(q['o'])
        assert q['img'] == [] and q['optionImages'] == [[], [], [], []]
        assert q['c'] == 'Animal Kingdom' and q['source'] == 'dr-ali' and q['section'] == 'ex1'
        assert q['sourcePdf'] == bank['sourcePdf'] and q['sourcePage'] == row['pdf_page'] == 69
        assert q['s'] and f'Q{n} · PDF p.69' in q['note']
        assert digest(q['q'].encode()) == row['stem_sha256']
        assert [digest(x.encode()) for x in q['o']] == row['ordered_choices_sha256']
    assert catalog['files'].count(BANK_FILE) == 1
    assert catalog['chapterCounts']['Biology|Animal Kingdom'] >= len(qs)
    report = (ROOT / 'BIOLOGY-DR-ALI-ANIMAL-KINGDOM-SOURCE-REVIEW.md').read_text()
    listed = {int(n) for n in re.findall(r'^\| Q(\d+) \(PDF', report, re.M)}
    assert {2, 5} <= listed and len(listed) == 55
    assert listed.isdisjoint(RELEASED)
    for page, key in ((69, 'source_page_render_sha256'), (97, 'printed_key_render_sha256')):
        image = RENDERS / f'pdf-page-{page:04}.jpg'
        if image.exists():
            assert digest(image.read_bytes()) == audit[key]
    key_draft = RENDERS / 'printed-key-draft.json'
    if key_draft.exists():
        draft = json.loads(key_draft.read_text())
        assert draft['source_sha256'] == SOURCE_SHA
        assert {str(n): draft['answers'][str(n)] for n in KEYS} == audit['verified_printed_keys_q1_to_q9']
    print('PASS Dr. Ali Animal Kingdom Q1–Q9: 7 exact-order cards + 2 numbered holds; Q10–Q275 not approved')


if __name__ == '__main__':
    main()
