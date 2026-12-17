"""Source-backed, *local-only* review of Hydrocarbons Exercise I PDF p.2 (printed p.136).

This intentionally does NOT publish or modify any Practice bank. Run with
`.venv/bin/python scripts/pdf_hydrocarbons_page2_review.py` after regenerating
an ignored draft with draft-single-pdf.py. The source PDF is not committed.
"""
import hashlib
import json
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw
import io

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT = ROOT / '.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT = ROOT / '.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page2'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
# Independently read from the printed Exercise-I answer grid on PDF p.9.
PRINTED_KEYS_1_15 = 'ACCCDDDACB DCCDA'.replace(' ', '')
# Checked against print at PDF p.2: these six records are correctly segmented
# by the draft parser, including all four separate choices and their ordering.
UNCHANGED = (1, 2, 3, 4, 8, 12)
# Each replacement below was compared to the rendered printed question. Reword
# the drawn compounds of Q7 in accessible text while retaining the complete
# printed line (including its original wording) in the stem image.
REPAIRS = {
    5: ("When ethyl chloride and n-propyl chloride undergoes wurtz reaction which is not obtained",
        ['n-butane', 'n-pentane', 'n-hexane', 'isobutane']),
    6: ("What is 'Q' ?", ['isobutane', 'isopropane', 'tert. butyl chloride', 'propane']),
    7: ('Cyclopentanone can not be converted to cyclopentane by :',
        ['Red P + HI', 'Wollf Kishner reduction', 'Clemmensen reaction', r'$\mathrm{LiAlH_4}$']),
    9: ('Which of the following reactions of methane is incomplete combustion :-', [
        r'$\mathrm{2CH_4+O_2}\xrightarrow[100\,atm]{Cu/523\,K}\mathrm{2CH_3OH}$',
        r'$\mathrm{CH_4+O_2}\xrightarrow{Mo_2O_3}\mathrm{HCHO+H_2O}$',
        r'$\mathrm{CH_4+O_2\rightarrow C(s)+2H_2O(\ell)}$',
        r'$\mathrm{CH_4+2O_2\rightarrow CO_2(g)+2H_2O(\ell)}$',
    ]),
    10: ('Which is correct about Wurtz reaction ?\n(a) It can proceed through free radical mechanism\n'
         '(b) Alkanes having even no. of C-atom can be prepared\n'
         '(c) Sodium in Ammonia is used\n(d) Sodium in dry ether is used',
         ['c, d', 'a, b, d', 'b,c', 'a, b, c, d']),
    11: ('The incorrect statement is :', [
        r'(A) is $\mathrm{C_2H_6}$', '(C) can be 1-butene',
        '(A) and (B) are alkane', '(D) is ethene']),
}
# All coordinates in PDF points. One whole meaningful panel for each reaction or
# conversion; no option markers, unrelated questions or incomplete substituents.
STEM_PANELS = {
    6: (75, 651, 259, 707),
    7: (331, 99, 552, 133),
    11: (332, 550, 552, 616),
}


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256, 'wrong source PDF'
    doc = pymupdf.open(SOURCE)
    assert len(doc) == 21
    source = json.loads(DRAFT.read_text())
    qs = source['questions']
    assert len(qs) == 71 and set(UNCHANGED) | set(REPAIRS) == set(range(1, 13))
    assert len(PRINTED_KEYS_1_15) == 15
    OUTPUT.mkdir(parents=True, exist_ok=True)
    checked = []
    for num in range(1, 13):
        q = qs[num-1]
        assert (q['question_number'], q['page'], q['correct_answer']) == (
            num, 2, PRINTED_KEYS_1_15[num-1]), (num, q['correct_answer'])
        assert set(q['options']) == set('ABCD')
        stem, options = REPAIRS.get(num, (q['question_text'], list(q['options'].values())))
        assert stem and len(options) == 4 and all(options)
        entry = {'id': f'chemistry-hydrocarbons-ex1-q{num}', 'source_pdf': SOURCE.name,
                 'source_sha256': SOURCE_SHA256, 'pdf_page': 2, 'printed_page': 136,
                 'printed_key': PRINTED_KEYS_1_15[num-1], 'question_text': stem,
                 'options': dict(zip('ABCD', options)),
                 'source_transcription': q['source_transcription'],
                 'fields_reviewed_against_rendered_page': ['stem', 'options', 'key'],
                 'stem_panels': [], 'option_panels': {},
                 'notes': ('Printed structure names expanded in accessible text; '
                           'the exact printed line is reproduced in the stem panel.' if num == 7 else '')}
        if num in STEM_PANELS:
            rect = pymupdf.Rect(STEM_PANELS[num])
            image = Image.open(io.BytesIO(doc[1].get_pixmap(
                matrix=pymupdf.Matrix(300/72, 300/72), clip=rect,
                alpha=False).tobytes('png'))).convert('RGB')
            if num == 11:
                # Q10's publisher indexing stamp overhangs the top-right edge.
                # Erase only its page-furniture area, outside the Q11 reaction.
                scale = 300/72
                ImageDraw.Draw(image).rectangle(((500-rect.x0)*scale, 0,
                                                 image.width, (557-rect.y0)*scale), fill='white')
            name = f'ex1-q{num}-stem.png'
            buf = io.BytesIO()
            image.save(buf, format='PNG', optimize=True, dpi=(300, 300))
            png = buf.getvalue()
            (OUTPUT / name).write_bytes(png)
            entry['stem_panels'] = [{'file': name, 'pdf_rect': list(rect),
                                     'sha256': hashlib.sha256(png).hexdigest(),
                                     'visually_compared_with_print': True}]
        checked.append(entry)
    (OUTPUT / 'reviewed-questions.json').write_text(
        json.dumps({'status': 'local source-review draft, not published',
                    'source_sha256': SOURCE_SHA256,
                    'source_reviewed_ids': [q['id'] for q in checked],
                    'all_math_proofread': False, 'all_crops_visually_reviewed': False,
                    'local_chapter_preview_complete': False, 'public_domain_verified': False,
                    'questions': checked}, ensure_ascii=False, indent=2) + '\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q1–12; '
          f'{len(STEM_PANELS)} stem panels; local review draft only: {OUTPUT}')


if __name__ == '__main__':
    main()
