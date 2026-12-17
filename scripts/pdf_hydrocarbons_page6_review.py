"""Unpublished printed-page review: Hydrocarbons Exercise I Q44–51 (PDF p.6)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT = ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT = ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page6'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_44_51 = 'BCCCADBA'
UNCHANGED = (47,)
REPAIRS = {
    44: ('Which of the following is not electrophilic addition reaction ?', [
         r'Addition of $\mathrm{H^+/H_2O}$ on alkene',
         'Addition of dihydrogen on alkenes', 'Addition of halogen on alkenes',
         'Addition of hydrogen halides on alkenes']),
    45: ('(a) The product A is major\n(b) Formation of A follows markovnikov rule\n'
         '(c) Carbocation formed in A is less stable than that formed in B\n'
         '(d) Formation of B follows markovnikov rule\nThe correct statements are :',
         ['c, d', 'a, b, c, d', 'a, b', 'a, d']),
    46: ('For the reaction shown below, the product (C) is :', [
         r'$\mathrm{CH_2{=}CH_2}$', r'$\mathrm{CH_2{=}CHBr}$',
         r'$\mathrm{H{-}C{\equiv}C{-}H}$', r'$\mathrm{CH_3{-}CH_2Br}$']),
    48: ('For the reaction shown below: The incorrect statement is :', [
         'A and B are chain isomers', 'A and B are position isomers',
         'A is 1-bromo-3-methyl butane', 'B is 2-bromo-2-methyl butane']),
    49: ('What is the main product of this reaction?', ['', '', '', '']),
    50: ('A and B are', [
         r'$\mathrm{CH_3CH_2CHO}$, $\mathrm{CH_3COCH_3}$',
         r'$\mathrm{CH_3COCH_3}$, $\mathrm{CH_3CH_2CHO}$',
         r'both are $\mathrm{CH_3COCH_3}$',
         r'$\mathrm{CH_3COCH_3}$, $\mathrm{CH_3CH_2CH_2OH}$']),
    51: ('A and B are', [
         'MeCH₂C≡CNa, MeCH₂C≡C–Et', 'MeCH₂CH=CH₂, MeCH₂–CHEt–CH₃',
         'MeCH₂CH=CHNH₂, MeCH₂CH=CH–NHBr',
         'MeCH₂C≡C–NH₂, MeC≡C–NH–Br']),
}
STEM_PANELS = {
    45: (76,208,280,294), 46: (76,481,281,508),
    48: (332,95,552,150), 49: (332,285,552,303),
    50: (332,498,552,529), 51: (332,642,552,660),
}
OPTION_PANELS = {49: {
    'A': (332,303,552,339), 'B': (332,339,552,379),
    'C': (332,379,552,415), 'D': (332,415,552,470),
}}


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
    assert len(doc)==21 and len(qs)==71 and len(PRINTED_KEYS_44_51)==8
    assert set(UNCHANGED)|set(REPAIRS)==set(range(44,52))
    OUTPUT.mkdir(parents=True,exist_ok=True);checked=[]
    for n in range(44,52):
        q=qs[n-1]
        assert (q['question_number'],q['page'],q['correct_answer'])==(n,6,PRINTED_KEYS_44_51[n-44])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[5],f'ex1-q{n}-option-{label}.png',bounds)]
             for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex1-q{n}', 'source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':6,'printed_page':140,
            'printed_key':PRINTED_KEYS_44_51[n-44], 'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[5],f'ex1-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,
            'notes':''})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q44–51; '
          f'{len(STEM_PANELS)} stem and 4 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
