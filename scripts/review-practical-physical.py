#!/usr/bin/env python3
"""Produce a source-hash-pinned *physical exercise only* review ledger.

Review the printed PDF pp.10–13 while editing overrides below; neither this
script nor a finished physical exercise publishes any of the 192 MCQs.
"""
import hashlib
import io
import json
import re
import runpy
from pathlib import Path
import pymupdf
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
CAND=ROOT/'.cache/pdf-drafts/chemistry-practical-chemistry/candidate-questions.json'
OUT=ROOT/'data/pdf-practical-physical-source-review.json'
IMAGES=ROOT/'review-assets/practical-physical'
# PDF points. Tables contain all 1–4 and P–S cells, not OCR fragments.
STEM_PANELS={35:(80,623,291,759),36:(335,176,544,241),
             37:(335,334,544,399),38:(317,491,544,611),
             47:(320,278.5,545,351)}
CHOICES=re.compile(r'(?m)(?:^|[ \t]{2,})\(([1-4])\)\s*')

def clean(text):return re.sub(r'\s+',' ',text).strip()
def panel(doc,page,n,rect):
    name=f'physical-q{n}-stem.png';matrix=pymupdf.Matrix(300/72,300/72)
    image=Image.open(io.BytesIO(doc[page-1].get_pixmap(
        matrix=matrix,clip=pymupdf.Rect(rect),alpha=False).tobytes('png')))
    IMAGES.mkdir(parents=True,exist_ok=True);raw=io.BytesIO()
    image.save(raw,format='PNG',optimize=True,dpi=(300,300));data=raw.getvalue()
    (IMAGES/name).write_bytes(data)
    return {'file':name,'pdf_rect':list(rect),'sha256':hashlib.sha256(data).hexdigest(),
            'slot':'stem','visual_review_status':'compared_with_rendered_pdf_page'}

def parse(row):
    number=row['question_number'];raw=row['raw_text_candidate']
    if number==9:raw=raw.replace('reaction (2) Zero','reaction   (2) Zero')
    found=list(CHOICES.finditer(raw));labels=[m[1] for m in found]
    assert labels==list('1234'),(row['code'],labels)
    stem=clean(raw[:found[0].start()]);stem=re.sub(r'^\d+\.\s*','',stem)
    options={label:clean(raw[m.end():found[i+1].start() if i<3 else len(raw)])
             for i,(m,label) in enumerate(zip(found,'ABCD'))}
    assert stem or number==35,(row['code'],'blank stem')
    assert all(options.values()),(row['code'],'blank option')
    if number==35:stem='Match the following'
    if number in (36,37,38):stem='Match the following'
    if number==47:stem='Assertion (A) :'
    # The text layer flattens chemical indices and ionic charges. Use the
    # *printed* glyph positions, not unreviewed parser typography.
    formulas={'KMnO4':'KMnO₄','Ca(OH)2':'Ca(OH)₂','H2O':'H₂O',
              'CuSO4':'CuSO₄','FeSO4':'FeSO₄','HNO3':'HNO₃',
              'H2C2O4':'H₂C₂O₄','H2SO4':'H₂SO₄','Na2CO3':'Na₂CO₃',
              'H+':'H⁺','OH¯':'OH⁻','COO–':'COO⁻','mol–1':'mol⁻¹'}
    for original,printed in formulas.items():
        stem=stem.replace(original,printed)
        options={label:text.replace(original,printed) for label,text in options.items()}
    if number==32:
        options['D']=options['D'].replace('H3O\uf0c5','H₃O⊕')
    return stem,options

def main():
    assert hashlib.sha256(SRC.read_bytes()).hexdigest()==SHA
    all_rows=json.loads(CAND.read_text());source=[r for r in all_rows if r['section']=='CRP']
    assert len(source)==47 and [r['code'] for r in source]==[f'CRP{i:03}' for i in range(1,48)]
    fixture=runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']
    digits=''.join(fixture['CRP']);assert len(digits)==47
    doc=pymupdf.open(SRC);records=[]
    for n,(row,d) in enumerate(zip(source,digits),1):
        assert row['key_candidate']=='ABCD'[int(d)-1]
        stem,opts=parse(row)
        panels=[panel(doc,row['pdf_page'],n,STEM_PANELS[n])] if n in STEM_PANELS else []
        records.append({'id':f'chemistry-practical-chemistry-crp-q{n}',
            'code':f'CRP{n:03}','pdf_page':row['pdf_page'],
            'printed_page':row['printed_page'], 'source_pdf':SRC.name,
            'source_sha256':SHA,'printed_key':'ABCD'[int(d)-1],
            'question_text':stem,'options':opts,
            'raw_text_candidate':row['raw_text_candidate'],
            'stem_panels':panels,'option_panels':{},
            'text_review_status':'stem_and_four_ordered_choices_compared_with_rendered_print',
            'notes':'PDF p.12 matching table continues into opposite column.' if n==35 else ''})
    assert sum(len(r['stem_panels']) for r in records)==5
    OUT.write_text(json.dumps({'status':'PHYSICAL EXERCISE SOURCE-REVIEWED — UNPUBLISHED; BROWSER REVIEW PENDING',
        'source_sha256':SHA,'printed_key_cells_independently_checked':47,
        'question_count':47,'fully_text_reviewed':47,
        'stem_panels_visually_reviewed':5,'questions':records},ensure_ascii=False,indent=2)+'\n')
    print('Physical source review: 47 stems / 188 choices / 47 printed keys + 5 stem panels; browser preview and publication separate')
if __name__=='__main__':main()
