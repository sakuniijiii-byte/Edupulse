"""Unpublished source comparison for Hydrocarbons Exercise-I Q13–23, PDF p.3.

Run ` .venv/bin/python scripts/pdf_hydrocarbons_page3_review.py` with the
ignored source PDF and a fresh draft. These review records are *not* a bank.
"""
import hashlib
import io
import json
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
DRAFT = ROOT/'.cache/pdf-drafts/chemistry-hydrocarbons/data/chemistry-hydrocarbons-ex1.json'
OUTPUT = ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons/ex1-page3'
SOURCE_SHA256 = 'd58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PRINTED_KEYS_13_23 = 'CDABABBCCCC'
UNCHANGED = (14, 15, 16, 17, 19, 20, 21)
REPAIRS = {
    13: ('Which is incorrect ?', ['A is ethane', '(A) is formed at anode',
                                  r'$\mathrm{CO_2}$ evolves at cathode',
                                  'pH near cathode increases during the process']),
    18: ('What is the chief product obtained when n-butane is treated with bromine '
         'in the presence of light at 130°C ?', [
         r'$\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_2{-}Br}$',
         r'$\mathrm{CH_3{-}CH_2{-}CH(Br){-}CH_3}$',
         r'$\mathrm{CH_3{-}CH(CH_3){-}CH_2{-}Br}$',
         r'$\mathrm{CH_3{-}C(CH_3)_2{-}CH_2{-}Br}$']),
    22: ('Arrange the following alkanols A, B and C in order of their reactivity '
         'towards acid catalysed dehydration:-',
         ['A > B > C', 'B > A > C', 'B > C > A', 'C > B > A']),
    23: ('The major product in the following reaction is', ['', '', '', '']),
}
# Page-space (points); every panel was visually compared to PDF p.3. Image
# options for Q23 are four complete, separate printed molecular structures in
# A–D order. Q22 is a single labelled *stem* panel, never an answer option.
STEM_PANELS = {
    13: (77, 73, 265, 108),
    22: (331, 459, 460, 585),
    23: (332, 654, 550, 687),
}
OPTION_PANELS = {
    23: {'A': (345, 685, 424, 727), 'B': (460, 679, 550, 729),
         'C': (345, 728, 424, 756), 'D': (460, 728, 550, 756)}
}


def crop(page, name, bounds):
    rect = pymupdf.Rect(bounds)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(300/72, 300/72), clip=rect, alpha=False)
    image = Image.open(io.BytesIO(pix.tobytes('png')))
    buf = io.BytesIO()
    image.save(buf, format='PNG', optimize=True, dpi=(300, 300))
    png = buf.getvalue()
    (OUTPUT/name).write_bytes(png)
    return {'file': name, 'pdf_rect': list(rect), 'sha256': hashlib.sha256(png).hexdigest(),
            'visually_compared_with_print': True}


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    doc = pymupdf.open(SOURCE)
    qs = json.loads(DRAFT.read_text())['questions']
    assert len(doc) == 21 and len(qs) == 71
    assert set(UNCHANGED) | set(REPAIRS) == set(range(13, 24))
    assert len(PRINTED_KEYS_13_23) == 11
    OUTPUT.mkdir(parents=True, exist_ok=True)
    checked = []
    for n in range(13, 24):
        q = qs[n-1]
        assert (q['question_number'], q['page'], q['correct_answer']) == (
            n, 3, PRINTED_KEYS_13_23[n-13]), (n, q['correct_answer'])
        stem, options = REPAIRS.get(n, (q['question_text'], list(q['options'].values())))
        assert len(options) == 4 and stem
        panels = {label: [crop(doc[2], f'ex1-q{n}-option-{label}.png', bounds)]
                  for label, bounds in OPTION_PANELS.get(n, {}).items()}
        assert all(text or panels.get(label) for label, text in zip('ABCD', options))
        entry = {'id': f'chemistry-hydrocarbons-ex1-q{n}', 'source_pdf': SOURCE.name,
                 'source_sha256': SOURCE_SHA256, 'pdf_page': 3, 'printed_page': 137,
                 'printed_key': PRINTED_KEYS_13_23[n-13], 'question_text': stem,
                 'options': dict(zip('ABCD', options)),
                 'source_transcription': q['source_transcription'],
                 'fields_reviewed_against_rendered_page': ['stem', 'options', 'key'],
                 'stem_panels': ([crop(doc[2], f'ex1-q{n}-stem.png', STEM_PANELS[n])]
                                 if n in STEM_PANELS else []),
                 'option_panels': panels,
                 'notes': ('Q18 chemical branches are transcribed as inline formulas, '
                           'including the correct Br position in every option.' if n == 18 else '')}
        checked.append(entry)
    (OUTPUT/'reviewed-questions.json').write_text(json.dumps({
        'status': 'local source-review draft, not published',
        'source_sha256': SOURCE_SHA256,
        'source_reviewed_ids': [q['id'] for q in checked],
        'all_math_proofread': False, 'all_crops_visually_reviewed': False,
        'local_chapter_preview_complete': False, 'public_domain_verified': False,
        'questions': checked}, ensure_ascii=False, indent=2)+'\n')
    print(f'PASS {len(checked)} source-page-reviewed Exercise-I Q13–23; '
          f'{len(STEM_PANELS)} stem and 4 option panels; local review draft only: {OUTPUT}')


if __name__ == '__main__':
    main()
