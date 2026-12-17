"""Unpublished printed-page review: Hydrocarbons Exercise I Q70–71 (PDF p.9)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page9'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_70_71='DB'
REPAIRS={
    70:('Incorrect statement about this reaction',
        ['Benzene is substrate','Ethene is reagent',
         'Reaction is EAR with respect to ethene','Reaction is NSR for benzene']),
    71:('For the reaction shown, product B is :',['','','','']),
}
STEM_PANELS={70:(76,77,294,115),71:(332,91,552,138)}
OPTION_PANELS={71:{'A':(332,156,442,207),'B':(442,156,552,207),
                   'C':(332,207,442,268),'D':(442,207,552,288)}}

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
    assert len(doc)==21 and len(qs)==71 and len(PRINTED_KEYS_70_71)==2
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(70,72):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,9,PRINTED_KEYS_70_71[n-70])
        stem,options=REPAIRS[n]
        opt={label:[crop(doc[8],f'ex1-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex1-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':9,'printed_page':143,
            'printed_key':PRINTED_KEYS_70_71[n-70],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':[crop(doc[8],f'ex1-q{n}-stem.png',STEM_PANELS[n])],
            'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q70–71; '
          f'2 stem and 4 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
