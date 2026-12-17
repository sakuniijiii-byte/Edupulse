#!/usr/bin/env python3
"""Inventory the five newly supplied Biology PDFs; never publishes text-layer candidates.

Uses exercise-local printed numbering and explicitly records uncertainty. A parsed
answer grid is NOT an independent printed-grid transcription. Source PDFs are
kept outside Git in source-pdfs/; no question bank is written by this script.
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / 'source-pdfs'
SECTIONS = (
    ('Botany  Zoology  Reproductive Health  Exercises  S.pdf', 'Reproductive Health', ((1, 4, 31), (5, 9, 33), (10, 12, 27))),
    ('EXERCISE - ECOLOGY  (2).pdf', 'Ecology (mixed; chapter routing pending)', ((2, 8, 78), (9, 25, 125), (26, 38, 115))),
    ('EXERCISE - MICROBES IN HUMAN WELFARE (1).pdf', 'Microbes in Human Welfare', ((2, 6, 46), (7, 11, 34), (12, 13, 22))),
    ('EXERCISE - ORIGIN AND EVOLUTION OF LIFE  (1).pdf', 'Evolution', ((2, 10, 100), (11, 16, 42), (17, 28, 113))),
    ('BIOMOLECULES.pdf', 'Biomolecules (Biology)', ((1, 4, 62), (5, 10, 50), (11, 17, 67))),
)
# Number at the beginning of a printed question (not a parenthesized option).
NUMBER = re.compile(r'(?m)^\s*(\d{1,3})\.[ \t]*(?=\n|[A-Z])')
CODE = re.compile(r'(?m)^\s*([A-Z]{2,4}\d{3,5})\s*$')
LABELS = ('Que.', 'Ans.')


def key_candidates(page, expected, allen_digital):
    text = page.get_text().rsplit('ANSWER KEY', 1)[-1].split('$//')[0]
    if allen_digital:
        text = text.split('TG:')[0]
        tokens = re.findall(r'\b(?:Question|Answer|\d+)\b', text)
        question, answer = 'Question', 'Answer'
    else:
        text = text.split('Hint :')[0]
        tokens = re.findall(r'Que\.|Ans\.|\b\d+\b', text)
        question, answer = LABELS
    result = {}
    i = 0
    while i < len(tokens):
        if tokens[i] != question:
            raise ValueError(f'unexpected answer-grid token {tokens[i]!r} at {i}')
        i += 1
        nums = []
        while i < len(tokens) and tokens[i] != answer:
            nums.append(int(tokens[i])); i += 1
        if i == len(tokens):
            raise ValueError('missing answer label')
        i += 1
        ans = []
        while i < len(tokens) and tokens[i] != question:
            ans.append(int(tokens[i])); i += 1
        if len(nums) != len(ans):
            raise ValueError(f'question/answer lengths differ: {len(nums)}, {len(ans)}')
        for n, a in zip(nums, ans):
            if n in result or not 1 <= n <= expected or not 1 <= a <= 4:
                raise ValueError(f'duplicate/out-of-range key cell: {n} -> {a}')
            result[n] = a
    if set(result) != set(range(1, expected + 1)):
        raise ValueError(f'key grid gaps {sorted(set(range(1, expected + 1)) - set(result))}')
    return ''.join(str(result[n]) for n in range(1, expected + 1))


def main():
    catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())['chapterCounts']
    reports = []
    for filename, chapter, sections in SECTIONS:
        path = SOURCES / filename
        raw = path.read_bytes()
        doc = pymupdf.open(stream=raw, filetype='pdf')
        section_reports = []
        for ex, (start, end, expected) in enumerate(sections, 1):
            per_page = []
            for page_no in range(start, end + 1):
                text = doc[page_no - 1].get_text().split('ANSWER KEY')[0]
                markers = [int(n) for n in NUMBER.findall(text)]
                codes = CODE.findall(text)
                per_page.append({'pdf_page': page_no, 'number_markers': markers,
                                 'publisher_codes': codes})
            nums = [n for p in per_page for n in p['number_markers']]
            codes = [c for p in per_page for c in p['publisher_codes']]
            key_error = None
            key = None
            try:
                key = key_candidates(doc[end - 1], expected, filename in (
                    'BIOMOLECULES.pdf', 'Botany  Zoology  Reproductive Health  Exercises  S.pdf'))
            except ValueError as err:
                key_error = str(err)
            section_reports.append({
                'exercise': f'ex{ex}', 'question_pages': list(range(start, end + 1)),
                'printed_key_pdf_page': end, 'printed_question_count': expected,
                'question_number_markers': len(nums),
                'numbering_contiguous_in_text_layer': nums == list(range(1, expected + 1)),
                'missing_number_markers': sorted(set(range(1, expected + 1)) - set(nums)),
                'duplicate_number_markers': sorted(n for n, c in Counter(nums).items() if c > 1),
                'publisher_code_count': len(codes), 'publisher_codes_unique_within_exercise': len(codes) == len(set(codes)),
                'publisher_code_prefix_counts': dict(sorted(Counter(c[:2] for c in codes).items())),
                'text_layer_key_candidate': key,
                'text_layer_key_parse_error': key_error,
                'independently_transcribed_printed_key_cells': 0,
                'questions_checked_against_rendered_source': 0,
                'local_browser_preview_passed': False, 'published': 0,
                'pages': per_page,
            })
        reports.append({'source_pdf': filename, 'source_sha256': hashlib.sha256(raw).hexdigest(),
                        'pdf_pages': len(doc), 'chapter_intent': chapter,
                        'question_count': sum(x['printed_question_count'] for x in section_reports),
                        'sections': section_reports})
    assert sum(r['question_count'] for r in reports) == 945
    result = {
        'status': 'INTAKE ONLY — no question banks created or published',
        'sources': reports, 'source_question_count': 945,
        'text_layer_key_candidates_are_not_independent_print_review': True,
        'ecology_routing': 'User chose split by topic and to hold Environmental Issues questions for a later decision. Publish only source-reviewed Ecology questions that clearly fit Organisms and Populations, Ecosystem, or Biodiversity and Conservation. Publisher code prefixes are triage hints, not verified chapter assignments. Do not silently place pollution/climate/energy questions in an unrelated chapter.',
        'biology_chapter_counts_before_publication': {k: v for k, v in catalog.items() if k in (
            'Biology|Reproductive Health', 'Biology|Evolution', 'Biology|Microbes in Human Welfare',
            'Biology|Biomolecules', 'Biology|Organisms and Populations', 'Biology|Ecosystem',
            'Biology|Biodiversity and Conservation')},
        'source_compared_questions': 0, 'production_verified': False,
        'remaining_gates': ['Resolve key-grid parse ambiguities by reading rendered grids',
                            'Compare every printed stem and four ordered choices to source',
                            'Assign each Ecology question by content; hold Environmental Issues for a later decision',
                            'Inspect all figure crops and slots',
                            'Preview each chapter separately at desktop and mobile',
                            'Publish only reviewed banks, then test public production domain'],
    }
    out = ROOT / 'data/pdf-five-biology-intake.json'
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    for r in reports:
        print(f"{r['chapter_intent']}: {r['pdf_pages']} pages, {r['question_count']} printed questions")
        for s in r['sections']:
            print(f"  {s['exercise']}: {s['printed_question_count']}; markers {s['question_number_markers']}, contiguous={s['numbering_contiguous_in_text_layer']}; codes={s['publisher_code_count']}; key={'parsed' if s['text_layer_key_candidate'] else s['text_layer_key_parse_error']}")
    print('Intake written; 0 source-reviewed, 0 published')


if __name__ == '__main__':
    main()
