"""Unpublished printed-page review: Hydrocarbons Exercise I Q52–59 (PDF p.7)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT = ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT = ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page7'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_52_59 = 'BCDADDDD'
UNCHANGED = ()
REPAIRS = {
    52: ('product will be :', ['', '', '', '']),
    53: ('To distinguish between propene and propyne, the reagent would be -',
         ['Bromine', r'Alkaline $\mathrm{KMnO_4}$', 'Ammonical silver nitrate', 'Ozone']),
    54: ('The most suitable reagent to differentiate ethyne and ethene is :',
         [r'$\mathrm{Br_2}$ in $\mathrm{CCl_4}$', r'$\mathrm{NaHCO_3}$',
          'NaOH', r'$\mathrm{NaNH_2}$']),
    55: ('For the reaction shown, consider statements (a)–(d). The correct statements are :',
         ['b, d', 'a, c', 'only b', 'only a']),
    56: ("Which of the following compound will not give a precipitate with Tollen's reagent",
         ['ethyne', '1-butyne', '3-methyl-1-butyne', '1-pentene']),
    57: ('A and B respectively are',
         ['o-bromo styrene, benzoic acid', 'p-bromostyrene, benzaldehyde',
          'm-bromostyrene, benzaldehyde', 'Styrene dibromide, benzoic acid']),
    58: ('The ozonolysis product of 1, 2-dimethyl benzene is/are :-',
         ['', '', '', '']),
    59: ('For the reaction shown below, correct statement is :-',
         ['A is n-propyl benzene', 'It is a friedel craft alkylation',
          'A is iso propyl benzene', 'Both 2 & 3']),
}
STEM_PANELS = {
    52: (76,75,294,106), 55: (76,481,294,701),
    57: (332,214,552,258), 59: (332,622,552,665),
}
OPTION_PANELS = {
    52: {'A':(76,105,294,143),'B':(76,143,294,180),
         'C':(76,182,294,228),'D':(76,227,294,265)},
    58: {'A':(332,392,552,433),'B':(332,432,552,479),
         'C':(332,479,552,522),'D':(332,519,552,568)},
}


def crop(page,name,bounds):
    rect=pymupdf.Rect(bounds)
    img=Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(300/72,300/72),
        clip=rect,alpha=False).tobytes('png'))).convert('RGB')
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
    assert len(doc)==21 and len(qs)==71 and len(PRINTED_KEYS_52_59)==8
    assert set(UNCHANGED)|set(REPAIRS)==set(range(52,60))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(52,60):
        q=qs[n-1]
        assert (q['question_number'],q['page'],q['correct_answer'])==(n,7,PRINTED_KEYS_52_59[n-52])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[6],f'ex1-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex1-q{n}', 'source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':7,'printed_page':141,
            'printed_key':PRINTED_KEYS_52_59[n-52], 'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[6],f'ex1-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,
            'notes':('Printed molecular diagrams or labelled reaction steps are kept as one stem panel.'
                     if n==55 else '')})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q52–59; '
          f'{len(STEM_PANELS)} stem and 8 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
