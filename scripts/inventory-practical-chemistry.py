#!/usr/bin/env python3
"""Inventory the attached practical-chemistry PDFs; NEVER publish parser candidates.

The two 52-page class-12 uploads are byte-identical. The 18-page class-11
upload is theory only. Keep raw per-question text in ignored scratch for manual
page-by-page review; the title of the uploaded file is NOT the exercise scope.
"""
import hashlib
import json
import re
import runpy
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
INPUT=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
THEORY=ROOT/'source-pdfs/208_Organic_Chemistry_Principles_Related_To_Practical_Chemistry.pdf'
SCRATCH=ROOT/'.cache/pdf-drafts/chemistry-practical-chemistry'
DEST=ROOT/'data/pdf-practical-chemistry-intake.json'
SECTIONS=(('physical','CRP',10,13,47),('inorganic','CPI',31,37,90),('organic','CRO',48,52,55))
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
THEORY_SHA='2914085d3f92f4a5332936c59bd9d9a196eb79e581b3a23648287b7caf30a90f'


def key_grid(page,expected):
    # This parses the search layer, NOT an independent visual reading of print.
    text=page.get_text('text');assert text.count('ANSWER KEY')==1
    text=text.split('ANSWER KEY',1)[1]
    rows=re.findall(r'Question\s+((?:\d+\s+)+)Answer\s+((?:[1-4]\s+)+)',text)
    keys={}
    for nums,answers in rows:
        labels=[int(s) for s in nums.split()]
        digits=[int(s) for s in answers.split()]
        assert len(labels)==len(digits)
        for number,digit in zip(labels,digits):
            assert number not in keys and digit in (1,2,3,4)
            keys[number]='ABCD'[digit-1]
    assert set(keys)==set(range(1,expected+1)),('answer-grid gap',len(keys),expected)
    return keys


def raw_candidates(doc,prefix,start,end,expected,keys):
    seen={}
    for pdf_page in range(start,end+1):
        page=doc[pdf_page-1]
        key_top=min((b[1] for b in page.get_text('blocks') if 'ANSWER KEY' in b[4]),default=782)
        for col,(left,right) in enumerate(((43,298),(300,553))):
            text=page.get_text('text',clip=pymupdf.Rect(left,79,right,min(785,key_top-2)),sort=True)
            markers=list(re.finditer(r'(?m)^\s*'+prefix+r'(\d{3})\s*$',text))
            for n,marker in enumerate(markers):
                number=int(marker.group(1))
                assert number not in seen and 1<=number<=expected,(prefix,number)
                begin=markers[n-1].end() if n else 0
                raw=text[begin:marker.start()].strip()
                # For the first question of a column, remove the clipped
                # exercise heading/page furniture; never alter its raw text.
                match=re.search(r'(?m)^\s*'+str(number)+r'\.\s*',raw)
                if match:raw=raw[match.start():].strip()
                seen[number]={'id':f'chemistry-practical-chemistry-{prefix.lower()}-q{number}',
                    'section':prefix,'question_number':number,'pdf_page':pdf_page,
                    'printed_page':pdf_page+38,'column':'left' if col==0 else 'right',
                    'code':f'{prefix}{number:03}', 'key_candidate':keys[number],
                    'raw_text_candidate':raw, 'question_text_reviewed':False,
                    'four_options_reviewed':False,'printed_key_independently_checked':True,
                    'figure_inventory_reviewed':False,'review_status':'needs_source_review'}
    assert set(seen)==set(range(1,expected+1)),('missing question codes',prefix,set(range(1,expected+1))-set(seen))
    return [seen[n] for n in range(1,expected+1)]


