#!/usr/bin/env python3
"""Prepare an UNPUBLISHED Physics/Atoms overlay from Modern Physics III.

The six exercise pages and three printed answer grids were inspected as page
renders. PDF text is not an independent transcription of every stem; formulas
below repair glyph-order loss by comparison with those page renders.
"""
import hashlib
import json
import re
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '.cache/new-physics-review/atoms-preview'
NAME = 'EXERCISE- MODERN PHYSICS- 3 (1).pdf'
COUNTS = [17, 20, 5]
# Read from the printed grids on PDF pp.3, 6 and 7 (not from the text-layer parser).
PRINTED_KEYS = [
    [2,1,2,3,1,3,3,1,2,1,1,3,2,4,3,2,3],
    [3,1,1,1,3,1,2,2,3,3,1,2,1,3,3,1,1,3,3,3],
    [2,3,2,1,3],
]
# Each (stem, choices) replacement is based on the rendered PDF question; a
# None half keeps the cleaned text-layer half. LaTex retains printed fractions.
REPAIRS = {
 (1,1): ('What is the wavelength of the least energetic photon emitted in the Lyman series of the hydrogen atom spectrum?', ['150 nm','122 nm','102 nm','82 nm']),
 (1,4): ('According to the Bohr model for a hydrogen-like atom, how does energy depend on $n$ and $Z$?',
          [r'$-Z^2/n$',r'$-n/Z^2$',r'$-Z^2/n^2$',r'$-n^2/Z$']),
 (1,5): ('For the Bohr model in the previous question, how is the orbit radius related to principal quantum number $n$ and atomic number $Z$?',
          [r'$n^2/Z$',r'$n/Z$',r'$n/Z^2$',r'$n^2/Z^2$']),
 (1,8): (None, [r'$1/n,\;1/n^2,\;n^2$',r'$1/n,\;n^2,\;1/n^2$',
                  r'$n^2,\;1/n^2,\;n^2$',r'$n,\;1/n^2,\;1/n^2$']),
 (1,17): (None, [r'$9/31$',r'$5/27$',r'$20/7$',r'$7/29$']),
 (2,2): (None, [r'$1.46\times10^6$ m/s',r'$0.73\times10^6$ m/s',r'$3.0\times10^8$ m/s',r'$2.92\times10^6$ m/s']),
 (2,3): (None, [r'$5/27$',r'$4/9$',r'$9/4$',r'$27/5$']),
 (2,4): (None, [r'$1/m$',r'$1/\sqrt{m}$',r'$1/m^2$',r'$m$']),
 (2,5): (r'Given the Rydberg constant $R=10^7\,\mathrm{m}^{-1}$, what is the wave number of the last line of the Balmer series of hydrogen?',
          [r'$0.025\times10^4\,\mathrm{m}^{-1}$',r'$0.5\times10^7\,\mathrm{m}^{-1}$',
           r'$0.25\times10^7\,\mathrm{m}^{-1}$',r'$2.5\times10^7\,\mathrm{m}^{-1}$']),
 (2,6): (None, [r'$\frac{20}{7}\lambda$',r'$\frac{20}{13}\lambda$',
                  r'$\frac{16}{25}\lambda$',r'$\frac{9}{16}\lambda$']),
 (2,10): (r'The first Bohr radius of hydrogen is $0.51\,\mathrm{Å}$ and its ground-state energy is $-13.6$ eV. If the electron is replaced by a muon with the same charge and mass $207m_e$, what are the new first radius and ground-state energy?',
           [r'$0.53\times10^{-13}$ m, $-3.6$ eV',r'$25.6\times10^{-13}$ m, $-2.8$ eV',
            r'$2.56\times10^{-13}$ m, $-2.8$ keV',r'$2.56\times10^{-13}$ m, $-13.6$ eV']),
 (2,12): (None, [r'$E_n=13.6/n^2$ eV',r'$E_n=-13.6/n^2$ eV',
                   r'$E_n=-1.36/n^2$ eV',r'$E_n=-13.6n^2$ eV']),
 (2,16): ("Let $R_1$ be the radius of the second orbit and $R_2$ the radius of the fourth orbit in Bohr's model. What is $R_1/R_2$?", None),
 (2,18): (r'The innermost Bohr radius of hydrogen is $5.3\times10^{-11}$ m. What is the radius of its third allowed orbit?',None),
 (3,1): (None, [r'$\lambda_3=\lambda_1+\lambda_2$',r'$\lambda_3=\frac{\lambda_1\lambda_2}{\lambda_1+\lambda_2}$',
                  r'$\lambda_1+\lambda_2+\lambda_3=0$',r'$\lambda_3^2=\lambda_1^2+\lambda_2^2$']),
 (3,4): ('An electron in a hydrogen atom moves from the $n=1$ orbit to the $n=10$ orbit. How has the potential energy of the system changed?',
          ['increased','decreased','remained unchanged','become zero']),
 (3,5): (r'For an electron in the $n$th Bohr orbit of hydrogen, $r_n=\frac{\varepsilon_0n^2h^2}{\pi me^2}$ and $v_n=\frac{e^2}{2\varepsilon_0nh}$. What is the current due to the circulating charge proportional to?',
          [r'$e^2$',r'$e^3$',r'$e^5$',r'$e^6$']),
}

