#!/usr/bin/env python3
"""Stage Exercise I Q9–17 from printed PDF pp.2–3; Q8 and Q18–76 stay held.

All question strings and printed key positions were read from rendered pages,
not derived from the text-layer candidates. This does not write to data/.
"""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-next-page'
NAME='Work_ Energy and Power - Exercise (1).pdf'
BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1z01.json'
KEYS=[3,2,3,4,3,2,1,4,4] # Q9–17 on printed p.35 (PDF p.9)
# Printed graph bounds in PDF points; source PNGs remain stem-only.
FIGURES={14:(3,[105,504,233,580]),17:(3,[324,260,551,368])}
CARDS={
9:(r'A force $F=Kx^2$ acts on a particle at an angle of 60° with the x-axis. the work done in displacing the particle from $x_1$ to $x_2$ will be –',
   [r'$\frac{kx^2}{2}$',r'$\frac{k}{2}(x_2^2-x_1^2)$',r'$\frac{k}{6}(x_2^3-x_1^3)$',r'$\frac{k}{3}(x_2^3-x_1^3)$']),
10:('The work done against gravity in taking 10 kg. mass at 1 m height in 1 s will be :-',
    ['49 J','98 J','196 J','None of these']),
11:('A force of 10N displaces an object by 10m. If work done is 50J then direction of force make an angle with direction of displacement :-',
    ['120°','90°','60°','None of these']),
12:(r'A body of mass 6 kg under a force which causes displacement in it given ‘$S=\frac{t^2}{4}$’ metres where ‘t’ is time. The work done by the force in 2 seconds is :-',
    ['12J','9J','6J','3J']),
13:(r'A force acts $\vec F=(5\hat i+4\hat j)\,\mathrm N$ on a body and produced a displacement $\vec S=(6\hat i-5\hat j+3\hat k)\,\mathrm m$. The work done will be',
    ['30 J','40 J','10 J','20 J']),
14:('A force F acting on an object varies with distance x as shown here. The work done by the force in moving the object from x = 0 to x = 6m is :-',
    ['18.0 J','13.5 J','4.5 J','9.0 J']),
15:(r'A stone of mass m is tied to a string of length $\ell$ at one end and by holding second end it is whirled into a horizontal circle, then work done will be :–',
    ['0',r'$\left(\frac{mv^2}{\ell}\right)2\pi\ell$',r'$(mg)\cdot2\pi\ell$',r'$\left(\frac{mv^2}{\ell}\right)\ell$']),
16:(r'A particle is moved from a position $\vec r_1=(3\hat i+2\hat j-6\hat k)$ metre to a position $\vec r_2=(14\hat i+13\hat j-9\hat k)$ metre under the action of a force $\vec F=(4\hat i+\hat j+3\hat k)\,\mathrm N$. The work done is equal to :-',
    ['32 J','64 J','96 J','46 J']),
17:('Figure gives the acceleration of a 2.0 kg body as it moves from rest along x axis while a variable force acts on it from x = 0m to x = 9m. The work done by the force on the body when it reaches (i) x = 4m and (ii) x = 7 m shall be as given below',
    ['21 J and 33 J respectively','21 J and 15 J respectively','42 J and 60 J respectively','42 J and 30 J respectively']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    pdf=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(pdf)==src['sha256']
    doc=pymupdf.open(stream=pdf,filetype='pdf');assert len(doc)==14
    assert src['sections'][0]['text_layer_key_candidate'][8:17]==KEYS
    prior=json.loads((ROOT/'data/pdf-work-energy-ex1-first-page-chapter-manifest.json').read_text())
    assert prior['new_questions']==7 and prior['source_sha256']==src['sha256']
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
          if r['source_pdf']==NAME and r['exercise']=='ex1'];assert len(rows)==76
    assert [(r['printed_number_candidate'],r['code_pdf_page'],r['publisher_code_candidate']) for r in rows[8:17]]==[
        (n,2 if n==9 else 3,f'WE{n:04}') for n in range(9,18)]
    (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={}
    for n,(page,clip) in FIGURES.items():
        ref=f'pdf-figures/physics-work-energy-ex1-q{n:03}.png';target=OUT/'images'/ref
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(target)
        figures[n]={'ref':ref,'sha256':sha(target.read_bytes()),'pdf_page':page,'clip_points':clip,'slot':'stem',
                    'visually_compared_with_print':True,'excludes_neighbouring_options':True}
    entries=[];audit=[]
    for n,key in zip(range(9,18),KEYS):
        stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
        row=rows[n-1];page=2 if n==9 else 3;fig=figures.get(n)
        ident=f'physics-work-energy-pdf-ex1-q{n:03}'
        entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,
            'acceptedCorrect':[key-1],'c':'Work, Energy and Power','source':'allen-pdf-work-energy',
            'section':'ex1','sourcePdf':NAME,'sourcePage':page,'lockOrder':True,
            'img':[fig['ref']] if fig else [],'optionImages':[[],[],[],[]],
            'note':f'Exercise 1 · Q{n} · PDF p.{page} · WE{n:04}', 'pdfReviewComplete':False})
        audit.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':f'WE{n:04}',
            'printed_key':key,'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
            'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
            'figure':fig,'transcribed_from_print':True})
    bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I Q9–17; Q8 and Q18–76 held)',
          'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)',
          'chapter':'Work, Energy and Power','subject':'Physics','sourcePdf':NAME,'questions':entries}
    (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    record={'status':'UNPUBLISHED NEXT-PAGE PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
        'pdf_pages_question':[2,3],'pdf_page_printed_key':9,'printed_key_transcription':KEYS,
        'published_prior_ex1':7,'published_prior_II_III':29,'ex1_total':76,
        'held_numbers':[8]+list(range(18,77)),'bank_file':BANK,'questions':audit,
        'figures':list(figures.values()),'all_scientific_answers_independently_verified':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    count=index['chapterCounts']['Physics|Work, Energy and Power'];assert count in (36,45)
    if count==45:
        assert BANK in index['files']
        assert (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes()
        index['files'].remove(BANK)
    else:assert BANK not in index['files']
    index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=45
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Exercise I Q9–17: nine source-reviewed cards, two complete figures; Q8 and Q18–76 held')
if __name__=='__main__':main()
