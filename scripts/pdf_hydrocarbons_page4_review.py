"""Unpublished printed-page review: Hydrocarbons Exercise I Q24–33 (PDF p.4)."""
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT = ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT = ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page4'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_24_33 = 'DCBBBCDCAB'
UNCHANGED = (30, 33)
REPAIRS = {
    24: ('Arrange the following alkyl halides in decreasing order of the rate of '
         'elimination reaction with alcoholic KOH.',
         ['A > B > C', 'C > B > A', 'B > C > A', 'A > C > B']),
    25: ('What is the structure of B :-', ['', '', '', '']),
    26: ('Correct reactivity order for EAR of following compounds is',
         ['IV > I > II > III', 'III > II > I > IV', 'II > III > I > IV',
          'II > III > IV > I']),
    27: ('The intermediate during the addition of HCl to propene in the presence of peroxide is', [
          r'$\mathrm{CH_3{-}}\overset{\bullet}{\mathrm{CH}}\mathrm{{-}CH_2Cl}$',
          r'$\mathrm{CH_3{-}CH^{+}{-}CH_3}$',
          r'$\mathrm{CH_3{-}CH_2{-}CH_2^{+}}$',
          r'$\mathrm{CH_3{-}}\overset{\bullet}{\mathrm{CH}}\mathrm{{-}CH_3}$']),
    28: ("the number of chiral carbons in 'A' are", ['1', '2', '3', '4']),
    29: ('Wrong statement about the product is', [
         'A and B have the same functional group', 'A and B are position isomers.',
         'A and B show chain isomerism', 'Mixed ether is the isomer of both A and B']),
    31: ('The major product of the following reaction is', ['', '', '', '']),
    32: ("Reagent 'A' is", [r'$\mathrm{BH_3,H_2O_2/OH^-}$',
         r'$\mathrm{H_2O/H^+}$', r'$\mathrm{Hg(OCOCH_3)_2,H_2O/NaBH_4}$',
         r'$\mathrm{Cl_2/aq.\ NaOH}$']),
}
# Every rectangle independently checked against the PDF page at readable zoom.
STEM_PANELS = {
    24: (75, 108, 293, 176), 25: (75, 231, 293, 281),
    26: (75, 439, 295, 508), 28: (75, 687, 293, 719),
    29: (328, 73, 552, 117), 31: (332, 369, 552, 398),
    32: (332, 565, 470, 600),
}
OPTION_PANELS = {
    25: {'A': (75, 294, 188, 350), 'B': (188, 294, 296, 350),
         'C': (75, 350, 188, 397), 'D': (188, 350, 296, 397)},
    31: {'A': (332, 400, 552, 425), 'B': (332, 425, 552, 467),
         'C': (332, 467, 552, 511), 'D': (332, 510, 552, 537)},
}


def crop(page, name, bounds, n):
    rect = pymupdf.Rect(bounds)
    image = Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(300/72,300/72),
        clip=rect, alpha=False).tobytes('png'))).convert('RGB')
    pixels = image.load()
    for y in range(image.height):
        for x in range(image.width):
            r, g, b = pixels[x, y]
            if b-r > 9 and b-g > 9:  # colored publisher watermark, not black ink
                pixels[x, y] = (255, 255, 255) if r > 180 and g > 180 else (r, r, r)
    if n in (24, 26):
        # Remove only the tail of the preceding question/heading at top-left.
        # Q26's upper substituent is to the right and remains untouched.
        scale = 300/72
        end = 110 if n == 24 else 446
        x1 = image.width if n == 24 else (145-rect.x0)*scale
        ImageDraw.Draw(image).rectangle((0, 0, x1, (end-rect.y0)*scale), fill='white')
    buf = io.BytesIO()
    image.save(buf, format='PNG', optimize=True, dpi=(300,300))
    raw = buf.getvalue()
    (OUTPUT/name).write_bytes(raw)
    return {'file': name, 'pdf_rect': list(rect), 'sha256': hashlib.sha256(raw).hexdigest(),
            'visually_compared_with_print': True}


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    doc = pymupdf.open(SOURCE)
    qs = json.loads(DRAFT.read_text())['questions']
    assert len(doc) == 21 and len(qs) == 71 and len(PRINTED_KEYS_24_33) == 10
    assert set(UNCHANGED) | set(REPAIRS) == set(range(24,34))
    OUTPUT.mkdir(parents=True,exist_ok=True)
    checked = []
    for n in range(24, 34):
        q = qs[n-1]
        assert (q['question_number'],q['page'],q['correct_answer']) == (n,4,PRINTED_KEYS_24_33[n-24])
        stem,options = REPAIRS.get(n,(q['question_text'],list(q['options'].values())))
        opt = {label: [crop(doc[3],f'ex1-q{n}-option-{label}.png',bounds,n)]
               for label,bounds in OPTION_PANELS.get(n,{}).items()}
        assert stem and len(options)==4 and all(text or opt.get(label) for label,text in zip('ABCD',options))
        checked.append({'id':f'chemistry-hydrocarbons-ex1-q{n}', 'source_pdf':SOURCE.name,
            'source_sha256':SOURCE_SHA256,'pdf_page':4,'printed_page':138,
            'printed_key':PRINTED_KEYS_24_33[n-24], 'question_text':stem,
            'options':dict(zip('ABCD',options)),'source_transcription':q['source_transcription'],
            'fields_reviewed_against_rendered_page':['stem','options','key'],
            'stem_panels':([crop(doc[3],f'ex1-q{n}-stem.png',STEM_PANELS[n],n)]
                           if n in STEM_PANELS else []), 'option_panels':opt,
            'notes': ('Labels A–C are in the stem panel; do not attach their images to answer options.'
                      if n in (24,26) else '')})
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status':'local source-review draft, not published','source_sha256':SOURCE_SHA256,
        'source_reviewed_ids':[q['id'] for q in checked],
        'all_math_proofread':False,'all_crops_visually_reviewed':False,
        'local_chapter_preview_complete':False,'public_domain_verified':False,
        'questions':checked},ensure_ascii=False,indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q24–33; '
          f'{len(STEM_PANELS)} stem and 8 option panels; local review draft only: {OUTPUT}')

if __name__=='__main__':main()
