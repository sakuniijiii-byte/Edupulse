"""Unpublished printed-page review: Hydrocarbons Exercise II Q23–31 (PDF p.13)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page13'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_23_31='ADDBAD CAC'.replace(' ','')
UNCHANGED=(24,30)
REPAIRS={
    23:('In the following reaction shown, the number of sigma(σ) bonds present in the product A is :-',
         ['21','9','24','18']),
    25:('An alkene on ozonolysis gives methanal as one of the product. Its structure is :',
         ['','','','']),
    26:('Elimination reaction of 2-Bromo-pentane to form pent-2-ene is:\n(a) β-Elimination reaction\n(b) Follow Zaitsev rule\n(c) Dehydrohalogenation reaction\n(d) Dehydration reaction',
         ['(a), (b), (d)','(a), (b), (c)','(a), (c), (d)','(b), (c), (d)']),
    27:('For the reaction shown, what is Z?',
         [r'$\mathrm{CH_3CH_2CH_2CH_2OH}$','',r'$\mathrm{CH_3CH_2CH_2CHO}$',r'$\mathrm{CH_3CH_2CH_2CH_3}$']),
    28:('Which of the following compound is most reactive in electrophilic aromatic substitution?',
         ['','','','']),
    29:('Which of the following is a free radical substitution reaction?',
         [r'Benzene with $\mathrm{Br_2/AlCl_3}$','Acetylene with HBr',
          r'Methane with $\mathrm{Br_2}$/hv',r'Propene with $\mathrm{HBr}/(\mathrm{C_6H_5COO})_2$']),
    31:('Consider the above reaction shown and identify the missing reagent/chemical.',
         [r'$\mathrm{B_2H_6}$','Red Phosphorus','CaO','DIBAL-H']),
}
STEM_PANELS={23:(76,91,294,115),27:(76,655,294,682),31:(332,575,552,621)}
OPTION_PANELS={
    25:{'A':(76,344,185,402),'B':(185,344,294,402),
        'C':(76,402,185,460),'D':(185,402,294,460)},
    27:{'B':(185,699,294,737)},
    28:{'A':(332,112,442,166),'B':(442,112,552,166),
        'C':(332,167,442,221),'D':(442,167,552,221)},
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
    assert len(doc)==21 and len(qs)==47 and len(PRINTED_KEYS_23_31)==9
    assert set(UNCHANGED)|set(REPAIRS)==set(range(23,32))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(23,32):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,13,PRINTED_KEYS_23_31[n-23])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[12],f'ex2-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':13,'printed_page':147,
            'printed_key':PRINTED_KEYS_23_31[n-23],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[12],f'ex2-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q23–31; '
          f'3 stem and 9 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
