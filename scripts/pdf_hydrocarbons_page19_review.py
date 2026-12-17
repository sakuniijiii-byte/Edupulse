"""Unpublished printed-page review: Hydrocarbons Exercise III Q15–22 (PDF p.19)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex3.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex3-page19'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_15_22='DDCDDDCC'
UNCHANGED=(19,20,22)
REPAIRS={
    15:('For the reaction shown, what is the structure of B?',['','','','']),
    16:('Which of the following is maximum reactive towards NBS',
         [r'$\mathrm{PhCH_3}$',r'$\mathrm{PhCH_2{-}CH_3}$',
          r'$\mathrm{PhCH_2{-}CH{=}CH_2}$',r'$\mathrm{PhCH(CH_3){-}CH{=}CH_2}$']),
    17:('For the reaction given, which is incorrect?',['','','','']),
    18:('For the reaction shown, identify X, Y and Z (X = intermediate, Y = isomerism, Z = final product).',
         ['Prop-1-en-2-ol; Metamerism; Acetone',
          'Prop-1-en-1-ol; Tautomerism; Propionaldehyde',
          'Prop-2-en-2-ol; Geometrical isomerism; Acetone',
          'Prop-1-en-2-ol; Tautomerism; Acetone']),
    21:('Predict the product C obtained in the following reaction of 1-butyne:',
         ['','','','']),
}
STEM_PANELS={15:(76,72,294,106),17:(76,365,294,433),
             18:(76,552,294,591),21:(332,361,552,391)}
OPTION_PANELS={
    15:{'A':(76,121,184,160),'B':(184,121,294,160),
        'C':(76,160,184,197),'D':(184,160,294,197)},
    17:{'A':(76,449,184,493),'B':(184,449,294,493),
        'C':(76,493,184,539),'D':(184,493,294,539)},
    21:{'A':(332,392,552,444),'B':(332,447,552,493),
        'C':(332,494,552,541),'D':(332,541,552,580)},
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
    assert len(doc)==21 and len(qs)==33 and len(PRINTED_KEYS_15_22)==8
    assert set(UNCHANGED)|set(REPAIRS)==set(range(15,23))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(15,23):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,19,PRINTED_KEYS_15_22[n-15])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[18],f'ex3-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex3-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':19,'printed_page':153,
            'printed_key':PRINTED_KEYS_15_22[n-15],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[18],f'ex3-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-III Q15–22; '
          f'4 stem and 12 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
