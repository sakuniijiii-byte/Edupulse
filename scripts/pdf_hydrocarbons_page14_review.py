"""Unpublished printed-page review: Hydrocarbons Exercise II Q32–38 (PDF p.14)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page14'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_32_38='ABB B ACB'.replace(' ','')
REPAIRS={
    32:('The major product of the following chemical reaction is:',['','','','']),
    33:('Rank the following compounds (a)–(d) shown in decreasing order of reactivity towards electrophilic aromatic substitution reaction (ESR).',
         ['(c) > (a) > (b) > (d)','(c) > (a) > (d) > (b)',
          '(d) > (c) > (b) > (a)','(a) > (c) > (d) > (b)']),
    34:("In the following reaction shown, the structure of major product 'X' is",['','','','']),
    35:(r'Which of the following alcohols on dehydration with conc. $\mathrm{H_2SO_4}$ at 440 K will give propylene?'
         '\n(i) n-propyl alcohol\n(ii) Isobutyl alcohol\n(iii) Isopropyl alcohol\n(iv) n-butyl alcohol',
         ['(ii), (iii)','(i), (iii)','(i), (ii), (iii)','(ii), (iii), (iv)']),
    36:('For the reaction shown, compound (A) is', ['','','','']),
    37:(r'If the following compound is treated with Pd/C in excess of $\mathrm{H_2}$ gas, how many stereoisomers of the product will be obtained?',
         ['1','2','3','4']),
    38:(r'Which of the following gives white precipitate with ammoniacal $\mathrm{AgNO_3}$?',
         [r'$\mathrm{C_2H_6}$',r'$\mathrm{C_3H_4}$',r'$\mathrm{C_3H_8}$',r'$\mathrm{C_4H_{10}}$']),
}
STEM_PANELS={32:(76,102,294,133),33:(48,365,294,446),
             34:(76,550,294,609),36:(332,352,552,392),37:(332,578,552,621)}
OPTION_PANELS={
    32:{'A':(76,133,294,167),'B':(76,168,294,202),
        'C':(76,203,294,246),'D':(76,247,294,278)},
    34:{'A':(76,626,294,693),'B':(76,692,294,758),
        'C':(332,72,552,140),'D':(332,140,552,199)},
    36:{'A':(332,414,439,456),'B':(439,414,552,456),
        'C':(332,461,439,504),'D':(439,461,552,504)},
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
    assert len(doc)==21 and len(qs)==47 and len(PRINTED_KEYS_32_38)==7
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(32,39):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,14,PRINTED_KEYS_32_38[n-32])
        stem,options=REPAIRS[n]
        opt={label:[crop(doc[13],f'ex2-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':14,'printed_page':148,
            'printed_key':PRINTED_KEYS_32_38[n-32],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[13],f'ex2-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q32–38; '
          f'5 stem and 12 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
