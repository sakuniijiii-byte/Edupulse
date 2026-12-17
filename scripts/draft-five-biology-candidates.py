#!/usr/bin/env python3
"""Make an ignored, unreviewed 945-row text-layer review queue, never live banks.

The draft is deliberately not a publication format: diagrams, tables, superscripts,
answer-grid cells and chapter routing require review against rendered print.
"""
import importlib.util
import json
import re
from collections import Counter
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / '.cache/five-biology-review'
NUMBER = re.compile(r'(?m)^\s*(\d{1,3})\.[ \t]*(?=\n|[A-Z])')
CODE = re.compile(r'(?m)^\s*([A-Z]{2,4}\d{3,5})\s*$')
OPTIONS = re.compile(r'(?m)^[ \t]*\(([1-4])\)[ \t]*')


def parse_options(text):
    hits = list(OPTIONS.finditer(text))
    for first in range(len(hits) - 3):
        if [h[1] for h in hits[first:first + 4]] == list('1234'):
            h = hits[first:first + 4]
            stem = ' '.join(text[:h[0].start()].split())
            choices = [' '.join(text[h[i].end():h[i + 1].start() if i < 3 else len(text)].split()) for i in range(4)]
            if stem and all(choices):
                return stem, choices
    return None, None


def main():
    intake = json.loads((ROOT / 'data/pdf-five-biology-intake.json').read_text())
    DEST.mkdir(parents=True, exist_ok=True)
    rows = []
    for source in intake['sources']:
        doc = pymupdf.open(ROOT / 'source-pdfs' / source['source_pdf'])
        for sec in source['sections']:
            ex = int(sec['exercise'][2:])
            section_rows = []
            for page_no in sec['question_pages']:
                text = doc[page_no - 1].get_text().split('ANSWER KEY')[0]
                hits = list(NUMBER.finditer(text))
                # A printed question can run across the page break. The top of
                # the next page, before its first numbered question, may contain
                # the preceding question's answer choices and indexing code.
                if hits and section_rows and section_rows[-1]['choices_draft'] is None:
                    prefix = text[:hits[0].start()]
                    header = re.search(r'www\.allen(?:digital)?\.in', prefix)
                    if header: prefix = prefix[header.end():]
                    prefix = re.sub(r'^\s*\[\s*\d+\s*\]\s*', '', prefix)
                    old = section_rows[-1]
                    codes = CODE.findall(prefix)
                    if codes:
                        last_code = list(CODE.finditer(prefix))[-1]
                        old['publisher_codes'] += codes
                        prefix = prefix[:last_code.start()]
                    old['raw_text_layer_candidate'] += '\n' + prefix.strip()
                    old['stem_draft'], old['choices_draft'] = parse_options(old['raw_text_layer_candidate'])
                    old['flags'].append('question_continues_onto_next_pdf_page')
                    old['continuation_pdf_page'] = page_no
                for i, h in enumerate(hits):
                    number = int(h[1]); piece = text[h.end():hits[i + 1].start() if i + 1 < len(hits) else len(text)]
                    codes = CODE.findall(piece)
                    # Publisher's code is at the end of its own question; drop it
                    # only if no content follows beyond page headings/furniture.
                    if codes:
                        code_hit = list(CODE.finditer(piece))[-1]
                        raw = piece[:code_hit.start()].strip()
                    else:
                        raw = piece.strip()
                        # On answer-key pages the last question is followed by an
                        # exercise/key heading. This cut is only a draft heuristic.
                        raw = re.split(r'(?im)^\s*(?:EXERCISE-[I]{1,3}|Exercise\s*-\s*II\b|ERERCISE-II\b|ANSWER KEY)\s*(?:\(|$)', raw)[0].strip()
                    stem, choices = parse_options(raw)
                    flags = []
                    if not stem: flags.append('four_ordered_options_not_parseable')
                    if len(codes) != 1 and 'Ecology' in source['chapter_intent']: flags.append('missing_or_multiple_publisher_codes')
                    if re.search(r'\b(?:match (?:the|following)|column|given (?:below|above)|figure|graph|diagram|pyramid)\b', raw, re.I):
                        flags.append('visual_or_structured_layout_to_inspect')
                    if any('\uf800' <= c <= '\uf8ff' for c in raw): flags.append('private_use_symbol_font_to_inspect')
                    if 'Ecology' in source['chapter_intent']: flags.append('ecology_chapter_requires_question_level_decision')
                    prefix = codes[0][:2] if codes else None
                    hint = ({'OP':'Organisms and Populations','DG':'Organisms and Populations',
                             'ES':'Ecosystem','BC':'Biodiversity and Conservation',
                             'EC':'Biodiversity and Conservation','EI':'HOLD: possible Environmental Issues'}
                            .get(prefix) if 'Ecology' in source['chapter_intent'] else None)
                    section_rows.append({'id':f"{source['source_sha256'][:12]}-ex{ex}-q{number:03}",
                        'source_pdf':source['source_pdf'],'pdf_page':page_no,'exercise':f'ex{ex}',
                        'printed_number':number,'publisher_codes':codes,
                        'ecology_routing_hint_not_reviewed':hint,
                        'ecology_final_chapter':None,
                        'answer_key_text_layer_candidate':sec['text_layer_key_candidate'][number - 1] if sec['text_layer_key_candidate'] else None,
                        'raw_text_layer_candidate':raw, 'stem_draft':stem, 'choices_draft':choices,
                        'flags':flags, 'rendered_page_compared':False,
                        'ordered_choices_compared_to_print':False,
                        'printed_key_cell_independently_read':False,
                        'figure_placement_reviewed':False,'chapter_reviewed':False,
                        'status':'needs_source_review'})
            expected = sec['printed_question_count']
            for row in section_rows:
                if row['choices_draft'] is not None and 'four_ordered_options_not_parseable' in row['flags']:
                    row['flags'].remove('four_ordered_options_not_parseable')
            assert [r['printed_number'] for r in section_rows] == list(range(1,expected + 1)),(source['source_pdf'],ex)
            rows.extend(section_rows)
    assert len(rows) == 945 and len({r['id'] for r in rows}) == 945
    (DEST / 'candidates.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    flags = Counter(f for r in rows for f in r['flags'])
    parsed = sum(r['choices_draft'] is not None for r in rows)
    print(f'DRAFT ONLY: {len(rows)} questions, {parsed} with four text-layer choice candidates, {945-parsed} unparseable')
    for k,v in sorted(flags.items()):print(f'{k}: {v}')
    print('No banks created; zero rendered source/printed key/figures reviewed')

if __name__ == '__main__': main()
