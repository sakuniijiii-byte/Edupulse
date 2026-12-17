#!/usr/bin/env python3
"""Stage only printed Exercise I Q1–7 (PDF p.2); hold Q8–76.

The tuples and key cells were read from the rendered printed pages, not
reconstructed from the PDF text layer. This script never writes to data/.
"""
from pathlib import Path
import hashlib, json
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-first-page'
NAME='Work_ Energy and Power - Exercise (1).pdf'
BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1.json'
REF='pdf-figures/physics-work-energy-ex1-q007.png'
# Printed answer grid on PDF p.9, first seven cells (1-based).
KEYS=[1,2,3,4,1,3,2]
CARDS=[
 (r'A force $\vec F=(2\hat i-\hat j+4\hat k)\,\mathrm N$ displaces a particle by $\vec d=(3\hat i+2\hat j-\hat k)\,\mathrm m$, calculate work done.',
  ['Zero','8 J','4 J','12 J']),
 (r'A body of mass m is displaced from point A(3, 1, 2) to point B(4, 3, 3) under the effect of a force $\vec F=(3\hat i+2\hat j+4\hat k)\,\mathrm N$. calculate W.D. by the force.',
  ['57 J','11 J','0','22 J']),
 (r'A force $F=(3x^2+2x-7)\,\mathrm N$ acts on a 2 kg body as a result of which the body gets displaced from x = 0 to x = 5 m. The work done by the force will be –',
  ['35 J','70 J','115 J','270 J']),
 ('A person of mass m is standing on one end of a plank of mass M and length L and floating in water. The person moves from one end to another and stops. Work done by normal force is –',
  ['MgL','mgL',r'$\frac{mMgL}{M+m}$','0']),
 ('A 2 kg mass lying on a table is displaced in the horizontal direction through 50 cm. The work done by the normal reaction will be –',
  ['0','100 joule','100 erg','10 joule']),
 (r'A body of mass M tied to a string is lowered at a constant acceleration of $g/4$ through a vertical distance h. The work done by the string will be..............',
  [r'$\frac{3}{4}Mgh$',r'$\frac{1}{4}Mgh$',r'$-\frac{3}{4}Mgh$',r'$-\frac{1}{4}Mgh$']),
 ("Find work done by friction for displacement 'S' ?",
  [r'$\mu_k(mg+F\sin\theta)\cdot S$',r'$-\mu_k(mg+F\sin\theta)\cdot S$',
   r'$\mu_k(mg-F\sin\theta)\cdot S$',r'$-\mu_k(mg-F\sin\theta)\cdot S$']),
]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    pdf=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(pdf)==src['sha256']
    doc=pymupdf.open(stream=pdf,filetype='pdf');assert len(doc)==14
    assert src['sections'][0]['text_layer_key_candidate'][:7]==KEYS
    # Intake is used only for identifying page and publisher codes, not transcription.
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
          if r['source_pdf']==NAME and r['exercise']=='ex1'];assert len(rows)==76
    assert [(r['printed_number_candidate'],r['code_pdf_page'],r['publisher_code_candidate']) for r in rows[:7]]==[
        (n,2,f'WE{n:04}') for n in range(1,8)]
    assert json.loads((ROOT/'data/pdf-work-energy-partial-chapter-manifest.json').read_text())['total_questions']==29
    (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    target=OUT/'images'/REF
    clip=[117,675,215,703];doc[1].get_pixmap(matrix=pymupdf.Matrix(5,5),clip=pymupdf.Rect(*clip),alpha=False).save(target)
    figure={'ref':REF,'sha256':sha(target.read_bytes()),'pdf_page':2,'clip_points':clip,'slot':'stem',
            'visually_compared_with_print':True,'visible_labels':['F','θ','µₖ','m','S'],
            'excludes_neighbouring_options':True}
    entries=[];audit=[]
    for n,((stem,choices),key) in enumerate(zip(CARDS,KEYS),1):
        assert stem and len(choices)==4 and all(choices)
        ident=f'physics-work-energy-pdf-ex1-q{n:03}';fig=figure if n==7 else None
        entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,
            'acceptedCorrect':[key-1],'c':'Work, Energy and Power','source':'allen-pdf-work-energy',
            'section':'ex1','sourcePdf':NAME,'sourcePage':2,'lockOrder':True,
            'img':[REF] if fig else [],'optionImages':[[],[],[],[]],
            'note':f'Exercise 1 · Q{n} · PDF p.2 · WE{n:04}', 'pdfReviewComplete':False})
        audit.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':f'WE{n:04}',
            'printed_key':key,'source_fragment_sha256':sha(rows[n-1]['raw_text_layer_candidate'].encode()),
            'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
            'figure':fig,'transcribed_from_print':True})
    bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I Q1–7; Q8–76 held)',
          'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)',
          'chapter':'Work, Energy and Power','subject':'Physics','sourcePdf':NAME,'questions':entries}
    (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    record={'status':'UNPUBLISHED FIRST-PAGE PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
        'pdf_page_question':2,'pdf_page_printed_key':9,'printed_key_transcription':KEYS,
        'published_prior_II_III':29,'ex1_total':76,'ex1_preview':7,'held_numbers':list(range(8,77)),
        'bank_file':BANK,'questions':audit,'figures':[figure],
        'all_scientific_answers_independently_verified':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Physics|Work, Energy and Power']==29
    index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=36
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED first-page overlay: Exercise I Q1–7; Q8–76 held; one source figure')
if __name__=='__main__':main()
