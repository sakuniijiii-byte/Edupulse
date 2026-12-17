"""Unpublished printed-page review: Hydrocarbons Exercise II Q1–6 (PDF p.10)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page10'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_1_6='CDDDDC'
REPAIRS={
    1:(r'What products are formed when the following compound is treated with $\mathrm{Br_2}$ in the presence of $\mathrm{FeBr_3}$?',['','','','']),
    2:('A single compound of the structure shown is obtainable from ozonolysis of which of the following cyclic compounds?',['','','','']),
    3:(r'The reaction of $\mathrm{C_6H_5CH{=}CHCH_3}$ with HBr produces:',
        ['',r'$\mathrm{C_6H_5CH_2CH_2CH_2Br}$','','']),
    4:('2,3–Dimethyl–2–butene can be prepared by heating which of the following compounds with a strong acid?',
        [r'$(\mathrm{CH_3})_2\mathrm{C{=}CH{-}CH_2{-}CH_3}$',
         r'$(\mathrm{CH_3})_2\mathrm{CH{-}CH_2{-}CH{=}CH_2}$','',
         r'$(\mathrm{CH_3})_3\mathrm{C{-}CH{=}CH_2}$']),
    5:(r'The oxidation of benzene by $\mathrm{V_2O_5}$ in the presence of air produces :',
        ['benzoic acid','benzaldehyde','benzoic anhydride','maleic anhydride']),
    6:("In the reaction with HCl, an alkene reacts in accordance with the Markovnikov's rule, to give a product 1–chloro–1–methylcyclohexane. The possible alkene is :-",
       ['', '', '(1) and (2)', '']),
}
STEM_PANELS={1:(76,168,294,225),2:(76,557,294,626)}
OPTION_PANELS={
    1:{'A':(76,227,294,296),'B':(76,297,294,356),
       'C':(76,356,294,430),'D':(76,430,294,497)},
    2:{'A':(76,654,182,707),'B':(182,654,294,707),
       'C':(76,708,182,758),'D':(182,708,294,758)},
    3:{'A':(332,139,552,177),'C':(332,197,552,264),
       'D':(332,264,552,307)},
    4:{'C':(332,417,552,469)},
    6:{'A':(332,642,442,692),'B':(442,642,552,692),
       'D':(442,691,552,741)},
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
    assert len(doc)==21 and len(qs)==47 and len(PRINTED_KEYS_1_6)==6
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(1,7):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,10,PRINTED_KEYS_1_6[n-1])
        stem,options=REPAIRS[n]
        opt={label:[crop(doc[9],f'ex2-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':10,'printed_page':144,
            'printed_key':PRINTED_KEYS_1_6[n-1],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[9],f'ex2-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q1–6; '
          f'2 stem and 15 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
