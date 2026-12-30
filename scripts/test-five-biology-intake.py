#!/usr/bin/env python3
"""Guard the provisional five-PDF inventory; this is NOT source/publication QA."""
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    intake = json.loads((ROOT / 'data/pdf-five-biology-intake.json').read_text())
    candidates = json.loads((ROOT / '.cache/five-biology-review/candidates.json').read_text())
    catalog = json.loads((ROOT / 'data/practice-bank-index.json').read_text())
    assert intake['source_question_count'] == len(candidates) == 945
    assert [s['question_count'] for s in intake['sources']] == [91,318,102,255,179]
    assert all(v == 0 for v in intake['biology_chapter_counts_before_publication'].values())
    assert catalog['chapterCounts']['Biology|Microbes in Human Welfare'] in (0,102,128,176)
    assert catalog['chapterCounts']['Biology|Reproductive Health'] in (0,91,154)
    assert catalog['chapterCounts']['Biology|Evolution'] in (0,255)
    assert catalog['chapterCounts']['Biology|Biomolecules'] in (0,179)
    assert catalog['chapterCounts']['Chemistry|Biomolecules'] == 1432
    assert catalog['chapterCounts']['Biology|Organisms and Populations'] in (0,81)
    assert catalog['chapterCounts']['Biology|Ecosystem'] in (0,123)
    assert catalog['chapterCounts']['Biology|Biodiversity and Conservation'] in (0,89)
    assert all(catalog['chapterCounts'][c] == 0 for c in intake['biology_chapter_counts_before_publication']
               if c not in ('Biology|Microbes in Human Welfare', 'Biology|Reproductive Health', 'Biology|Evolution', 'Biology|Biomolecules', 'Biology|Organisms and Populations', 'Biology|Ecosystem', 'Biology|Biodiversity and Conservation'))
    assert len(set(r['id'] for r in candidates)) == 945
    assert all(r['status'] == 'needs_source_review' and r['rendered_page_compared'] is False for r in candidates)
    assert all(r['printed_key_cell_independently_read'] is False for r in candidates)
    assert all(r['figure_placement_reviewed'] is False for r in candidates)
    assert all(r['ecology_final_chapter'] is None for r in candidates)
    assert intake['source_compared_questions'] == 0 and intake['production_verified'] is False
    for source in intake['sources']:
        file = ROOT / 'source-pdfs' / source['source_pdf']
        assert file.exists(), f'Local source PDF missing: {file}'
        assert hashlib.sha256(file.read_bytes()).hexdigest() == source['source_sha256']
        assert all(len(s['text_layer_key_candidate']) == s['printed_question_count']
                   and s['numbering_contiguous_in_text_layer'] and s['text_layer_key_parse_error'] is None
                   for s in source['sections'])
        for sec in source['sections']:
            rows = [r for r in candidates if r['source_pdf'] == source['source_pdf'] and r['exercise'] == sec['exercise']]
            assert [r['printed_number'] for r in rows] == list(range(1, sec['printed_question_count'] + 1))
            assert ''.join(r['answer_key_text_layer_candidate'] for r in rows) == sec['text_layer_key_candidate']
            if 'Biomolecules' not in source['chapter_intent']:
                assert len(set(r['publisher_codes'][0] for r in rows)) == len(rows)
                assert all(len(r['publisher_codes']) == 1 for r in rows)
    ecology = [r for r in candidates if 'ECOLOGY' in r['source_pdf']]
    hints = Counter(r['ecology_routing_hint_not_reviewed'] for r in ecology)
    assert hints == {'Organisms and Populations':77, 'Ecosystem':125,
                     'Biodiversity and Conservation':87,
                     'HOLD: possible Environmental Issues':29},hints
    continuations = [(r['exercise'],r['printed_number'],r['pdf_page'],r['continuation_pdf_page'])
                     for r in candidates if r.get('continuation_pdf_page')]
    assert continuations == [('ex2',18,6,7),('ex2',24,7,8),('ex2',29,8,9)]
    unresolved = [(r['source_pdf'],r['exercise'],r['printed_number'])
                  for r in candidates if r['choices_draft'] is None]
    assert len(unresolved) == 11,unresolved
    print('PASS intake snapshot: 945 unique IDs, 15 parsed text-layer grids, 11 initial layout exceptions, 3 cross-page questions; 29 EI routing hints held; publication tracked separately')


if __name__ == '__main__': main()
