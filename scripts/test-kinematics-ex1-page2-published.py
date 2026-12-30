#!/usr/bin/env python3
"""Source-locked split-chapter Kinematics Exercise I p.2 release/served-byte gate.

--staged checks the ignored overlay before the one-shot publisher runs.
--base-url checks exact bytes on a running local or public site; without it
checks the published checkout only. A passing local origin is not production.
"""
import argparse
import hashlib
import json
import struct
import urllib.request
from pathlib import Path

R = Path(__file__).resolve().parents[1]
D = R / 'data'
OUT = R / '.cache/new-physics-review/kinematics-ex1-page2-preview'
PDF = 'EXERCISE - KINEMATICS (1).pdf'
PDF_SHA = '889adb94f512b1f90725e849b2292e95be7505c5a18a5afcf04a255a2f753b93'
APPROVED_CONTENT_SHA = '7b0353e062899ebfb7442a42178e7d6907a39ea41f8fa04e9f6fad843f33b7bc'
NUMBERS = list(range(1, 12))
KEYS = [1, 3, 3, 2, 1, 1, 1, 4, 1, 1, 2]
CODES = [f'KN{n:04}' for n in range(1, 9)] + ['KN0212', 'KN0009', 'KN0010']
FILES = {
    'Motion in a Plane': 'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z00.json',
    'Motion in a Straight Line': 'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z00.json',
}
CHAPTER_NUMBERS = {'Motion in a Plane': [1, 2, 3, 7, 8, 9, 11],
                   'Motion in a Straight Line': [4, 5, 6, 10]}
