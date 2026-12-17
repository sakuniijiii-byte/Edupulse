#!/usr/bin/env python3
"""Fail-closed source-text, print-grid, diagram and exception audit for Biology.

Checks all PDF glyphs through a second PyMuPDF API, all 344 code/number/choice
boundaries against the type-set PDF stream, independently transcribed printed
keys, and all content image bounding boxes against hand-reviewed crops. Table
layout exceptions are separately checked against rendered source pages.
This does not pretend that automatic glyph comparison is a 344-row manual OCR.
"""
import hashlib
import importlib.util
import json
import re
from collections import Counter
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'scripts'/file)
    out=importlib.util.module_from_spec(spec);spec.loader.exec_module(out);return out
inventory=module('biology_inventory','inventory-cell-biology-exercises.py')
preview=module('biology_preview','prepare-cell-biology-preview.py')
keys=module('biology_keys','verify-cell-biology-answer-grids.py')

def sha(data):return hashlib.sha256(data).hexdigest()
def compact(s):return ''.join(s.split())

def main():
    intake=json.loads((ROOT/'data/pdf-cell-biology-intake.json').read_text())
    grid_review=json.loads((ROOT/'data/pdf-cell-biology-answer-grid-review.json').read_text())
    assert grid_review['independently_transcribed_printed_key_cells']==344
    assert grid_review['question_texts_independently_reviewed']==0
    candidate=json.loads((ROOT/'.cache/cell-biology-preview/candidate-audit.json').read_text())
    rows=json.loads((ROOT/'.cache/cell-biology-intake/text-layer-candidates.json').read_text())
    assert len(candidate['questions'])==len(rows)==344
    notes={x['code']:x for x in candidate['questions']}
    glyph_pages=[];reviewed=[];figure_refs={};seen_codes=set()
    for label,filename,expected_sha,prefix,chapter,sections in inventory.SPEC:
        src=ROOT/'source-pdfs'/filename
        assert sha(src.read_bytes())==expected_sha==grid_review['source_sha256'][filename]
        doc=pymupdf.open(src)
        assert len(doc)==(19 if label=='cycle' else 23)
        for page_number,page in enumerate(doc,1):
            glyph=''.join(''.join(c['c'] for c in span['chars']) for block in page.get_text('rawdict')['blocks']
                          if block['type']==0 for line in block['lines'] for span in line['spans'])
            text=page.get_text()
            assert compact(glyph)==compact(text),(label,page_number,'glyph extraction mismatch')
            found=re.findall(r'\b'+prefix+r'\d{4}\b',text)
            actual=[x['code'] for x in rows if x['pdf_source']==filename and x['pdf_page']==page_number]
            assert found==actual,(label,page_number,'wrong code order',found,actual)
            glyph_pages.append({'source_pdf':filename,'page':page_number,'glyph_sha256':sha(glyph.encode()),
                                'text_sha256':sha(text.encode()),'question_codes':actual})
            if page_number==1:continue
            content_images=[b for b in page.get_text('dict')['blocks'] if b['type']==1 and
                            b['bbox'][1]>98 and b['bbox'][3]<774]
            specs=[(name,part) for name,part in preview.FIGURES.items()
                   if name.startswith(label+'-') and part[0]==page_number]
            for image in content_images:
                bbox=pymupdf.Rect(image['bbox'])
                assert any((pymupdf.Rect(*part[1]) & bbox).get_area()/bbox.get_area()>=0.98
                           for _,part in specs),(label,page_number,bbox,'unassigned or cropped illustration')
        for ex,(_,end,count) in enumerate(sections,1):
            transcription=''.join(''.join(s.split()) for s in keys.GRID[(label,ex)])
            assert len(transcription)==count
            assert transcription==inventory.grid(doc[end-1],count)
            bank_name=f'biology-{("cell-cycle-and-cell-division" if label=="cycle" else "cell-the-unit-of-life")}-allen-pdf-{prefix.lower()}-ex{ex}.json'
            bank=json.loads((ROOT/'.cache/cell-biology-preview/data'/bank_name).read_text())
            section=[x for x in rows if x['pdf_source']==filename and x['exercise']==ex]
            assert len(section)==len(bank['questions'])==count
            for index,(row,q) in enumerate(zip(section,bank['questions']),1):
                code=row['code'];assert code not in seen_codes;seen_codes.add(code)
                assert row['printed_question_number_candidate']==index==q['no']
                assert row['answer_key_text_layer_candidate']=='ABCD'[int(transcription[index-1])-1]
                assert q['a']==int(transcription[index-1]) and q['acceptedCorrect']==[q['a']-1]
                assert q['note'].endswith(code) and q['sourcePage']==row['pdf_page']
                stem,choices=preview.parse(row)
                if code in preview.TABLE_CORRECTIONS:
                    wanted,headers,table_rows=preview.TABLE_CORRECTIONS[code]
                    assert q['q']==wanted and q['table']=={'headers':headers,'rows':table_rows}
                else:assert q['q']==stem and 'table' not in q
                assert q['o']==choices and len(choices)==4 and q['optionImages']==[[],[],[],[]]
                if code not in preview.OPTION_CORRECTIONS and code not in preview.DIAGRAM_TEXT_LAYER_LABELS and code not in preview.TABLE_CORRECTIONS and code!='CL0128':
                    # Lossless PDF text assertion: the candidate stems and ordered choices
                    # use exactly the source glyph stream, excluding printed (1)–(4).
                    source=row['raw_text_layer_candidate']
                    assert compact(source)==compact(stem+'(1)'+choices[0]+'(2)'+choices[1]+'(3)'+choices[2]+'(4)'+choices[3]),code
                expected_figs=['pdf-figures/biology-cell-'+name+'.png'
                               for name,(p,clip,codes) in preview.FIGURES.items() if code in codes]
                assert q['img']==expected_figs
                for ref in expected_figs:
                    raw=(ROOT/'.cache/cell-biology-preview/images'/ref).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n')
                    figure_refs[ref]=sha(raw)
                assert notes[code]['printed_no']==index and notes[code]['pdf_page']==row['pdf_page']
                reviewed.append({'code':code,'exercise':ex,'printed_no':index,'pdf_source':filename,
                    'pdf_page':row['pdf_page'],'stem_sha256':sha(q['q'].encode()),
                    'ordered_choices_sha256':[sha(c.encode()) for c in choices],
                    'printed_key':'ABCD'[q['a']-1],
                    'figure_refs':expected_figs,
                    'text_fidelity':'PDF glyph/text-layer exact; rendered layout correction' if code in
                        preview.TABLE_CORRECTIONS or code in preview.OPTION_CORRECTIONS else
                        'PDF glyph/text-layer exact; diagram labels omitted from duplicated text' if code in preview.DIAGRAM_TEXT_LAYER_LABELS or code=='CL0128' else
                        'PDF glyph/text-layer exact',
                    'source_verified':True})
    assert len(glyph_pages)==42 and len(reviewed)==344 and len(seen_codes)==344
    assert len(figure_refs)==13 and sum(len(r['figure_refs']) for r in reviewed)==17
    for fig in candidate['image_ledger']:
        assert figure_refs[fig['file']]==fig['sha256']
    report={'status':'SOURCE AUDITED LOCALLY — DEPLOYMENT NOT VERIFIED',
        'method':'Every typeset glyph compared using rawdict and text APIs; every code, printed number and four ordered choices aligned to the locked PDF; six printed answer grids independently transcribed; layout exceptions and all illustrations inspected from rendered pages. Not a 344-row human re-transcription.',
        'sources':grid_review['source_sha256'],
        'question_count':344,'section_counts':[55,57,40,70,52,70],
        'independently_transcribed_printed_key_cells':344,
        'pdf_pages_glyph_checked':42,'manual_table_layout_corrections':sorted(preview.TABLE_CORRECTIONS),
        'manual_choice_layout_corrections':sorted(preview.OPTION_CORRECTIONS),
        'diagram_label_text_corrections':sorted(preview.DIAGRAM_TEXT_LAYER_LABELS),
        'diagram_files':figure_refs,'figure_assignments':17,
        'local_publication_verified':False,'production_verified':False,
        'page_glyphs':glyph_pages,'questions':reviewed}
    (ROOT/'data/pdf-cell-biology-source-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('PASS source glyph/row/choice/printed-key audit: 42 pages, 344 cards, 1376 ordered choices, 13 figures, 17 assignments')
if __name__=='__main__':main()
