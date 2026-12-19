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
    assert len(json.loads(idx_raw)['files'])>=235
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
    # A separately transcribed, source-reviewed canonical bank may be published
    # after this draft snapshot was first created. Never promote the parser's
    # lossy stem/options: cross-reference the canonical release, keeping draft
    # accuracy flags false, and mark disputed printed cells as held.
    wave_release=ROOT/'data/pdf-wave-optics-ex1-pages2-3-source-review.json'
    canonical_published=0;held_in_queue=0;external_published=0
    if wave_release.exists():
        audit=json.loads(wave_release.read_text());assert audit['production_verified'] is False
        bankfile='physics-wave-optics-allen-pdf-wave-optics-ex1z01.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==24
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[0]}
        external_published=len(set(released)-listed)
        assert set(released)==set(range(1,28))-{5,11,23} and external_published==1
        assert set(map(int,audit['held_source_questions']))=={5,11,23}
        for r in records:
            if r['source_pdf']!=PDFS[0]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-wave-optics-ex1-pages2-3-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    page4_release=ROOT/'data/pdf-wave-optics-ex1-page4-source-review.json'
    if page4_release.exists():
        audit=json.loads(page4_release.read_text());assert audit['production_verified'] is False
        bankfile='physics-wave-optics-allen-pdf-wave-optics-ex1z02.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==15
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']}
        assert set(released)==set(range(28,43))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[0]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[0] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-wave-optics-ex1-page4-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    pages5_6_release=ROOT/'data/pdf-wave-optics-ex1-pages5-6-source-review.json'
    if pages5_6_release.exists():
        audit=json.loads(pages5_6_release.read_text());assert audit['production_verified'] is False
        bankfile='physics-wave-optics-allen-pdf-wave-optics-ex1z03.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==16
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']}
        assert set(released)==set(range(43,65))-set(map(int,audit['held_source_questions']))
        assert set(map(int,audit['held_source_questions']))=={44,47,50,53,59,64}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[0]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[0]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-wave-optics-ex1-pages5-6-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    page7_release=ROOT/'data/pdf-wave-optics-ex1-page7-source-review.json'
    if page7_release.exists():
        audit=json.loads(page7_release.read_text());assert audit['production_verified'] is False
        bankfile='physics-wave-optics-allen-pdf-wave-optics-ex1z04.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==10
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(65,75))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[0]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[0] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-wave-optics-ex1-page7-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    pages8_9_release=ROOT/'data/pdf-wave-optics-ex1-pages8-9-source-review.json'
    if pages8_9_release.exists():
        audit=json.loads(pages8_9_release.read_text());assert audit['production_verified'] is False
        bankfile='physics-wave-optics-allen-pdf-wave-optics-ex1z05.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==23
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']}
        assert set(released)==set(range(75,101))-{81,82,85}
        assert set(map(int,audit['held_source_questions']))=={81,82,85}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[0]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[0]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-wave-optics-ex1-pages8-9-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    pages10_11_release=ROOT/'data/pdf-wave-optics-ex1-pages10-11-source-review.json'
    if pages10_11_release.exists():
        audit=json.loads(pages10_11_release.read_text());assert audit['production_verified'] is False
        bankfile='physics-wave-optics-allen-pdf-wave-optics-ex1z06.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==17
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']}
        assert set(released)==set(range(101,121))-{105,116,119}
        assert set(map(int,audit['held_source_questions']))=={105,116,119}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[0]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[0]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-wave-optics-ex1-pages10-11-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page2=ROOT/'data/pdf-thermal-physics-ex1-page2-source-review.json'
    if thermal_page2.exists():
        audit=json.loads(thermal_page2.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z01.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==8
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(1,9))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page2-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page3=ROOT/'data/pdf-thermal-physics-ex1-page3-source-review.json'
    if thermal_page3.exists():
        audit=json.loads(thermal_page3.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z02.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==9
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(9,19))-{14}
        assert set(map(int,audit['held_source_questions']))=={14}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page3-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page4=ROOT/'data/pdf-thermal-physics-ex1-page4-source-review.json'
    if thermal_page4.exists():
        audit=json.loads(thermal_page4.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z03.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==10
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(19,29))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page4-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page5=ROOT/'data/pdf-thermal-physics-ex1-page5-source-review.json'
    if thermal_page5.exists():
        audit=json.loads(thermal_page5.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z04.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==8
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(29,37))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page5-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_pages6_7=ROOT/'data/pdf-thermal-physics-ex1-pages6-7-source-review.json'
    if thermal_pages6_7.exists():
        audit=json.loads(thermal_pages6_7.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z05.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==17
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(37,58))-{41,42,43,48}
        assert set(map(int,audit['held_source_questions']))=={41,42,43,48}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-pages6-7-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page8=ROOT/'data/pdf-thermal-physics-ex1-page8-source-review.json'
    if thermal_page8.exists():
        audit=json.loads(thermal_page8.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z06.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==10
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(58,69))-{68}
        assert set(map(int,audit['held_source_questions']))=={68}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page8-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page9=ROOT/'data/pdf-thermal-physics-ex1-page9-source-review.json'
    if thermal_page9.exists():
        audit=json.loads(thermal_page9.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z07.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==11
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(69,81))-{70}
        assert set(map(int,audit['held_source_questions']))=={70}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page9-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page10=ROOT/'data/pdf-thermal-physics-ex1-page10-source-review.json'
    if thermal_page10.exists():
        audit=json.loads(thermal_page10.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z08.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==10
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(81,91))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page10-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page11=ROOT/'data/pdf-thermal-physics-ex1-page11-source-review.json'
    if thermal_page11.exists():
        audit=json.loads(thermal_page11.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z09.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==11
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(91,103))-{94}
        assert set(map(int,audit['held_source_questions']))=={94}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page11-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page12=ROOT/'data/pdf-thermal-physics-ex1-page12-source-review.json'
    if thermal_page12.exists():
        audit=json.loads(thermal_page12.read_text());assert audit['production_verified'] is False
        bankfiles=['physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z10.json',
                   'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z01.json']
        released={}
        for bankfile in bankfiles:
            canonical=json.loads((ROOT/'data'/bankfile).read_text())
            assert len(canonical['questions'])==(4 if bankfile==bankfiles[0] else 6)
            assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest_by_bank'][bankfile]
            for q in canonical['questions']:
                assert q['no'] not in released
                released[q['no']]=(bankfile,q)
        assert set(released)==set(range(103,114))-{111}
        assert set(map(int,audit['held_source_questions']))=={111}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                bankfile,q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page12-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page13=ROOT/'data/pdf-thermal-physics-ex1-page13-source-review.json'
    if thermal_page13.exists():
        audit=json.loads(thermal_page13.read_text());assert audit['production_verified'] is False
        bankfile='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z02.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==11
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(114,126))-{125}
        assert set(map(int,audit['held_source_questions']))=={125}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page13-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page14=ROOT/'data/pdf-thermal-physics-ex1-page14-source-review.json'
    if thermal_page14.exists():
        audit=json.loads(thermal_page14.read_text());assert audit['production_verified'] is False and not audit['held_source_questions']
        bankfile='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z03.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==12
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(126,138))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page14-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page15=ROOT/'data/pdf-thermal-physics-ex1-page15-source-review.json'
    if thermal_page15.exists():
        audit=json.loads(thermal_page15.read_text());assert audit['production_verified'] is False
        bankfile='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z04.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==13
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(138,152))-{141}
        assert set(map(int,audit['held_source_questions']))=={141}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page15-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page16=ROOT/'data/pdf-thermal-physics-ex1-page16-source-review.json'
    if thermal_page16.exists():
        audit=json.loads(thermal_page16.read_text());assert audit['production_verified'] is False
        bankfile='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z05.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==8
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(152,164))-{154,155,158,160}
        assert set(map(int,audit['held_source_questions']))=={154,155,158,160}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page16-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page17=ROOT/'data/pdf-thermal-physics-ex1-page17-source-review.json'
    if thermal_page17.exists():
        audit=json.loads(thermal_page17.read_text());assert audit['production_verified'] is False
        bankfile='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z06.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==11
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(164,178))-{166,174,175}
        assert set(map(int,audit['held_source_questions']))=={166,174,175}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page17-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page18=ROOT/'data/pdf-thermal-physics-ex1-page18-source-review.json'
    if thermal_page18.exists():
        audit=json.loads(thermal_page18.read_text());assert audit['production_verified'] is False and not audit['held_source_questions']
        bankfiles=['physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z07.json','physics-thermodynamics-allen-pdf-thermal-ex1z01.json']
        groups={}
        released={}
        for bankfile in bankfiles:
            canonical=json.loads((ROOT/'data'/bankfile).read_text())
            groups[canonical['chapter']]=canonical['questions']
            for q in canonical['questions']:assert q['no'] not in released;released[q['no']]=(bankfile,q)
        assert len(audit['questions'])==len(released)==13 and set(released)==set(range(178,191))
        assert sha(json.dumps(groups,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            bankfile,q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page18-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page19=ROOT/'data/pdf-thermal-physics-ex1-page19-source-review.json'
    if thermal_page19.exists():
        audit=json.loads(thermal_page19.read_text());assert audit['production_verified'] is False and not audit['held_source_questions']
        bankfile='physics-thermodynamics-allen-pdf-thermal-ex1z02.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==9
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(191,200))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page19-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page20=ROOT/'data/pdf-thermal-physics-ex1-page20-source-review.json'
    if thermal_page20.exists():
        audit=json.loads(thermal_page20.read_text());assert audit['production_verified'] is False and not audit['held_source_questions']
        bankfile='physics-thermodynamics-allen-pdf-thermal-ex1z03.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==8
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(200,208))
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1] or r['printed_number_candidate'] not in released:continue
            q=released[r['printed_number_candidate']]
            assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
            r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page20-source-review.json',
                                    'question_id':q['id'],'local_published':True,'public_production_verified':False}
            canonical_published+=1
    thermal_page21=ROOT/'data/pdf-thermal-physics-ex1-page21-source-review.json'
    if thermal_page21.exists():
        audit=json.loads(thermal_page21.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermodynamics-allen-pdf-thermal-ex1z04.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==8
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(208,216))
        assert set(map(int,audit['held_source_questions']))=={216,217,218}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page21-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_page22=ROOT/'data/pdf-thermal-physics-ex1-page22-source-review.json'
    if thermal_page22.exists():
        audit=json.loads(thermal_page22.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermodynamics-allen-pdf-thermal-ex1z05.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        assert len(audit['questions'])==len(canonical['questions'])==7
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        released={q['no']:q for q in canonical['questions']};assert set(released)==set(range(219,228))-{221,224}
        assert set(map(int,audit['held_source_questions']))=={221,224}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-page22-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    thermal_last=ROOT/'data/pdf-thermal-physics-ex1-pages23-24-source-review.json'
    if thermal_last.exists():
        audit=json.loads(thermal_last.read_text());assert audit['production_verified'] is False
        bankfile='physics-thermodynamics-allen-pdf-thermal-ex1z06.json'
        canonical=json.loads((ROOT/'data'/bankfile).read_text())
        released={q['no']:q for q in canonical['questions']}
        assert len(audit['questions'])==len(released)==17
        assert sha(json.dumps(canonical['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
        assert set(released)==set(range(228,246))-{232}
        assert set(map(int,audit['held_source_questions']))=={232}
        listed={r['printed_number_candidate'] for r in records if r['source_pdf']==PDFS[1]}
        external_published+=len(set(released)-listed)
        for r in records:
            if r['source_pdf']!=PDFS[1]:continue
            n=r['printed_number_candidate']
            if n in released:
                q=released[n]
                assert 'canonical_release' not in r and q['a']==r['key_text_layer_candidate'] and q['sourcePdf']==r['source_pdf']
                r['canonical_release']={'bank_file':bankfile,'source_review_file':'pdf-thermal-physics-ex1-pages23-24-source-review.json',
                                        'question_id':q['id'],'local_published':True,'public_production_verified':False}
                canonical_published+=1
            elif str(n) in audit['held_source_questions']:
                assert 'held_source_dispute' not in r
                r['held_source_dispute']=audit['held_source_questions'][str(n)]
                held_in_queue+=1
    ex2_page26=ROOT/'data/pdf-thermal-physics-ex2-page26-source-review.json'
    if ex2_page26.exists():
        audit=json.loads(ex2_page26.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page26-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==9
        assert all(r['exercise']=='ex1' for r in records if r['source_pdf']==PDFS[1])
        external_published+=9  # Exercise II is outside the Exercise I-only rapid queue.
    ex2_page27=ROOT/'data/pdf-thermal-physics-ex2-page27-source-review.json'
    if ex2_page27.exists():
        audit=json.loads(ex2_page27.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page27-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==8
        assert set(audit['held_source_questions'])=={'13','14'}
        external_published+=8  # All Exercise II cells are outside the Exercise I-only rapid queue.
    ex2_page28=ROOT/'data/pdf-thermal-physics-ex2-page28-source-review.json'
    if ex2_page28.exists():
        audit=json.loads(ex2_page28.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page28-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==8 and not audit['held_source_questions']
        external_published+=8
    ex2_page29=ROOT/'data/pdf-thermal-physics-ex2-page29-source-review.json'
    if ex2_page29.exists():
        audit=json.loads(ex2_page29.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page29-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==8
        assert set(audit['held_source_questions'])=={'30','36'}
        external_published+=8
    ex2_page30=ROOT/'data/pdf-thermal-physics-ex2-page30-source-review.json'
    if ex2_page30.exists():
        audit=json.loads(ex2_page30.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page30-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==9
        assert set(audit['held_source_questions'])=={'39','40','48'}
        external_published+=9
    ex2_page31=ROOT/'data/pdf-thermal-physics-ex2-page31-source-review.json'
    if ex2_page31.exists():
        audit=json.loads(ex2_page31.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page31-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==8
        assert set(audit['held_source_questions'])=={'56'}
        external_published+=8
    ex2_page32=ROOT/'data/pdf-thermal-physics-ex2-page32-source-review.json'
    if ex2_page32.exists():
        audit=json.loads(ex2_page32.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page32-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==10 and not audit['held_source_questions']
        external_published+=10
    ex2_page33=ROOT/'data/pdf-thermal-physics-ex2-page33-source-review.json'
    if ex2_page33.exists():
        audit=json.loads(ex2_page33.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex2-page33-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==3 and not audit['held_source_questions']
        external_published+=3
    ex3_page34=ROOT/'data/pdf-thermal-physics-ex3-page34-source-review.json'
    if ex3_page34.exists():
        audit=json.loads(ex3_page34.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex3-page34-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==6
        assert set(audit['held_source_questions'])=={'5','7','9','10'}
        external_published+=6  # The rapid queue has only Exercise I cells.
    ex3_page35=ROOT/'data/pdf-thermal-physics-ex3-page35-source-review.json'
    if ex3_page35.exists():
        audit=json.loads(ex3_page35.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex3-page35-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==9 and not audit['held_source_questions']
        external_published+=9
    ex3_page36=ROOT/'data/pdf-thermal-physics-ex3-page36-source-review.json'
    if ex3_page36.exists():
        audit=json.loads(ex3_page36.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-thermal-physics-ex3-page36-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==4 and not audit['held_source_questions']
        external_published+=4
    wave_ex3=ROOT/'data/pdf-wave-optics-ex3-source-review.json'
    if wave_ex3.exists():
        audit=json.loads(wave_ex3.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-wave-optics-ex3-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==14 and sorted(map(int,audit['held_source_questions']))==[9,12]
        external_published+=14
    wave_ex2_page12=ROOT/'data/pdf-wave-optics-ex2-page12-source-review.json'
    if wave_ex2_page12.exists():
        audit=json.loads(wave_ex2_page12.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-wave-optics-ex2-page12-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==9 and not audit['held_source_questions']
        external_published+=9
    wave_ex2_page13=ROOT/'data/pdf-wave-optics-ex2-page13-source-review.json'
    if wave_ex2_page13.exists():
        audit=json.loads(wave_ex2_page13.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-wave-optics-ex2-page13-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==9 and not audit['held_source_questions']
        external_published+=9
    wave_ex2_final=ROOT/'data/pdf-wave-optics-ex2-pages14-15-source-review.json'
    if wave_ex2_final.exists():
        audit=json.loads(wave_ex2_final.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-wave-optics-ex2-pages14-15-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==12 and sorted(map(int,audit['held_source_questions']))==[19]
        external_published+=12
    kin_ex3_p28=ROOT/'data/pdf-kinematics-ex3-page28-source-review.json'
    if kin_ex3_p28.exists():
        audit=json.loads(kin_ex3_p28.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-kinematics-ex3-page28-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==7 and sorted(map(int,audit['held_source_questions']))==[3]
        external_published+=7
    for label,expected,holds in [('page29',8,[12,13]),('page30',5,[19,23])]:
        audit_path=ROOT/f'data/pdf-kinematics-ex3-{label}-source-review.json'
        if audit_path.exists():
            audit=json.loads(audit_path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-kinematics-ex3-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected and sorted(map(int,audit['held_source_questions']))==holds
            external_published+=expected
    kin_ex2_p23=ROOT/'data/pdf-kinematics-ex2-page23-source-review.json'
    if kin_ex2_p23.exists():
        audit=json.loads(kin_ex2_p23.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-kinematics-ex2-page23-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==7 and sorted(map(int,audit['held_source_questions']))==[6]
        external_published+=7
    kin_ex2_p24=ROOT/'data/pdf-kinematics-ex2-page24-source-review.json'
    if kin_ex2_p24.exists():
        audit=json.loads(kin_ex2_p24.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-kinematics-ex2-page24-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==9 and sorted(map(int,audit['held_source_questions']))==[11]
        external_published+=9
    for label,expected,holds in [('page25',7,[20]),('pages26-27',8,[33])]:
        audit_path=ROOT/f'data/pdf-kinematics-ex2-{label}-source-review.json'
        if audit_path.exists():
            audit=json.loads(audit_path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-kinematics-ex2-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected and sorted(map(int,audit['held_source_questions']))==holds
            external_published+=expected
    for label,expected,holds in [('page15',8,[6]),('pages16-17',10,[])]:
        audit_path=ROOT/f'data/pdf-shm-ex3-{label}-source-review.json'
        if audit_path.exists():
            audit=json.loads(audit_path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-shm-ex3-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected and sorted(map(int,audit['held_source_questions']))==holds
            external_published+=expected
    shm_ex2_p11=ROOT/'data/pdf-shm-ex2-page11-source-review.json'
    if shm_ex2_p11.exists():
        audit=json.loads(shm_ex2_p11.read_text());assert audit['production_verified'] is False
        manifest=json.loads((ROOT/'data/pdf-shm-ex2-page11-chapter-manifest.json').read_text())
        assert len(audit['questions'])==manifest['new_questions']==7 and not audit['held_source_questions']
        external_published+=7
    for label,expected in [('page12',9),('pages13-14',8)]:
        audit_path=ROOT/f'data/pdf-shm-ex2-{label}-source-review.json'
        if audit_path.exists():
            audit=json.loads(audit_path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-shm-ex2-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected and not audit['held_source_questions']
            external_published+=expected
    for label,expected,holds in [('page2',10,[6,10]),('page3',12,[13,15]),('page4',10,[]),
                                 ('page5',15,[]),('page6',15,[]),('page7',10,[]),
                                 ('page8',12,[]),('pages9-10',11,[96,97])]:
        path=ROOT/f'data/pdf-shm-ex1-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-shm-ex1-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page15',10,[]),('pages16-17',17,[12])]:
        path=ROOT/f'data/pdf-wave-motion-ex3-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-wave-motion-ex3-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected in [('page12',8),('pages13-14',13)]:
        path=ROOT/f'data/pdf-wave-motion-ex2-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-wave-motion-ex2-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected and not audit['held_source_questions']
            external_published+=expected
    for label,expected,holds in [('page2',11,[]),('page3',9,[17]),('page4',8,[]),('page5',11,[]),('page6',12,[]),('page7',11,[]),
                                 ('page8',11,[]),('page9',12,[80]),('pages10-11',13,[])]:
        path=ROOT/f'data/pdf-wave-motion-ex1-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-wave-motion-ex1-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page16',7,[]),('page17',5,[12,14]),('page18',7,[]),('page19',3,[])]:
        path=ROOT/f'data/pdf-electrostatics-ex3-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-electrostatics-ex3-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page11',8,[]),('page12',7,[]),('page13',6,[19]),('page14',8,[]),('page15',6,[])]:
        path=ROOT/f'data/pdf-electrostatics-ex2-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-electrostatics-ex2-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page2',10,[]),('page3',7,[]),('page4',8,[]),('page5',9,[]),
                                 ('page6',7,[35]),('page7',11,[]),('page8',10,[]),('page9',12,[]),('page10',2,[76])]:
        path=ROOT/f'data/pdf-electrostatics-ex1-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-electrostatics-ex1-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page2',10,[3]),('page3',9,[]),('page4',10,[]),('page5',8,[]),('page6',9,[]),('page7',7,[]),('page8',6,[]),('page9',8,[]),('page10',9,[78]),('page11',5,[81,83]),('page12',9,[]),('page13',9,[]),('page14',1,[])]:
        path=ROOT/f'data/pdf-current-electricity-ex1-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-current-electricity-ex1-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page2',9,[]),('page3',9,[]),('page4',8,[25]),('page5',11,[]),('page6',10,[]),('page7',9,[56,58]),('page8',8,[64,68]),('page9',11,[77]),('page10',11,[92,93]),('page11',11,[95,102,107]),('page12',13,[]),('page13',3,[])]:
        magnetic_page=ROOT/f'data/pdf-magnetic-effects-ex1-{label}-source-review.json'
        if magnetic_page.exists():
            audit=json.loads(magnetic_page.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-magnetic-effects-ex1-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page14',7,[]),('page15',8,[]),('page16',7,[]),('page17',5,[24,26]),('page18',5,[31]),('page19',7,[]),('page20',1,[43])]:
        path=ROOT/f'data/pdf-magnetic-effects-ex2-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-magnetic-effects-ex2-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    ray_p2=ROOT/'data/pdf-ray-optics-ex1-page2-source-review.json'
    if ray_p2.exists():
        audit=json.loads(ray_p2.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page2-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==11
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[2]
        external_published+=11
    ray_p3=ROOT/'data/pdf-ray-optics-ex1-page3-source-review.json'
    if ray_p3.exists():
        audit=json.loads(ray_p3.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page3-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==13
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=13
    ray_p4=ROOT/'data/pdf-ray-optics-ex1-page4-source-review.json'
    if ray_p4.exists():
        audit=json.loads(ray_p4.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page4-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==13
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=13
    ray_p5=ROOT/'data/pdf-ray-optics-ex1-page5-source-review.json'
    if ray_p5.exists():
        audit=json.loads(ray_p5.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page5-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==10
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=10
    ray_p6=ROOT/'data/pdf-ray-optics-ex1-page6-source-review.json'
    if ray_p6.exists():
        audit=json.loads(ray_p6.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page6-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==11
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[52]
        external_published+=11
    ray_p7=ROOT/'data/pdf-ray-optics-ex1-page7-source-review.json'
    if ray_p7.exists():
        audit=json.loads(ray_p7.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page7-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==12
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=12
    ray_p8=ROOT/'data/pdf-ray-optics-ex1-page8-source-review.json'
    if ray_p8.exists():
        audit=json.loads(ray_p8.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page8-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==10
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[74]
        external_published+=10
    ray_p9=ROOT/'data/pdf-ray-optics-ex1-page9-source-review.json'
    if ray_p9.exists():
        audit=json.loads(ray_p9.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex1-page9-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[89]
        external_published+=7
    ray_ex2_p10=ROOT/'data/pdf-ray-optics-ex2-page10-source-review.json'
    if ray_ex2_p10.exists():
        audit=json.loads(ray_ex2_p10.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex2-page10-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==6
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[2]
        external_published+=6
    ray_ex2_p11=ROOT/'data/pdf-ray-optics-ex2-page11-source-review.json'
    if ray_ex2_p11.exists():
        audit=json.loads(ray_ex2_p11.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex2-page11-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[11,16]
        external_published+=7
    ray_ex2_p12=ROOT/'data/pdf-ray-optics-ex2-page12-source-review.json'
    if ray_ex2_p12.exists():
        audit=json.loads(ray_ex2_p12.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex2-page12-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==11
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=11
    ray_ex2_p13=ROOT/'data/pdf-ray-optics-ex2-page13-source-review.json'
    if ray_ex2_p13.exists():
        audit=json.loads(ray_ex2_p13.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex2-page13-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==5
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[33,34]
        external_published+=5
    ray_ex2_p14=ROOT/'data/pdf-ray-optics-ex2-page14-source-review.json'
    if ray_ex2_p14.exists():
        audit=json.loads(ray_ex2_p14.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex2-page14-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==2
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[36]
        external_published+=2
    ray_ex3_p15=ROOT/'data/pdf-ray-optics-ex3-page15-source-review.json'
    if ray_ex3_p15.exists():
        audit=json.loads(ray_ex3_p15.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex3-page15-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==8
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[9]
        external_published+=8
    ray_ex3_p16=ROOT/'data/pdf-ray-optics-ex3-page16-source-review.json'
    if ray_ex3_p16.exists():
        audit=json.loads(ray_ex3_p16.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex3-page16-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==6
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[12,13]
        external_published+=6
    ray_ex3_p17=ROOT/'data/pdf-ray-optics-ex3-page17-source-review.json'
    if ray_ex3_p17.exists():
        audit=json.loads(ray_ex3_p17.read_text());manifest=json.loads((ROOT/'data/pdf-ray-optics-ex3-page17-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[19]
        external_published+=7
    semiconductor_p2=ROOT/'data/pdf-semiconductor-ex1-page2-source-review.json'
    if semiconductor_p2.exists():
        audit=json.loads(semiconductor_p2.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page2-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==9
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=9
    semiconductor_p3=ROOT/'data/pdf-semiconductor-ex1-page3-source-review.json'
    if semiconductor_p3.exists():
        audit=json.loads(semiconductor_p3.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page3-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==8
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[13,16,20,21]
        external_published+=8
    semiconductor_p4=ROOT/'data/pdf-semiconductor-ex1-page4-source-review.json'
    if semiconductor_p4.exists():
        audit=json.loads(semiconductor_p4.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page4-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==8
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[22,25,27]
        external_published+=8
    semiconductor_p5=ROOT/'data/pdf-semiconductor-ex1-page5-source-review.json'
    if semiconductor_p5.exists():
        audit=json.loads(semiconductor_p5.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page5-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==10
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=10
    semiconductor_p6=ROOT/'data/pdf-semiconductor-ex1-page6-source-review.json'
    if semiconductor_p6.exists():
        audit=json.loads(semiconductor_p6.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page6-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==11
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=11
    semiconductor_p7=ROOT/'data/pdf-semiconductor-ex1-page7-source-review.json'
    if semiconductor_p7.exists():
        audit=json.loads(semiconductor_p7.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page7-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==11
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[57]
        external_published+=11
    semiconductor_p8=ROOT/'data/pdf-semiconductor-ex1-page8-source-review.json'
    if semiconductor_p8.exists():
        audit=json.loads(semiconductor_p8.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page8-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[67,71,72,74,76]
        external_published+=7
    semiconductor_p9=ROOT/'data/pdf-semiconductor-ex1-page9-source-review.json'
    if semiconductor_p9.exists():
        audit=json.loads(semiconductor_p9.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex1-page9-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[83,86,87]
        external_published+=7
    semiconductor_ex2_p10=ROOT/'data/pdf-semiconductor-ex2-page10-source-review.json'
    if semiconductor_ex2_p10.exists():
        audit=json.loads(semiconductor_ex2_p10.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex2-page10-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=7
    semiconductor_ex2_p11=ROOT/'data/pdf-semiconductor-ex2-page11-source-review.json'
    if semiconductor_ex2_p11.exists():
        audit=json.loads(semiconductor_ex2_p11.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex2-page11-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[12]
        external_published+=7
    semiconductor_ex2_p12=ROOT/'data/pdf-semiconductor-ex2-page12-source-review.json'
    if semiconductor_ex2_p12.exists():
        audit=json.loads(semiconductor_ex2_p12.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex2-page12-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==3
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[18,20,21,22,23,24]
        external_published+=3
    semiconductor_ex2_p13=ROOT/'data/pdf-semiconductor-ex2-page13-source-review.json'
    if semiconductor_ex2_p13.exists():
        audit=json.loads(semiconductor_ex2_p13.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex2-page13-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==3
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[27,28]
        external_published+=3
    semiconductor_ex2_p14=ROOT/'data/pdf-semiconductor-ex2-page14-source-review.json'
    if semiconductor_ex2_p14.exists():
        audit=json.loads(semiconductor_ex2_p14.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex2-page14-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==5
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[32]
        external_published+=5
    semiconductor_ex2_p15=ROOT/'data/pdf-semiconductor-ex2-page15-source-review.json'
    if semiconductor_ex2_p15.exists():
        audit=json.loads(semiconductor_ex2_p15.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex2-page15-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==3
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[36,39]
        external_published+=3
    semiconductor_ex3_p16=ROOT/'data/pdf-semiconductor-ex3-page16-source-review.json'
    if semiconductor_ex3_p16.exists():
        audit=json.loads(semiconductor_ex3_p16.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex3-page16-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==7
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=7
    semiconductor_ex3_p17=ROOT/'data/pdf-semiconductor-ex3-page17-source-review.json'
    if semiconductor_ex3_p17.exists():
        audit=json.loads(semiconductor_ex3_p17.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex3-page17-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==5
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[10,11,12]
        external_published+=5
    semiconductor_ex3_p18=ROOT/'data/pdf-semiconductor-ex3-page18-source-review.json'
    if semiconductor_ex3_p18.exists():
        audit=json.loads(semiconductor_ex3_p18.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex3-page18-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==5
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[19,21,23,24]
        external_published+=5
    kin_p9=ROOT/'data/pdf-kinematics-ex1-page9-source-review.json'
    if kin_p9.exists():
        audit=json.loads(kin_p9.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page9-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==8
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[82]
        external_published+=8
    kin_p10=ROOT/'data/pdf-kinematics-ex1-page10-source-review.json'
    if kin_p10.exists():
        audit=json.loads(kin_p10.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page10-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==9
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=9
    kin_p11=ROOT/'data/pdf-kinematics-ex1-page11-source-review.json'
    if kin_p11.exists():
        audit=json.loads(kin_p11.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page11-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==3
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[101]
        external_published+=3
    kin_p12=ROOT/'data/pdf-kinematics-ex1-page12-source-review.json'
    if kin_p12.exists():
        audit=json.loads(kin_p12.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page12-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==5
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[105]
        external_published+=5
    kin_p13=ROOT/'data/pdf-kinematics-ex1-page13-source-review.json'
    if kin_p13.exists():
        audit=json.loads(kin_p13.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page13-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==8
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=8
    kin_p14=ROOT/'data/pdf-kinematics-ex1-page14-source-review.json'
    if kin_p14.exists():
        audit=json.loads(kin_p14.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page14-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==11
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[123]
        external_published+=11
    kin_p15=ROOT/'data/pdf-kinematics-ex1-page15-source-review.json'
    if kin_p15.exists():
        audit=json.loads(kin_p15.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page15-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==12
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=12
    kin_p16=ROOT/'data/pdf-kinematics-ex1-page16-source-review.json'
    if kin_p16.exists():
        audit=json.loads(kin_p16.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page16-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==13
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=13
    kin_p17=ROOT/'data/pdf-kinematics-ex1-page17-source-review.json'
    if kin_p17.exists():
        audit=json.loads(kin_p17.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page17-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==13
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=13
    kin_p18=ROOT/'data/pdf-kinematics-ex1-page18-source-review.json'
    if kin_p18.exists():
        audit=json.loads(kin_p18.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page18-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==9
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=9
    kin_p19=ROOT/'data/pdf-kinematics-ex1-page19-source-review.json'
    if kin_p19.exists():
        audit=json.loads(kin_p19.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page19-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==9
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[180]
        external_published+=9
    kin_p20=ROOT/'data/pdf-kinematics-ex1-page20-source-review.json'
    if kin_p20.exists():
        audit=json.loads(kin_p20.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page20-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==9
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=9
    kin_p21=ROOT/'data/pdf-kinematics-ex1-page21-source-review.json'
    if kin_p21.exists():
        audit=json.loads(kin_p21.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page21-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==9
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=9
    kin_p22=ROOT/'data/pdf-kinematics-ex1-page22-source-review.json'
    if kin_p22.exists():
        audit=json.loads(kin_p22.read_text());manifest=json.loads((ROOT/'data/pdf-kinematics-ex1-page22-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==3
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=3
    for label,expected in [('final-disputed-codes',2),('q11-field-graphs',1)]:
        path=ROOT/f'data/pdf-gravitation-ex1-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-gravitation-ex1-{label}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert audit['held_source_questions']=={} and manifest['held_questions']==[]
            external_published+=expected
    for page,expected,holds in [(2,9,[5]),(3,11,[12,13,18]),(4,8,[]),(5,10,[39,41,42]),(6,9,[50,55,56]),(7,10,[60,64]),(8,12,[71]),(9,8,[84,90,93,94,95]),(10,9,[100,102]),(11,1,[108])]:
        path=ROOT/f'data/pdf-properties-ex1-page{page}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-properties-ex1-page{page}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
            external_published+=expected
    for ex,rows in [('ex2',[(12,6,[1,5,9]),(13,9,[]),(14,9,[]),(15,8,[]),(16,7,[])]),('ex3',[(17,7,[2]),(18,6,[9,12]),(19,5,[19,23])])]:
        for page,expected,holds in rows:
            path=ROOT/f'data/pdf-properties-{ex}-page{page}-source-review.json'
            if path.exists():
                audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-properties-{ex}-page{page}-chapter-manifest.json').read_text())
                assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
                assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
                external_published+=expected
    for page,expected,holds in [(2,11,[]),(3,10,[13]),(4,5,[26,27,28]),(5,6,[33,36]),(6,9,[39]),(7,10,[56]),(8,10,[62,66]),(9,6,[])]:
        path=ROOT/f'data/pdf-modern1-ex1-page{page}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-modern1-ex1-page{page}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
            external_published+=expected
    for page,expected,holds in [(10,7,[7,9]),(11,5,[10,12,17,18]),(12,8,[21,28]),(13,5,[29,32,35,37])]:
        path=ROOT/f'data/pdf-modern1-ex2-page{page}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-modern1-ex2-page{page}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
            external_published+=expected
    for page,expected,holds in [(14,7,[2,9]),(15,8,[17]),(16,8,[19]),(17,1,[28])]:
        path=ROOT/f'data/pdf-modern1-ex3-page{page}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-modern1-ex3-page{page}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
            external_published+=expected
    for exercise,rows in [('ex2',[(12,7,[]),(13,7,[11,15]),(14,7,[17,20]),(15,7,[32]),(16,2,[35])]),('ex3',[(17,7,[]),(18,1,[9])])]:
        for page,expected,holds in rows:
            path=ROOT/f'data/pdf-rotational-{exercise}-page{page}-source-review.json'
            if path.exists():
                audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-rotational-{exercise}-page{page}-chapter-manifest.json').read_text())
                assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
                assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
                external_published+=expected
    for page,expected,holds in [(6,9,[59]),(7,8,[64,70,72,73,75]),(8,6,[77,81,83]),(9,11,[]),(10,9,[98,101]),(11,5,[108])]:
        path=ROOT/f'data/pdf-rotational-ex1-page{page}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-rotational-ex1-page{page}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
            external_published+=expected
    for page,expected,holds in [(4,13,[]),(5,13,[48,50])]:
        path=ROOT/f'data/pdf-rotational-ex1-page{page}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());manifest=json.loads((ROOT/f'data/pdf-rotational-ex1-page{page}-chapter-manifest.json').read_text())
            assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==holds
            external_published+=expected
    rotational_p3=ROOT/'data/pdf-rotational-ex1-page3-source-review.json'
    if rotational_p3.exists():
        audit=json.loads(rotational_p3.read_text());manifest=json.loads((ROOT/'data/pdf-rotational-ex1-page3-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==12
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=12
    rotational_p2=ROOT/'data/pdf-rotational-ex1-page2-source-review.json'
    if rotational_p2.exists():
        audit=json.loads(rotational_p2.read_text());manifest=json.loads((ROOT/'data/pdf-rotational-ex1-page2-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==12
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[]
        external_published+=12
    semiconductor_ex3_p19=ROOT/'data/pdf-semiconductor-ex3-page19-source-review.json'
    if semiconductor_ex3_p19.exists():
        audit=json.loads(semiconductor_ex3_p19.read_text());manifest=json.loads((ROOT/'data/pdf-semiconductor-ex3-page19-chapter-manifest.json').read_text())
        assert audit['production_verified'] is False and len(audit['questions'])==manifest['new_questions']==3
        assert sorted(map(int,audit['held_source_questions']))==manifest['held_questions']==[25,26,28]
        external_published+=3
    for label,expected,holds in [('page21',6,[]),('page22',6,[12]),('page23',8,[]),('page24',9,[31]),('page25',5,[32,36,39]),('page26',9,[42]),('page27',9,[]),('page28',3,[])]:
        path=ROOT/f'data/pdf-magnetic-effects-ex3-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-magnetic-effects-ex3-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page15',8,[]),('page16',8,[]),('page17',6,[20]),
                                 ('page18',6,[]),('page19',7,[]),('page20',7,[]),('page21',5,[])]:
        path=ROOT/f'data/pdf-current-electricity-ex2-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-current-electricity-ex2-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    for label,expected,holds in [('page22',9,[]),('page23',8,[]),('page24',6,[]),('page25',6,[26,31]),('page26',1,[])]:
        path=ROOT/f'data/pdf-current-electricity-ex3-{label}-source-review.json'
        if path.exists():
            audit=json.loads(path.read_text());assert audit['production_verified'] is False
            manifest=json.loads((ROOT/f'data/pdf-current-electricity-ex3-{label}-chapter-manifest.json').read_text())
            assert len(audit['questions'])==manifest['new_questions']==expected
            assert sorted(map(int,audit['held_source_questions']))==holds==manifest['held_questions']
            external_published+=expected
    result={'status':'MIXED DRAFT SNAPSHOT / CANONICAL RELEASES LINKED SEPARATELY / NOT A PRACTICE BANK',
            'purpose':'The 200 printed-grid cells were checked. The rows below remain lossy text-layer drafts: linked canonical cards were independently transcribed and locally published separately, while unlinked rows are not source reviewed.',
            'sources':sources,'counts':{'candidate_questions':200,'source_pdfs':2,'per_pdf':PER_PDF,
                                        'printed_keys_reviewed':200,'canonical_source_reviewed':canonical_published,
                                        'canonical_locally_published_in_queue':canonical_published,
                                        'canonical_locally_published_outside_queue':external_published,
                                        'held_in_queue':held_in_queue,'drafts_not_approved':200},
            'practice_bank_index_sha256_at_regeneration':sha(idx_raw),'rows':records}
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'queue.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    assert (ROOT/'data/practice-bank-index.json').read_bytes()==idx_raw
    print(f'REGENERATED 200 draft snapshots; {canonical_published} selected cells linked to separately published canonical cards; {external_published} additional published card not in queue; {held_in_queue} selected cells held')
    print('Draft stems/options remain UNAPPROVED; 200 printed-grid cells checked; public production unverified')

if __name__=='__main__':main()
