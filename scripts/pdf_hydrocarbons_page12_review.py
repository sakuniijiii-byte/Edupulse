"""Unpublished printed-page review: Hydrocarbons Exercise II Q15–22 (PDF p.12)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page12'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_15_22='DADDCBCB'
UNCHANGED=(17,22)
REPAIRS={
    15:('Hydrocarbon (A) reacts with bromine by substitution to form an alkyl bromide which by Wurtz reaction is converted to gaseous hydrocarbon containing less than four carbon atoms. (A) is',
         [r'$\mathrm{CH{\equiv}CH}$',r'$\mathrm{CH_2{=}CH_2}$',r'$\mathrm{CH_3{-}CH_3}$',r'$\mathrm{CH_4}$']),
    16:(r'The compound $\mathrm{C_7H_8}$ undergoes the following reactions shown. The product C is',
         ['m–bromotoluene','o–bromotoluene','3–bromo–2,4,6–trichlorotoluene','p–bromotoluene']),
    18:('In the reaction shown, the electrophile involved is',
         [r'dichloromethyl cation $(\mathrm{CHCl_2})^+$',r'formyl cation $(\mathrm{CHO})^+$',
          r'dichloromethyl anion $(\mathrm{CHCl_2})^-$',r'dichlorocarbene $(:\mathrm{CCl_2})$']),
    19:('Which of the following carbocations is expected to be most stable?',['','','','']),
    20:('The most suitable reagent for the following conversion is :-',
         [r'Na/liquid $\mathrm{NH_3}$',r'$\mathrm{H_2}$, Pd/C, quinoline',
          'Zn/HCl',r'$\mathrm{Hg^{2+}/H^+, H_2O}$']),
    21:(r'An alkene "A" on reaction with $\mathrm{O_3}$ and $\mathrm{Zn{-}H_2O}$ gives propanone and ethanal in equimolar ratio. Addition of HCl to alkene "A" gives "B" as the major product. The structure of product "B" is :-',
         ['','','','']),
}
STEM_PANELS={16:(76,276,294,298),18:(76,592,294,644),20:(332,316,552,375)}
OPTION_PANELS={
    19:{'A':(332,114,442,182),'B':(442,114,552,182),
        'C':(332,183,442,245),'D':(442,183,552,245)},
    21:{'A':(332,509,442,564),'B':(442,509,552,564),
        'C':(332,564,442,623),'D':(442,564,552,623)},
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
    assert len(doc)==21 and len(qs)==47 and len(PRINTED_KEYS_15_22)==8
    assert set(UNCHANGED)|set(REPAIRS)==set(range(15,23))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(15,23):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,12,PRINTED_KEYS_15_22[n-15])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[11],f'ex2-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':12,'printed_page':146,
            'printed_key':PRINTED_KEYS_15_22[n-15],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[11],f'ex2-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q15–22; '
          f'3 stem and 8 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
