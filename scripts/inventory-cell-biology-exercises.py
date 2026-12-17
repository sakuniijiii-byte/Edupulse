#!/usr/bin/env python3
"""Source-hashed intake for two Biology exercise PDFs; do not publish candidates.

A code is the publisher's identity, while the exercise-local printed number is
used to align the three separate printed answer grids. Text-layer extraction
is not independent print review: diagrams, typography, options, keys and page
breaks require visual verification before either chapter can be published.
"""
import hashlib
import json
import re
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs'
DATA=ROOT/'data'
SCRATCH=ROOT/'.cache/cell-biology-intake'
SPEC=(
  ('cycle','Cell Cycle And Cell Division - Exercise (2).pdf','cc72e44263a696c510c18b257d260c17a11148bf1af7a0a41c6abf68a8998c9d',
   'CD','Cell Cycle and Cell Division',((2,6,55),(7,14,57),(15,19,40))),
  ('unit','Cell_ The Unit Of Life - Exercise (1).pdf','5df2efda8746be40bb54a7bd077f27697a4f0e24a46a96cdc939b7ef413f77e6',
   'CL','Cell: The Unit of Life',((2,7,70),(8,14,52),(15,23,70))),
)
EX_NAMES=('Conceptual Questions','Previous Year Questions','NCERT-based and Analytical Questions')

def grid(page,count):
    """Text-layer candidate, NEVER a substitute for reading the printed grid."""
    text=page.get_text().split('ANSWER KEY')[-1].split('$//')[0]
    tokens=re.findall(r'(?:Que\.|Ans\.)|\b\d+\b',text)
    values={};i=0
    while i<len(tokens):
        assert tokens[i]=='Que.',(count,'key-table token',tokens[i]);i+=1
        ns=[]
        while i<len(tokens) and tokens[i]!='Ans.':
            ns.append(int(tokens[i]));i+=1
        assert i<len(tokens) and tokens[i]=='Ans.';i+=1
        ds=[]
        while i<len(tokens) and tokens[i]!='Que.':
            ds.append(int(tokens[i]));i+=1
        assert len(ns)==len(ds) and all(1<=d<=4 for d in ds),(count,ns,ds)
        for n,d in zip(ns,ds):
            assert n not in values and 1<=n<=count;values[n]=d
    assert set(values)==set(range(1,count+1)),(count,sorted(set(range(1,count+1))-set(values)))
    return ''.join(str(values[i]) for i in range(1,count+1))

def spans(doc,prefix,start,end,exercise,count):
    records=[]
    code_pattern=re.compile(r'(?m)^'+prefix+r'(\d{4})\s*$')
    number_pattern=re.compile(r'(?m)^\s*(\d{1,2})\.[ \t]*(?:\n|(?=[A-Z]))')
    for page_no in range(start,end+1):
        text=doc[page_no-1].get_text()
        if 'ANSWER KEY' in text:text=text.split('ANSWER KEY')[0]
        hits=list(code_pattern.finditer(text));cursor=0
        for match in hits:
            segment=text[cursor:match.start()]
            numbers=list(number_pattern.finditer(segment))
            # A code is printed after its question; the last standalone
            # n. before it marks that question, not an answer option (n).
            number=int(numbers[-1][1]) if numbers else None
            raw=segment[numbers[-1].end():].strip() if numbers else segment.strip()
            records.append({'code':prefix+match[1],'exercise':exercise,
              'printed_question_number_candidate':number,'pdf_page':page_no,
              'raw_text_layer_candidate':raw,
              'stem_and_four_choices_compared_to_print':False,
              'printed_key_cell_independently_read':False,
              'figure_placement_reviewed':False,'status':'needs_source_review'})
            cursor=match.end()
    assert len(records)==count,(prefix,exercise,len(records),count)
    codes=[r['code'] for r in records]
    assert len(codes)==len(set(codes)),(prefix,exercise,'duplicate code')
    return records

def main():
    SCRATCH.mkdir(parents=True,exist_ok=True)
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    reports=[];candidates=[]
    for label,filename,sha,prefix,chapter,exercise_pages in SPEC:
        raw=(SOURCE/filename).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==sha
        doc=pymupdf.open(stream=raw,filetype='pdf')
        assert len(doc)==(19 if label=='cycle' else 23)
        assert catalog['chapterCounts']['Biology|'+chapter]==0,('unexpected existing publication',chapter)
        sections=[];seen=set()
        for index,(start,end,count) in enumerate(exercise_pages,1):
            keys=grid(doc[end-1],count)
            rows=spans(doc,prefix,start,end,index,count)
            assert not (seen & {r['code'] for r in rows})
            seen|={r['code'] for r in rows}
            sections.append({'exercise':f'ex{index}','label':EX_NAMES[index-1],
              'pdf_question_pages':list(range(start,end+1)),
              'key_pdf_page':end,'printed_question_count':count,
              'question_codes':[r['code'] for r in rows],
              'text_layer_answer_grid_candidate':keys,
              'independently_checked_printed_key_cells':0,
              'source_reviewed_questions':0,'published_questions':0})
            for r in rows:
                r.update({'pdf_source':filename,'source_sha256':sha,
                          'answer_key_text_layer_candidate':'ABCD'[int(keys[r['printed_question_number_candidate']-1])-1]
                          if r['printed_question_number_candidate'] in range(1,count+1) else None})
            candidates+=rows
        assert len(seen)==sum(s['printed_question_count'] for s in sections)
        reports.append({'chapter':'Biology|'+chapter,'source_pdf':filename,'source_sha256':sha,
          'pdf_pages':len(doc),'question_count':len(seen),'sections':sections,
          'independently_source_reviewed':0,'published':0})
    assert len(candidates)==344 and len({r['code'] for r in candidates})==344
    report={'status':'INTAKE ONLY — ALL 344 MCQs REQUIRE PRINT REVIEW; NOTHING PUBLISHED',
      'source_files':reports,'total_printed_exercise_questions':344,
      'independently_source_reviewed':0,'published':0,
      'public_chapter_counts':{'Biology|Cell Cycle and Cell Division':0,
                               'Biology|Cell: The Unit of Life':0},
      'candidate_file':'.cache/cell-biology-intake/text-layer-candidates.json',
      'caution':'Question codes and text-layer answer grids are candidates, not verified stems, options, figures or printed keys. Do not publish before complete page-by-page review and desktop/mobile Practice checks.'}
    (SCRATCH/'text-layer-candidates.json').write_text(json.dumps(candidates,ensure_ascii=False,indent=2)+'\n')
    (DATA/'pdf-cell-biology-intake.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('INTAKE ONLY: 344 unique codes; cycle 55+57+40=152, unit 70+52+70=192; 0 source-reviewed / 0 published')
    for r in reports:
        for s in r['sections']:
            print(r['chapter'],s['exercise'],s['printed_question_count'],
                  'codes',s['question_codes'][0],s['question_codes'][-1],
                  'parsed printed-number gaps',sum(q['printed_question_number_candidate'] is None for q in candidates
                                                    if q['pdf_source']==r['source_pdf'] and q['exercise']==int(s['exercise'][2:])))

if __name__=='__main__':main()