FIGURES = {
    3: ('pdf-figures/physics-kinematics-ex1-q003-path.png', [122, 437, 207, 512],
        '06c82de660237ffa2d71c84622ecd2107386f3a92fcbacf2623e33bcf25a845e'),
    9: ('pdf-figures/physics-kinematics-ex1-q009-projectile.png', [335, 437, 504, 507],
        '1c52919d0ef64f42f1cddd667cf9404c201f0bf68fe560b71417ad4fa2e09e0b'),
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def served(origin, path, raw):
    with urllib.request.urlopen(origin.rstrip('/') + '/' + path, timeout=30) as response:
        assert response.status == 200 and response.read() == raw, f'Served bytes differ: {path}'


def verify(staged=False, origin=None):
    directory = OUT / 'data' if staged else D
    image_root = OUT / 'images' if staged else R / 'images'
    audit_path = OUT / 'source-audit.json' if staged else D / 'pdf-kinematics-ex1-page2-source-review.json'
    a = json.loads(audit_path.read_text())
    idx_path = directory / 'practice-bank-index.json'
    idx_raw = idx_path.read_bytes()
    idx = json.loads(idx_raw)
    assert a['source_pdf'] == PDF and a['source_sha256'] == PDF_SHA
    src = R / 'source-pdfs' / PDF
    if src.exists():
        assert sha(src.read_bytes()) == PDF_SHA
    assert a['pdf_pages_question'] == [2] and a['pdf_page_printed_key'] == 22
    assert a['printed_key_transcription'] == KEYS and a['printed_codes_in_question_order'] == CODES
    assert a['chapter_assignments'] == CHAPTER_NUMBERS
    assert a['held_source_questions'] == {'ex1': list(range(12, 208)),
                                           'ex2': list(range(1, 36)), 'ex3': list(range(1, 26))}
    assert a['all_scientific_answers_independently_verified'] and len(a['scientific_answer_checks']) == 11
    assert not a['production_verified']
    totals = [idx['chapterCounts']['Physics|' + ch] for ch in FILES]
    if staged:
        assert totals == [96, 4]
    else:
        assert totals[0] >= 96 and totals[1] >= 4  # Later reviewed pages share chapters.
    assert all(name in idx['files'] for name in FILES.values())
    rows = a['questions']
    banks = {}
    for ch, name in FILES.items():
        raw = (directory / name).read_bytes()
        bank = json.loads(raw)
        assert (bank['sourceId'], bank['subject'], bank['chapter'], bank['exercise'], bank['sourcePdf']) == (
            'allen-pdf-kinematics', 'Physics', ch, 'ex1', PDF)
        assert [q['no'] for q in bank['questions']] == CHAPTER_NUMBERS[ch]
        banks[ch] = (bank, raw)
        if origin:
            served(origin, 'data/' + name, raw)
    qs = sorted([q for bank, _ in banks.values() for q in bank['questions']], key=lambda q: q['no'])
    approved = [{k: q[k] for k in ('no', 'q', 'o', 'a', 'c', 'img')} for q in qs]
    digest = sha(json.dumps(approved, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode())
    assert digest == APPROVED_CONTENT_SHA, 'Printed stem, ordered choices, keys, chapter or diagram assignment changed'
    assert len(rows) == len(qs) == 11 and [r['printed_number'] for r in rows] == NUMBERS
    refs = []
    for n, key, code, q, row in zip(NUMBERS, KEYS, CODES, qs, rows):
        ident = f'physics-kinematics-pdf-ex1-q{n:03}'
        assert q['id'] == q['qKey'] == row['id'] == ident
        assert q['no'] == row['printed_number'] == n and q['sourcePage'] == row['pdf_page'] == 2
        assert q['a'] == row['printed_key'] == key and q['acceptedCorrect'] == [key - 1]
        assert q['sourcePdf'] == PDF and q['source'] == 'allen-pdf-kinematics' and q['section'] == 'ex1'
        assert row['publisher_code'] == code and code in q['note'] and f'Q{n} · PDF p.2' in q['note']
        assert q['c'] == row['chapter'] == next(ch for ch, ns in CHAPTER_NUMBERS.items() if n in ns)
        assert sha(q['q'].encode()) == row['stem_sha256'] and len(q['o']) == 4 and all(q['o'])
        assert [sha(x.encode()) for x in q['o']] == row['ordered_choice_sha256']
        assert q['img'] == row['stem_figures'] == ([FIGURES[n][0]] if n in FIGURES else [])
        assert q['optionImages'] == row['ordered_option_figures'] == [[], [], [], []]
        assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
        assert len(set(q['o'])) == 4
        refs.extend(q['img'])
    assert len(refs) == 2 and len(set(refs)) == 2
    assert len(a['figures']) == 2
    for fig in a['figures']:
        n = fig['printed_number']
        ref, clip, digest = FIGURES[n]
        assert fig['ref'] == ref and fig['clip_points'] == clip and fig['sha256'] == digest
        assert fig['pdf_page'] == 2 and fig['slot'] == 'stem'
        assert fig['visually_compared_with_print'] and fig['excludes_neighbouring_questions']
        raw = (image_root / ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw) == digest
        width, height = struct.unpack('>II', raw[16:24]); assert width > 250 and height > 200
        if origin:
            served(origin, 'images/' + ref, raw)
    if staged:
        assert a['status'] == 'UNPUBLISHED KINEMATICS I Q1–11 PREVIEW'
        assert all(not (D / name).exists() for name in FILES.values())
        assert all(not (R / 'images' / ref).exists() for ref in refs)
        b = json.loads((OUT / 'browser-audit.json').read_text())
        assert b['status'].startswith('UNPUBLISHED') and b['errors'] == []
        assert [(v['width'], v['height'], v['rendered'], v['decodedFigures']) for v in b['viewports']] == [
            (1280, 900, 11, 2), (390, 844, 11, 2)]
        old = json.loads((D / 'practice-bank-index.json').read_text())
        assert len(old['files']) == 224
        assert all(name not in old['files'] for name in FILES.values())
        assert old['chapterCounts']['Physics|Motion in a Plane'] == 1471
        assert old['chapterCounts']['Physics|Motion in a Straight Line'] == 1134
    else:
        assert a['local_published'] and a['status'].startswith('LOCALLY PUBLISHED KINEMATICS I Q1–11')
        manifest = json.loads((D / 'pdf-kinematics-ex1-page2-chapter-manifest.json').read_text())
        assert manifest['bank_files'] == list(FILES.values())
        assert manifest['source_review_file'] == 'data/' + audit_path.name
        assert manifest['source_sha256'] == PDF_SHA and manifest['new_questions'] == 11
        assert manifest['new_ordered_choices'] == 44 and manifest['printed_key_cells'] == 11
        assert manifest['figure_assignments'] == 2 and manifest['figure_files'] == {v[0]: v[2] for v in FIGURES.values()}
        assert manifest['chapter_counts'] == {'Physics|' + ch: count for ch, count in zip(FILES, (96, 4))}
        assert manifest['held_source_questions'] == a['held_source_questions']
        assert manifest['local_preview_passed'] and not manifest['production_verified']
        assert len(idx['files']) >= 226
    if origin:
        served(origin, 'data/practice-bank-index.json', idx_raw)
        served(origin, 'data/' + audit_path.name, audit_path.read_bytes()) if not staged else None
    print(f"PASS {'staged' if staged else 'published-local'} Kinematics I Q1–11: 11 source-locked stems, "
          f"44 ordered choices, two complete source figures, two chapters"
          + ('; served bytes match (not production verification)' if origin else ''))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--staged', action='store_true')
    p.add_argument('--base-url')
    args = p.parse_args()
    verify(staged=args.staged, origin=args.base_url)
