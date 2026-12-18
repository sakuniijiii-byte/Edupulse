#!/usr/bin/env python3
"""Build an explicitly UNREVIEWED 200-cell source-PDF review queue; never publish banks.

This is a speed-oriented triage artifact. Four parsed choices and a text-layer key
are NOT evidence of printed option order, scientific correctness or figure scope.
"""
from collections import Counter
from pathlib import Path
import hashlib,json,re
import pymupdf
from importlib.util import module_from_spec,spec_from_file_location

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'review-assets/new-physics-200-batch'
PDFS=('EXERCISE- WAVE OPTICS (1).pdf','EXERCISE- THERMAL PHYSICS (1).pdf')
PER_PDF=100

def sha(raw):return hashlib.sha256(raw).hexdigest()

def candidate_stem(row):
    n=row['printed_number_candidate'];raw=row['stem_draft']
    hits=list(re.finditer(r'(?<!\d)'+str(n)+r'\.\s+',raw))
    assert hits,(row['source_pdf'],n,'missing printed question marker')
    text=' '.join(raw[hits[-1].end():].split())
    assert text and not any(t in text for t in ('ANSWER KEY','Pre-Medical','EXERCISE-I (Conceptual Questions)','\uf020')),(n,text)
    return text

def main():
    intake=json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())
    idx_raw=(ROOT/'data/practice-bank-index.json').read_bytes()
    assert len(json.loads(idx_raw)['files'])==235
    spec=spec_from_file_location('physics_candidate_draft',ROOT/'scripts/draft-new-physics-candidates.py')
    parser=module_from_spec(spec);spec.loader.exec_module(parser)
    spec_keys=spec_from_file_location('physics_200_print_keys',ROOT/'scripts/new-physics-200-print-keys.py')
    grid=module_from_spec(spec_keys);spec_keys.loader.exec_module(grid)
    # Regenerate ignored parser output from attached PDFs; no source text is silently
    # promoted to a published or source-reviewed record by this operation.
    parser.main()
    drafts=json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())
    assert drafts['status'].startswith('DRAFT ONLY')
    records=[]; sources=[]
    for name in PDFS:
        src=next(s for s in intake['sources'] if s['source_pdf']==name)
        raw=(ROOT/'source-pdfs'/name).read_bytes();assert sha(raw)==src['sha256']
        doc=pymupdf.open(stream=raw,filetype='pdf')
        sec=next(x for x in src['sections'] if x['exercise']=='ex1')
        # Separate rendered-grid transcription was read from the two answer-key page images.
        # Match it to the PDF text-layer candidates; this says nothing about whether
        # the keyed alternative is scientifically correct.
        reviewed_keys=grid.PRINTED_KEYS[name]
        assert reviewed_keys==sec['text_layer_key_candidate'][:len(reviewed_keys)]
        candidates=[r for r in drafts['rows'] if r['source_pdf']==name and r['exercise']=='ex1'
                    and not r['flags'] and r['choices_draft'] is not None
                    and len(set(r['choices_draft']))==4]
        assert len(candidates)>=PER_PDF,(name,len(candidates))
        selected=candidates[:PER_PDF]
        assert len({r['printed_number_candidate'] for r in selected})==PER_PDF
        assert len({r['publisher_code_candidate'] for r in selected})==PER_PDF
        sources.append({'pdf':name,'sha256':src['sha256'],'pdf_pages':len(doc),
                        'exercise':'ex1','candidate_cells':PER_PDF,'printed_key_pdf_page':sec['printed_key_pdf_page'],
                        'question_pages':sorted({p for r in selected for p in range(r['first_pdf_page'],r['code_pdf_page']+1)})})
        for r in selected:
            n=r['printed_number_candidate'];key=r['key_text_layer_candidate'];choices=r['choices_draft']
            assert r['fragment_index']==n and isinstance(key,int) and key==sec['text_layer_key_candidate'][n-1]==reviewed_keys[n-1] and key in (1,2,3,4)
            assert len(choices)==4 and all(choices) and len(set(choices))==4
            assert r['first_pdf_page']<=r['code_pdf_page'] and r['code_pdf_page'] in sec['question_pages']
            code=r['publisher_code_candidate']
            assert sum(code in doc[i].get_text() for i in range(len(doc)))==1,(name,code)
            stem=candidate_stem(r)
            content=stem+' '.join(choices)
            assert not any('\uf800'<=c<='\uf8ff' for c in content)
            hints=[]
            if re.search(r'[=±√∫∝×²³⁻_/°∆∑εμλπ]|\d\s*[/^]\s*\d',content):hints.append('math_or_units_to_compare')
            if re.search(r'\b(?:previous|above|following)\b',content,re.I):hints.append('context_reference_to_compare')
            # Hints prioritize manual review; absence is not an approval.
            records.append({'review_id':f'{name.split(".pdf")[0]}:ex1:{n:03}',
              'risk_hints_not_exhaustive':hints,
              'source_pdf':name,'source_sha256':src['sha256'],'exercise':'ex1',
              'printed_number_candidate':n,'publisher_code_candidate':code,
              'first_pdf_page':r['first_pdf_page'],'code_pdf_page':r['code_pdf_page'],
              'answer_grid_pdf_page':sec['printed_key_pdf_page'],
              'stem_draft':stem,'ordered_choices_draft':choices,
              'key_text_layer_candidate':key,'key_independently_read_from_print':True,
              'stem_and_choices_compared_to_rendered_source':False,
              'figures_and_math_reviewed':False,'scientific_answer_verified':False,
              'topic_assigned':False,'duplicate_reviewed':False,'published':False,
              'raw_fragment_sha256':sha(r['raw_text_layer_candidate'].encode())})
    assert len(records)==200 and len({x['review_id'] for x in records})==200
    result={'status':'UNPUBLISHED / QUESTION CONTENT UNREVIEWED / NOT A PRACTICE BANK — 200-cell rapid triage batch',
            'purpose':'Source-page reviewer queue; the 200 printed grid cells were visually cross-checked, but draft stems, ordered choices, math, figures and scientific answers are not approved.',
            'sources':sources,'counts':{'candidate_questions':200,'source_pdfs':2,'per_pdf':PER_PDF,
                                        'printed_keys_reviewed':200,'source_reviewed':0,'scientifically_verified':0,'published':0},
            'practice_bank_index_sha256_before_and_after':sha(idx_raw),'rows':records}
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'queue.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    assert (ROOT/'data/practice-bank-index.json').read_bytes()==idx_raw
    print('STAGED 200 UNREVIEWED candidate cells in one batch, 100 per PDF; zero live banks added')
    print('200 printed-grid cells checked against rendered key images; zero stem/option/math/science approvals, no production claim')

if __name__=='__main__':main()
