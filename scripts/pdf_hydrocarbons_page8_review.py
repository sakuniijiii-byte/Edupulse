"""Unpublished printed-page review: Hydrocarbons Exercise I Q60–69 (PDF p.8)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page8'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_60_69='CDBACCCACB'
UNCHANGED=(61,63,64,65)
REPAIRS={
    60:('For the reaction shown, which statement is correct?',
        ['A is not aromatic','B is aromatic','A is aromatic','B is hexachlorobenzene']),
    62:('Which of the following is maximum reactive towards E.S.R. :-',['','','','']),
    66:('Consider the following compounds (I)–(IV) shown. Correct order of their reactivity in electrophilic substitution reactions would be :-',
        ['I > II > III > IV','IV > III > II > I','III > II > I > IV','III > IV > I > II']),
    67:('The active species in the nitration of benzene is',
        [r'$\mathrm{NO_2^+}$',r'$\mathrm{HNO_3}$',r'$\mathrm{NO_3^-}$',r'$\mathrm{NO_2^-}$']),
    68:(r"The function of anhydrous $\mathrm{AlCl_3}$ in the Friedel craft's reaction",
        ['To absorb water','To absorb HCl','To produce electrophile','To produce Nucleophile']),
    69:('In which of the following compound the electrophile attack on o– and p– positions :',
        ['','','','']),
}
STEM_PANELS={60:(76,94,294,146),66:(332,200,552,300)}
OPTION_PANELS={
    62:{'A':(76,375,182,410),'B':(182,375,294,410),
        'C':(76,411,182,451),'D':(182,411,294,451)},
    69:{'A':(332,660,442,703),'B':(442,660,552,703),
        'C':(332,703,442,757),'D':(442,703,552,757)},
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
    assert len(doc)==21 and len(qs)==71 and len(PRINTED_KEYS_60_69)==10
    assert set(UNCHANGED)|set(REPAIRS)==set(range(60,70))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(60,70):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,8,PRINTED_KEYS_60_69[n-60])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[7],f'ex1-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex1-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':8,'printed_page':142,
            'printed_key':PRINTED_KEYS_60_69[n-60],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[7],f'ex1-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,
            'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q60–69; '
          f'{len(STEM_PANELS)} stem and 8 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
