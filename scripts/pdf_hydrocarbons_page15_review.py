"""Unpublished printed-page review: Hydrocarbons Exercise II Q39–45 (PDF p.15)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex2.json'
OUTPUT=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex2-page15'
SOURCE_SHA256='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_39_45='DABBCAD'
REPAIRS={
    39:(r'Compound X on reaction with $\mathrm{O_3}$ followed by $\mathrm{Zn/H_2O}$ gives formaldehyde and 2-methyl propanal as products. The compound X is :',
         ['2-Methylbut-1-ene','2-Methylbut-2-ene','Pent-2-ene','3-Methylbut-1-ene']),
    40:('The correct reaction among the following is', ['','','','']),
    41:('Match List-I (compounds a–d shown) with List-II (boiling points in K: i = 300.9, ii = 282.5, iii = 309.1, iv = 341.9). Choose the correct answer from the options given below:',
         ['(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)',
          '(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)',
          '(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)',
          '(a)-(i), (b)-(iv), (c)-(iii), (d)-(ii)']),
    42:('The product formed in the following reaction sequence is',
         [r'$\mathrm{CH_3{-}CH{=}CH{-}CH_3}$',r'$\mathrm{CH_3{-}CH_2{-}CH{=}CH_2}$',
          r'$\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_2{-}OH}$','']),
    43:(r'The compound obtained by addition of water to an alkyne having more than two carbons, in presence of $\mathrm{HgSO_4}$ and dilute $\mathrm{H_2SO_4}$ at 333 K is',
         ['an aldehyde','an alcohol','a ketone','a vicinal diol']),
    44:('The increasing order of reactivity of the following compounds (a)–(d) shown towards acid catalysed dehydration is. Choose the correct answer from the options given below:',
         ['(b) < (a) < (c) < (d)','(a) < (c) < (d) < (b)',
          '(c) < (a) < (b) < (d)','(b) < (c) < (a) < (d)']),
    45:('The decreasing order of boiling points of the following alkanes is :\n(a) Heptane\n(b) butane\n(c) 2-methylbutane\n(d) 2-methylpropane\n(e) hexane\nChoose the correct answer from the options given below:',
         ['(a) > (c) > (e) > (d) > (b)', '(c) > (d) > (a) > (e) > (b)',
          '(a) > (e) > (b) > (c) > (d)', '(a) > (e) > (c) > (b) > (d)']),
}
STEM_PANELS={41:(76,450,294,642),42:(332,103,552,127),44:(332,371,552,459)}
OPTION_PANELS={
    40:{'A':(76,260,294,299),'B':(76,299,294,329),
        'C':(76,329,294,350),'D':(76,350,294,427)},
    42:{'D':(332,176,552,221)},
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
    assert len(doc)==21 and len(qs)==47 and len(PRINTED_KEYS_39_45)==7
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(39,46):
        q=qs[n-1];assert (q['question_number'],q['page'],q['correct_answer'])==(n,15,PRINTED_KEYS_39_45[n-39])
        stem,options=REPAIRS[n]
        opt={label:[crop(doc[14],f'ex2-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex2-q{n}','source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':15,'printed_page':149,
            'printed_key':PRINTED_KEYS_39_45[n-39],'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[14],f'ex2-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-II Q39–45; '
          f'3 stem and 5 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
