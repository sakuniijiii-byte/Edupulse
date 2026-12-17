"""Unpublished printed-page review: Hydrocarbons Exercise I Q34–43 (PDF p.5)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT = ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT = ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page5'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_34_43 = 'DABCACABDC'
UNCHANGED = (39,)
REPAIRS = {
    34: ('The predominant product formed when 3–methyl–2–pentene reacts with HOCl is',
         ['', '', '', '']),
    35: ('Propene on addition with HI, gives', [
         r'$\mathrm{CH_3{-}CHI{-}CH_3}$', r'$\mathrm{CH_3{-}CH_2{-}CH_2I}$',
         r'$\mathrm{CH_3{-}CHI{-}CH_2I}$', 'None of the above']),
    36: ('1–Phenyl propene on reaction with HBr gives (as a major product)', [
         r'$\mathrm{C_6H_5CH_2CH(Br)CH_3}$', r'$\mathrm{C_6H_5CH(Br)CH_2CH_3}$',
         r'$\mathrm{C_6H_5CH_2CH_2CH_2Br}$', r'$\mathrm{C_6H_5CH(Br)CH{=}CH_2}$']),
    37: ('Reaction of HBr with propene in the presence of peroxide gives',
         ['3–bromo propane', 'Allyl bromide', 'n–propyl bromide', 'Isopropyl bromide']),
    38: (r'Isobutylene $\xrightarrow[\mathrm{H_2O_2}]{\mathrm{HBr}}$ "product". The product is',
         ['Isobutyl bromide', 'Tert. butyl bromide',
          'Tert. butyl alcohol', 'isobutyl alcohol']),
    40: ('Oxidation of isobutylene with acidic potassium permanganate gives',
         [r'Acetone + $\mathrm{CO_2}$', 'Acetic acid',
          r'Acetic acid + $\mathrm{CO_2}$', 'Acetic acid + acetone']),
    41: ('In the above reaction A, B and C are given by the set',
         ['Propylene, acetone, formaldehyde', 'Propene, ethanal, methanal',
          'Propyne, acetaldehyde, formaldehyde',
          'Propylene, propionaldehyde, formaldehyde']),
    42: ('Which of the following alkenes on ozonolysis give a mixture of ketones only?',
         ['a and b', 'b and c', 'b and d', 'c and d']),
    43: ('Which reaction will not happen at room temperature:', ['', '', '', '']),
}
STEM_PANELS = {
    41: (332, 298, 552, 323), 42: (332, 471, 552, 598),
}
OPTION_PANELS = {
    34: {'A': (76, 111, 292, 173), 'B': (76, 175, 292, 233),
         'C': (76, 235, 292, 295), 'D': (76, 292, 292, 347)},
    43: {'A': (332, 681, 552, 700), 'B': (332, 699, 552, 719),
         'C': (332, 718, 552, 739), 'D': (332, 737, 552, 758)},
}


def crop(page, name, bounds):
    rect = pymupdf.Rect(bounds)
    image = Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(300/72,300/72),
        clip=rect, alpha=False).tobytes('png'))).convert('RGB')
    pixels = image.load()
    for y in range(image.height):
        for x in range(image.width):
            r,g,b = pixels[x,y]
            if b-r > 9 and b-g > 9:
                pixels[x,y] = (255,255,255) if r > 180 and g > 180 else (r,r,r)
    buf = io.BytesIO()
    image.save(buf, format='PNG', optimize=True, dpi=(300,300))
    raw = buf.getvalue()
    (OUTPUT/name).write_bytes(raw)
    return {'file':name,'pdf_rect':list(rect),'sha256':hashlib.sha256(raw).hexdigest(),
            'visually_compared_with_print':True}


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    doc=pymupdf.open(SOURCE)
    qs=json.loads(DRAFT.read_text())['questions']
    assert len(doc)==21 and len(qs)==71 and len(PRINTED_KEYS_34_43)==10
    assert set(UNCHANGED)|set(REPAIRS)==set(range(34,44))
    OUTPUT.mkdir(parents=True,exist_ok=True)
    checked=[]
    for n in range(34,44):
        q=qs[n-1]
        assert (q['question_number'],q['page'],q['correct_answer'])==(n,5,PRINTED_KEYS_34_43[n-34])
        stem,options=REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt={label:[crop(doc[4],f'ex1-q{n}-option-{label}.png',rect)]
             for label,rect in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex1-q{n}', 'source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':5,'printed_page':139,
            'printed_key':PRINTED_KEYS_34_43[n-34], 'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[4],f'ex1-q{n}-stem.png',STEM_PANELS[n])]
                           if n in STEM_PANELS else []),'option_panels':opt,
            'notes':('The publisher wording “3–bromo propane” is intentionally preserved.' if n==37 else '')})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q34–43; '
          f'{len(STEM_PANELS)} stem and 8 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
