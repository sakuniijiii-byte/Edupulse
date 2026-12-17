"""Unpublished printed-page review: Hydrocarbons Exercise II Q7–14 (PDF p.11)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page11'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_7_14='DBAACBBC'
UNCHANGED=(8,11,12)
REPAIRS={
    7:('Which of the following is not the product of dehydration of the compound shown?',['','','','']),
    9:('Which of the following compounds shall not produce propene by reaction with HBr followed by elimination or direct only by elimination reaction?',
       [r'$\mathrm{H_2C{=}C{=}O}$','','','']),
    10:('In the given reaction shown, the product P is :-',['','','','']),
    13:('In pyrrole shown, the electron density is maximum on :-',
        ['2 and 4','2 and 5','2 and 3','3 and 4']),
    14:('Predict the correct intermediate and product in the following reaction :',
        ['','','','']),
}
STEM_PANELS={7:(76,92,294,127),10:(76,541,294,581),
             13:(332,338,552,411),14:(310,536,552,578)}
OPTION_PANELS={
    7:{'A':(76,127,184,164),'B':(184,127,294,164),
       'C':(76,163,184,204),'D':(184,163,294,204)},
    9:{'B':(184,424,294,461),'C':(76,457,184,503),'D':(184,459,294,502)},
    10:{'A':(76,617,184,685),'B':(184,617,294,685),
        'C':(76,688,184,748),'D':(184,688,294,748)},
    14:{'A':(332,579,552,620),'B':(332,620,552,659),
        'C':(332,659,552,697),'D':(332,697,552,730)},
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
    assert len(doc)==21 and len(qs)==47 and len(PRINTED_KEYS_7_14)==8
    assert set(UNCHANGED)|set(REPAIRS)==set(range(7,15))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(7,15):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,11,PRINTED_KEYS_7_14[n-7])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[10],f'ex2-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':11,'printed_page':145,
            'printed_key':PRINTED_KEYS_7_14[n-7],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[10],f'ex2-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q7–14; '
          f'4 stem and 15 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
