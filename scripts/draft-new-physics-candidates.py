#!/usr/bin/env python3
"""Create ignored, explicitly UNREVIEWED Physics source-code review queue.

The output is not Practice-bank schema. Parsed choices may include figure text or
miss continuations; no key, topic, question or image is approved by this tool.
"""
import json
import re
from collections import Counter
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT/'.cache/new-physics-review/candidates.json'
CODE = re.compile(r'(?m)^\s*([A-Z]{2,4}\d{3,5})\s*$')
NUMBER = re.compile(r'(?m)^\s*(\d{1,3})\.[ \t]*(?=\n|[A-Z])')
OPTION = re.compile(r'(?m)^\s*\(([1-4])\)[ \t]*')


def options(raw):
    hits = list(OPTION.finditer(raw))
    for i in range(len(hits)-3):
        group = hits[i:i+4]
        if [hit[1] for hit in group] == ['1','2','3','4']:
            stem = ' '.join(raw[:group[0].start()].split())
            choices = [' '.join(raw[group[j].end():group[j+1].start() if j<3 else len(raw)].split())
                       for j in range(4)]
            if stem and all(choices): return stem,choices
    return None,None


def main():
    intake = json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())
    all_rows = []
    summary = []
    for src in intake['sources']:
        doc = pymupdf.open(ROOT/'source-pdfs'/src['source_pdf'])
        for sec in src['sections']:
            fragments=[]; current=[]; first_page=None
            for pg in sec['question_pages']:
                text=doc[pg-1].get_text().split('ANSWER KEY')[0]
                # Modern Physics III Exercise I prints the grid without a heading.
                text=re.split(r'(?m)^\s*Que\.\s*$',text)[0]
                codes=list(CODE.finditer(text))
                last=0
                for match in codes:
                    if first_page is None: first_page=pg
                    current.append(text[last:match.start()])
                    fragments.append((first_page,pg,match[1],''.join(current)))
                    current=[];first_page=None;last=match.end()
                current.append(text[last:])
                if first_page is None: first_page=pg
            matched=len(fragments)==sec['candidate_key_cells']
            for idx,(start,end,code,raw) in enumerate(fragments,1):
                numbers=[int(n) for n in NUMBER.findall(raw)]
                stem,choices=options(raw)
                flags=[]
                if not matched: flags.append('publisher_code_count_mismatch_section_unaligned')
                if matched and idx not in numbers: flags.append('printed_number_not_found_in_code_fragment')
                if not choices: flags.append('four_text_choices_not_parseable')
                if re.search(r'\b(?:figure|diagram|graph|shown|table|column|match)\b',raw,re.I):
                    flags.append('visual_layout_to_inspect')
                if any('\uf800'<=c<='\uf8ff' for c in raw): flags.append('symbol_font_to_inspect')
                all_rows.append({'source_pdf':src['source_pdf'],'source_sha256':src['sha256'],
                                 'exercise':sec['exercise'],'publisher_code_candidate':code,
                                 'fragment_index':idx,'printed_number_candidate':idx if matched else None,
                                 'number_markers_in_fragment':numbers,'first_pdf_page':start,'code_pdf_page':end,
                                 'raw_text_layer_candidate':raw.strip(), 'stem_draft':stem,'choices_draft':choices,
                                 'key_text_layer_candidate':sec['text_layer_key_candidate'][idx-1] if matched else None,
                                 'chapter_intent_not_final':src['chapter_intent_not_final'],
                                 'flags':flags,'status':'needs_rendered_source_review',
                                 'ordered_choices_compared_to_print':False,
                                 'printed_key_independently_read':False,
                                 'figure_placement_reviewed':False,
                                 'question_content_routed':False,'published':False})
            summary.append({'source_pdf':src['source_pdf'],'exercise':sec['exercise'],
                            'publisher_code_fragments':len(fragments),'candidate_key_cells':sec['candidate_key_cells'],
                            'aligned_by_count_only':matched})
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_text(json.dumps({'status':'DRAFT ONLY — no source-reviewed or published questions',
                                  'sections':summary,'rows':all_rows},ensure_ascii=False,indent=2)+'\n')
    flags=Counter(f for row in all_rows for f in row['flags'])
    print(f'DRAFT ONLY: {len(all_rows)} code fragments; {sum(x["choices_draft"] is not None for x in all_rows)} with four text-choice candidates')
    print('Section alignment exceptions:', [s for s in summary if not s['aligned_by_count_only']])
    print('Flags:',dict(flags))
    print('ZERO printed keys / figure placements / chapter routes approved; ZERO banks created')


if __name__=='__main__': main()
