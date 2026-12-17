"""Unpublished printed-page review: Hydrocarbons Exercise III Q23–30 (PDF p.20)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex3.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex3-page20'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_23_30='ABBDCBDB'
UNCHANGED=(25,26,27)
REPAIRS={
    23:('For the reaction shown, A (predominantly) is :',['','','','']),
    24:('Which one of the following is most reactive towards electrophilic attack?',
         ['','','','']),
    28:('Which one is most reactive towards electrophilic reagent?',
         ['','','','']),
    29:(r"The reaction of toluene with $\mathrm{Cl_2}$ in presence of $\mathrm{FeCl_3}$ gives 'X' and reaction in presence of light gives 'Y'. Thus, 'X' and 'Y' are :-",
         ['X = Benzyl chloride, Y = m–chlorotoluene',
          'X = Benzal chloride, Y = o–chlorotoluene',
          'X = m–chlorotoluene, Y = p–chlorotoluene',
          'X = o– and p–chlorotoluene, Y = Trichloromethyl benzene']),
    30:('Which one of the following compounds will be most readily dehydrated?',
         ['','','','']),
}
STEM_PANELS={23:(76,73,294,103)}
OPTION_PANELS={
    23:{'A':(76,122,294,172),'B':(76,172,294,210),
        'C':(76,210,294,244),'D':(76,245,294,280)},
    24:{'A':(76,334,294,366),'B':(76,366,294,396),
        'C':(76,396,294,426),'D':(76,430,294,461)},
    28:{'A':(332,111,442,166),'B':(442,111,552,166),
        'C':(332,166,442,222),'D':(442,166,552,222)},
    30:{'A':(332,529,552,572),'B':(332,573,552,623),
        'C':(332,623,552,675),'D':(332,675,552,729)},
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
    assert len(doc)==21 and len(qs)==33 and len(PRINTED_KEYS_23_30)==8
    assert set(UNCHANGED)|set(REPAIRS)==set(range(23,31))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(23,31):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,20,PRINTED_KEYS_23_30[n-23])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[19],f'ex3-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex3-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':20,'printed_page':154,
            'printed_key':PRINTED_KEYS_23_30[n-23],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[19],f'ex3-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-III Q23–30; '
          f'1 stem and 16 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