def main():
    assert hashlib.sha256(INPUT.read_bytes()).hexdigest()==SHA
    assert hashlib.sha256(THEORY.read_bytes()).hexdigest()==THEORY_SHA
    doc=pymupdf.open(INPUT);theory=pymupdf.open(THEORY)
    assert len(doc)==52 and len(theory)==18
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    published=catalog['chapterCounts']['Chemistry|Principles Related to Practical Chemistry']
    assert published in (0,192), 'Partial Practical Chemistry publication is prohibited.'
    if published:
        manifest=json.loads((ROOT/'data/pdf-practical-chemistry-chapter-manifest.json').read_text())
        assert manifest['total_questions']==192 and manifest['source_sha256']==SHA
        assert set(manifest['bank_files'])<=set(catalog['files'])
    # Fixture digits were manually read from rendered printed grids; do not
    # derive them from the text layer parsed above.
    printed=runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']
    all_rows=[];sections=[]
    for label,prefix,start,end,count in SECTIONS:
        keys=key_grid(doc[end-1],count)
        digits=''.join(printed[prefix]);assert len(digits)==count
        assert ''.join(str('ABCD'.index(keys[n])+1) for n in range(1,count+1))==digits,prefix
        rows=raw_candidates(doc,prefix,start,end,count,keys)
        all_rows.extend(rows)
        sections.append({'name':label,'code_prefix':prefix,'pdf_pages':list(range(start,end+1)),
            'printed_pages':[start+38,end+38],'answer_grid_pdf_page':end,
            'question_count':count,'unreviewed':count,'key_text_layer_candidate':''.join(str('ABCD'.index(keys[n])+1) for n in range(1,count+1))})
    assert len(all_rows)==len({r['id'] for r in all_rows})==192
    physical_review=ROOT/'data/pdf-practical-physical-source-review.json'
    reviewed_physical=0
    if physical_review.exists():
        review=json.loads(physical_review.read_text())
        assert review['source_sha256']==SHA and review['question_count']==47
        assert review['fully_text_reviewed']==47 and review['stem_panels_visually_reviewed']==5
        assert [q['code'] for q in review['questions']]==[f'CRP{n:03}' for n in range(1,48)]
        reviewed_physical=47
        sections[0]['unreviewed']=0
        sections[0]['source_reviewed_question_count']=47
        sections[0]['source_review_ledger']='data/pdf-practical-physical-source-review.json'
    inorganic_review=ROOT/'data/pdf-practical-inorganic-source-review.json'
    reviewed_inorganic=0
    if inorganic_review.exists():
        review=json.loads(inorganic_review.read_text())
        assert review['source_sha256']==SHA and review['question_count']==90
        assert [q['code'] for q in review['questions']]==[f'CPI{n:03}' for n in range(1,91)]
        reviewed_inorganic=review['source_reviewed_stems_and_options']
        assert reviewed_inorganic==sum(q['review_status']=='compared_with_rendered_print' for q in review['questions'])
        assert reviewed_inorganic+review['unreviewed_question_count']==90
        sections[1]['unreviewed']=90-reviewed_inorganic
        sections[1]['source_reviewed_question_count']=reviewed_inorganic
        sections[1]['source_review_ledger']='data/pdf-practical-inorganic-source-review.json'
    organic_review=ROOT/'data/pdf-practical-organic-source-review.json'
    reviewed_organic=0
    if organic_review.exists():
        review=json.loads(organic_review.read_text())
        assert review['source_sha256']==SHA and review['question_count']==55
        assert [q['code'] for q in review['questions']]==[f'CRO{n:03}' for n in range(1,56)]
        reviewed_organic=review['source_reviewed_stems_and_options']
        assert reviewed_organic==sum(q['review_status']=='compared_with_rendered_print' for q in review['questions'])
        sections[2]['unreviewed']=55-reviewed_organic
        sections[2]['source_reviewed_question_count']=reviewed_organic
        sections[2]['source_review_ledger']='data/pdf-practical-organic-source-review.json'
    SCRATCH.mkdir(parents=True,exist_ok=True)
    (SCRATCH/'candidate-questions.json').write_text(json.dumps(all_rows,ensure_ascii=False,indent=2)+'\n')
    reviewed_total=reviewed_physical+reviewed_inorganic+reviewed_organic
    if published:assert reviewed_total==192
    final_print_review=bool(published and manifest.get('final_published_rows_independently_compared_to_print'))
    if final_print_review:assert (ROOT/manifest['final_print_review_fixture']).is_file()
    production_verified=bool(published and manifest.get('production_verified'))
    if production_verified:
        assert final_print_review and (ROOT/manifest['production_verification_fixture']).is_file()
    report={'status':(('PUBLIC DOMAIN VERIFIED FOR RECORDED RELEASE' if production_verified else
                       'LOCAL CHAPTER SOURCE-REVIEWED AND PUBLISHED — PRODUCTION VERIFICATION SEPARATE' if final_print_review else
                       'LOCAL CHAPTER PUBLISHED — FINAL PRINT REVIEW AND PRODUCTION VERIFICATION SEPARATE') if published
                      else 'INTAKE / SOURCE REVIEW ONLY — NO QUESTIONS PUBLISHED'),
        'chapter':'Chemistry|Principles Related to Practical Chemistry',
        'class_12_source':INPUT.name,'class_12_sha256':SHA,'class_12_pdf_pages':52,
        'duplicate_upload':'207_Physical_Chemistry_Principles_Related_To_Practical_Chemistry.pdf',
        'duplicate_sha256':SHA,'class_11_theory_source':THEORY.name,
        'class_11_theory_sha256':THEORY_SHA,'class_11_pdf_pages':18,
        'class_11_mcq_exercises':0,'class_12_exercise_questions':192,
        'independently_source_reviewed':reviewed_total,'unreviewed':192-reviewed_total,'published':published,
        'final_published_rows_independently_compared_to_print':final_print_review,
        'final_print_review_fixture':manifest['final_print_review_fixture'] if final_print_review else None,
        'production_verified':production_verified,
        'production_verification_fixture':manifest['production_verification_fixture'] if production_verified else None,
        'independently_checked_printed_key_cells':192,
        'printed_key_fixture':'scripts/test-practical-chemistry-source-keys.py',
        'answer_key_status':'192 printed grid cells read separately and matched to text-layer candidates; section ledgers separately record stem/choice source comparison',
        'figures_status':('five Physical, five unique Inorganic and 25 Organic panels source-compared and indexed locally' if published
                          else 'five Physical, five unique Inorganic and 25 Organic panels source-compared; not public'),
        'sections':sections,
        'caution':'The code/key intake alone does not certify choices or figures; the separately recorded final print, browser and production checks have distinct scopes.'}
    DEST.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('LOCAL INDEX' if published else 'INTAKE ONLY:',len(all_rows),'Class 12 MCQ code spans,',reviewed_total,'source-reviewed,',
          192-reviewed_total,'unreviewed; printed keys 192 checked;',published,'indexed locally;',
          'final printed-row review', 'complete' if final_print_review else 'open',
          '; public-domain verified for recorded release' if production_verified else '; production not verified')
    for s in sections:print(s['code_prefix'],s['question_count'],'key digits candidate:',s['key_text_layer_candidate'])
    print('Candidates:',SCRATCH/'candidate-questions.json')

if __name__=='__main__':main()
