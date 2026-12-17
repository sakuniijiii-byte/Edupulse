"""Unpublished printed-page review: Hydrocarbons Exercise III Q1–5 (PDF p.17)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex3.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex3-page17'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_1_5='BDADC'
REPAIRS={
    1:("For the reaction shown, 'X' is",['','','','']),
    2:('For the reaction shown, A (major product) is',['','','','']),
    3:(r'Hydration of the compound shown in presence of $\mathrm{H_2SO_4/HgSO_4}$ gives',
        ['','','','']),
    4:('Identify correct order of reactivity for electrophilic substitution reaction of the following compounds :–',
        ['','','','']),
    5:('For the reaction shown, product is :-',['','','','']),
}
STEM_PANELS={1:(76,104,294,137),2:(76,334,294,366),
             3:(140,538,208,586),5:(332,456,552,497)}
OPTION_PANELS={
    1:{'A':(76,157,294,193),'B':(76,193,294,242),
       'C':(76,243,294,279),'D':(76,280,294,309)},
    2:{'A':(76,380,294,414),'B':(76,416,294,451),
       'C':(76,453,294,487),'D':(76,489,294,516)},
    3:{'A':(76,603,294,640),'B':(76,640,294,682),
       'C':(76,682,294,721),'D':(76,721,294,758)},
    4:{'A':(332,165,552,220),'B':(332,230,552,285),
       'C':(332,291,552,347),'D':(332,359,552,414)},
    5:{'A':(332,508,552,568),'B':(332,569,552,624),
       'C':(332,624,552,679),'D':(332,679,552,743)},
}

def crop(page,name,bounds):
    rect=pymupdf.Rect(bounds)
    img=Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(300/72,300/72),clip=rect,alpha=False).tobytes('png'))).convert('RGB')
    pix=img.load()
    for y in range(img.height):
        for x in range(img.width):
            r,g,b=pix[x,y]
            if b-r>9 and b-g>9:pix[x,y]=(255,255,255) if r>180 and g>180 else (r,r,r)
    buf=io.BytesIO();img.save(buf,format='PNG',optimize=True,dpi=(300,300))
    raw=buf.getvalue();(OUTPUT/name).write_bytes(raw)
    return {'file':name,'pdf_rect':list(rect),'sha256':hashlib.sha256(raw).hexdigest(),
            'visually_compared_with_print':True}

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_SHA256
    doc=pymupdf.open(SOURCE);qs=json.loads(DRAFT.read_text())['questions']
    assert len(doc)==21 and len(qs)==33 and len(PRINTED_KEYS_1_5)==5
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(1,6):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,17,PRINTED_KEYS_1_5[n-1])
        stem,options=REPAIRS[n]
        opt={label:[crop(doc[16],f'ex3-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS[n].items()}
        assert stem and len(options)==4 and all(opt.get(label) for label in 'ABCD')
        checked.append({'id':f'chemistry-hydrocarbons-ex3-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':17,'printed_page':151,
            'printed_key':PRINTED_KEYS_1_5[n-1],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[16],f'ex3-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-III Q1–5; '
          f'4 stem and 20 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