def sha(b): return hashlib.sha256(b).hexdigest()
def clean(stem, number):
    matches = list(re.finditer(r'(?<!\d)'+str(number)+r'\.\s', stem))
    if not matches: raise ValueError(f'question marker {number} missing: {stem[:150]}')
    return stem[matches[-1].end():].strip()


def main():
    intake = json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())
    src = next(s for s in intake['sources'] if s['source_pdf']==NAME)
    raw=(ROOT/'source-pdfs'/NAME).read_bytes()
    assert sha(raw)==src['sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==7
    queue=json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
    rows=[r for r in queue if r['source_pdf']==NAME]
    assert len(rows)==sum(COUNTS)
    assert [[int(a) for a in sec['text_layer_key_candidate']] for sec in src['sections']]==PRINTED_KEYS
    pages=[]
    for page_no in range(1,8):
        page=doc[page_no-1];text=page.get_text()
        glyph=''.join(c['c'] for block in page.get_text('rawdict')['blocks'] if block['type']==0
                      for line in block['lines'] for span in line['spans'] for c in span['chars'])
        assert ''.join(glyph.split())==''.join(text.split()),page_no
        pages.append({'pdf_page':page_no,'glyph_sha256':sha(glyph.encode()),'text_sha256':sha(text.encode())})
    (OUT/'data').mkdir(parents=True,exist_ok=True)
    audits=[];filenames=[]
    for ex,count in enumerate(COUNTS,1):
        sec_rows=[r for r in rows if r['exercise']==f'ex{ex}']
        assert len(sec_rows)==count
        questions=[]
        for n,row in enumerate(sec_rows,1):
            assert row['printed_number_candidate']==n and n in row['number_markers_in_fragment'],(ex,n)
            stem,choices=row['stem_draft'],row['choices_draft']
            replacement=REPAIRS.get((ex,n))
            if replacement:
                stem = replacement[0] if replacement[0] is not None else clean(stem or row['raw_text_layer_candidate'],n)
                choices = replacement[1] if replacement[1] is not None else choices
            else: stem=clean(stem,n)
            assert stem and choices and len(choices)==4 and all(choices),(ex,n)
            assert all(ord(c)>=32 or c in '\n\r' for c in stem+' '.join(choices)),(ex,n,'control character in math')
            stem=' '.join(stem.split())
            choices=[' '.join(choice.split()) for choice in choices]
            assert not any(x in stem+' '.join(choices) for x in ('$//','ANSWER KEY','www.allen','')),(ex,n)
            assert not re.search(r'\(1\).*\(2\)',stem),(ex,n,'answer choices leaked into stem')
            key=PRINTED_KEYS[ex-1][n-1]
            ident=f'physics-atoms-pdf-modern3-ex{ex}-q{n:03}'
            questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,
                'a':key,'acceptedCorrect':[key-1],'c':'Atoms','source':'allen-pdf-modern-physics-iii',
                'section':f'ex{ex}','sourcePdf':NAME,'sourcePage':row['code_pdf_page'],
                'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
                'note':f'Exercise {ex} · Q{n} · PDF p.{row["code_pdf_page"]} · {row["publisher_code_candidate"]}',
                'pdfReviewComplete':False})
            audits.append({'id':ident,'code':row['publisher_code_candidate'],'exercise':f'ex{ex}',
                 'printed_number':n,'pdf_page':row['code_pdf_page'],'printed_key':key,
                 'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
                 'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
                 'math_layout_repaired':(ex,n) in REPAIRS})
        filename=f'physics-atoms-allen-pdf-modern3-ex{ex}.json'
        bank={'sourceId':'allen-pdf-modern-physics-iii','sourceLabel':'ALLEN PDF · Modern Physics III (Atoms)',
              'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
              'chapter':'Atoms','subject':'Physics','sourcePdf':NAME,'questions':questions}
        (OUT/'data'/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
        filenames.append(filename)
    audit={'status':'SOURCE-PAGE AND PRINTED-KEY AUDIT; UNPUBLISHED PREVIEW',
           'source_pdf':NAME,'source_sha256':src['sha256'],
           'section_counts':COUNTS,'printed_key_transcription':PRINTED_KEYS,
           'independently_read_printed_key_cells':sum(COUNTS),
           'page_rendered_review_scope':'PDF pp.2–7 inspected; equations/ordered options checked and selected flattened math corrected. Not a separate 42-question transcription or proof of printed answers.',
           'page_glyphs':pages,'banks':filenames,'questions':audits,
           'production_verified':False,'all_scientific_answers_independently_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert index['chapterCounts']['Physics|Atoms']==0
    index['files']=sorted(index['files']+filenames)
    index['chapterCounts']['Physics|Atoms']=sum(COUNTS)
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Physics Atoms: 42 cards, 3 independently read printed keys, 17 math/inline repairs, no source figures')

if __name__=='__main__':main()
