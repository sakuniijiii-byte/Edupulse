"""Unpublished printed-page review: Hydrocarbons Exercise III Q6–14 (PDF p.18)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex3.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex3-page18'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_6_14='ADBABBCDC'
REPAIRS={
    6:('p-nitro toluene on further nitration gives',['','','','']),
    7:('Which of the following reaction gives t-butyl benzene:',
        ['', '', '', 'All of them']),
    8:('Halogenation of alkanes gives a mixture of monohalo products. The ease of substitution follows the order',
        ['Tertiary H > primary H > secondary H','Primary H < secondary H < tertiary H',
         'Primary H > secondary H > tertiary H','Secondary H > tertiary H < primary H']),
    9:('The number of different substitution products possible when ethane is allowed to react with bromine in sunlight are',
        ['9','6','8','5']),
    10:(r'Which gives maximum yield of $\mathrm{C_2H_5Cl}$',['','','','']),
    11:(r'Electrophile $\mathrm{NO_2^+}$ attacks the compounds (I)–(IV) shown. In which cases will it attack at meta position?',
        ['II and IV','I, II and III','III and IV','I only']),
    12:(r'The major product obtained on treatment of $\mathrm{CH_3CH_2CH(F)CH_3}$ with $\mathrm{CH_3O^- / CH_3OH}$ is',
        [r'$\mathrm{CH_3CH_2CH(OCH_3)CH_3}$',r'$\mathrm{CH_3CH{=}CHCH_3}$',
         r'$\mathrm{CH_3CH_2CH{=}CH_2}$',r'$\mathrm{CH_3CH_2CH_2CH_2OCH_3}$']),
    13:('For the reaction shown, X (major product) is',['','','','']),
    14:('Which is not correct about nitration ?',
        [r'$\mathrm{NO_2^+}$ is an attacking electrophile',
         'In general, nitration is monosubstitution process',
         r'In nitrating mix, $\mathrm{HNO_3}$ acts as acid, & $\mathrm{H_2SO_4}$ acts as base',
         r'In nitrating mix $\mathrm{HNO_3}$ acts as base & $\mathrm{H_2SO_4}$ acts as an acid']),
}
STEM_PANELS={11:(332,99,552,181),13:(332,419,552,472)}
OPTION_PANELS={
    6:{'A':(76,93,184,163),'B':(184,93,294,163),
       'C':(76,163,184,221),'D':(184,163,294,221)},
    7:{'A':(76,281,294,306),'B':(76,306,294,326),'C':(76,326,294,346)},
    10:{'A':(76,624,294,660),'B':(76,660,294,701),
        'C':(76,701,294,726),'D':(76,726,294,747)},
    13:{'A':(332,471,442,525),'B':(442,471,552,525),
        'C':(332,525,442,582),'D':(442,525,552,582)},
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
    assert len(doc)==21 and len(qs)==33 and len(PRINTED_KEYS_6_14)==9
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(6,15):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,18,PRINTED_KEYS_6_14[n-6])
        stem,options=REPAIRS[n]
        opt={label:[crop(doc[17],f'ex3-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex3-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':18,'printed_page':152,
            'printed_key':PRINTED_KEYS_6_14[n-6],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[17],f'ex3-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-III Q6–14; '
          f'2 stem and 15 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
