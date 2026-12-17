#!/usr/bin/env python3
"""Stage Exercise I Q36–49 from printed PDF pp.5–6; do not publish on import.

Q38/Q43/Q47 diagrams are stem-only. Q41 has four independent option plots.
Printed answer-grid cells are on PDF p.9. The duplicate Q39 printed
positive-derivative alternatives are intentional, not a transcription error.
"""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-conservative'
NAME='Work_ Energy and Power - Exercise (1).pdf'
BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1z04.json'
KEYS=[4,2,1,3,4,1,2,1,3,4,3,1,2,2]
FIGURES={
 38:(5,[(390,472,460,556)]),
 41:(6,[(84,225,138,282),(200,223,256,282),(84,285,143,346),(198,285,256,346)]),
 43:(6,[(118,520,216,587)]),
 47:(6,[(368,437,481,526)]),
}
CARDS={
 36:('Which of the following statements is true for work done by conservative forces :-',
     ['It does not depend on path','It is equal to the difference of initial and final potential energy function','It can be recovered completely','All of the above']),
 37:('Which of the following statement is incorrect for a conservative field ?',
     ['Work done in going from initial to final position is equal to change in kinetic energy of the particle.',
      'Work done depends on path but not on initial and final positions.',
      'Work done does not depend on path but depends only on initial and final positions',
      'Work done on a particle in the field for a round trip is zero.']),
 38:('As shown in the diagram a particle is to be carried from point A to C via paths (I), (II) and (III) in gravitational field, then which of the following statements is correct :-',
     ['Work done is same for all the paths','Work done is minimum for path (II)','Work done is maximum for path (I)','None of the above']),
 39:(r'The relation between conservative force and potential energy U is given by :–',
     [r'$F=\frac{dU}{dx}$',r'$F=\int U\,dx$',r'$F=-\frac{dU}{dx}$',r'$F=\frac{dU}{dx}$']),
 40:('Which of the following is a non conservative force:–',
     ['Electric force','Gravitational force','Spring force','Viscous force']),
 41:('The graph between potential energy U and displacement X in the state of stable equilibrium will be–',
     ['Graph (1)','Graph (2)','Graph (3)','Graph (4)']),
 42:(r'A particle moves in a potential region given by $U=8x^2-4x+400\,\mathrm J$. Its state of equilibrium will be–',
     ['x = 25 m','x = 0.25 m','x = 0.025 m','x = 2.5 m']),
 43:('For the path PQR in a conservative force field the amounts work done in carrying a body from P to Q and from Q to R are 5 Joule and 2 Joule respectively. The work done in carrying the body from P to R will be –',
     ['7 J','3 J',r'$\sqrt{21}$ J','Zero']),
 44:(r'The mass of a bucket full of water is 15 kg. It is being pulled up from a 15m deep well. Due to a hole in the bucket 6 kg water flows out of the bucket uniformly. The work done in drawing the bucket out of the well be ($g=10\,\mathrm{m/s^2}$)–',
     ['900 J','1500 J','1800 J','2100 J']),
 45:(r'A uniform chain of length L and mass M is lying on a smooth table and $\frac{2}{3}$ of its length is hanging down over the edge of the table. If g is the acceleration due to gravity, the work done to pull the hanging part on the table is :-',
     ['MgL',r'$\frac{MgL}{3}$',r'$\frac{MgL}{9}$',r'$\frac{2MgL}{9}$']),
 46:('A 10 kg satellite completes one revolution around the earth at a height of 100 km in 108 minutes. The work done by the gravitational force of earth will be –',
     ['108 × 100 × 10 J',r'$\frac{108\times10}{100}$ J','0 J',r'$\frac{100\times10}{108}$ J']),
 47:(r'A particle is moved from (0, 0) to (a, a) under a force $\vec F=(3\hat i+4\hat j)$ from two paths. Path 1 is OP and path 2 is OQP. Let $W_1$ and $W_2$ be the work done by this force in these two paths. Then :',
     [r'$W_1=W_2$',r'$W_1=2W_2$',r'$W_2=2W_1$',r'$W_2=4W_1$']),
 48:('A spring of force constant 800 N/m has an extension of 5 cm. The work done in extending it from 5 cm to 15 cm is :-',
     ['16 J','8 J','32 J','24 J']),
 49:('If a spring extends by x on loading then energy stored by the spring is :- (T is tension in the spring, K = spring const.)',
     [r'$\frac{T^2}{2x}$',r'$\frac{T^2}{2k}$',r'$\frac{2k}{T^2}$',r'$\frac{2T^2}{k}$']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    pdf=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(pdf)==src['sha256']
    doc=pymupdf.open(stream=pdf,filetype='pdf');assert len(doc)==14
    assert src['sections'][0]['text_layer_key_candidate'][35:49]==KEYS
    prior=json.loads((ROOT/'data/pdf-work-energy-ex1-graphs-chapter-manifest.json').read_text())
    assert prior['new_questions']==10 and prior['source_sha256']==src['sha256']
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
          if r['source_pdf']==NAME and r['exercise']=='ex1'];assert len(rows)==76
    assert [(r['printed_number_candidate'],r['code_pdf_page'],r['publisher_code_candidate']) for r in rows[35:49]]==[
      (n,5 if n<=39 else 6,f'WE{n-2:04}') for n in range(36,50)]
    (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={};figure_records=[]
    for n,(page,clips) in FIGURES.items():
      figures[n]=[]
      for i,clip in enumerate(clips,1):
        slot='stem' if n!=41 else f'option_{i}'
        ref=f'pdf-figures/physics-work-energy-ex1-q{n:03}'+('' if n!=41 else f'-o{i}')+'.png'
        target=OUT/'images'/ref
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(target)
        record={'ref':ref,'sha256':sha(target.read_bytes()),'pdf_page':page,'clip_points':list(clip),
                'printed_number':n,'slot':slot,'visually_compared_with_print':True,
                'excludes_neighbouring_options':True}
        figures[n].append(record);figure_records.append(record)
    entries=[];audit=[]
    for n,key in zip(range(36,50),KEYS):
      stem,choices=CARDS[n];row=rows[n-1];page=5 if n<=39 else 6
      assert stem and len(choices)==4 and all(choices)
      fig=figures.get(n,[])
      stem_refs=[f['ref'] for f in fig if f['slot']=='stem']
      opt_refs=[[f['ref'] for f in fig if f['slot']==f'option_{i}'] for i in range(1,5)]
      ident=f'physics-work-energy-pdf-ex1-q{n:03}'
      entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,
       'acceptedCorrect':[key-1],'c':'Work, Energy and Power','source':'allen-pdf-work-energy',
       'section':'ex1','sourcePdf':NAME,'sourcePage':page,'lockOrder':True,
       'img':stem_refs,'optionImages':opt_refs,'note':f'Exercise 1 · Q{n} · PDF p.{page} · WE{n-2:04}',
       'pdfReviewComplete':False})
      audit.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':f'WE{n-2:04}',
       'printed_key':key,'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
       'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
       'stem_figures':stem_refs,'ordered_option_figures':opt_refs,'transcribed_from_print':True,
       'printed_duplicate_choices_retained':n==39})
    bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I partial; held rows excluded)',
       'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Work, Energy and Power',
       'subject':'Physics','sourcePdf':NAME,'questions':entries}
    (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    held=[8,18]+list(range(50,77))
    record={'status':'UNPUBLISHED CONSERVATIVE-FORCE PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
      'pdf_pages_question':[5,6],'pdf_page_printed_key':9,'printed_key_transcription':KEYS,
      'published_prior_ex1':33,'published_prior_II_III':29,'ex1_total':76,'held_numbers':held,
      'bank_file':BANK,'questions':audit,'figures':figure_records,
      'all_scientific_answers_independently_verified':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    count=index['chapterCounts']['Physics|Work, Energy and Power'];assert count in (62,76)
    if count==76:
      assert BANK in index['files'] and (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes()
      index['files'].remove(BANK)
    else: assert BANK not in index['files']
    index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=76
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Exercise I Q36–49: fourteen cards, four ordered graph choices and three stem diagrams; Q8, Q18, Q50–76 held')
if __name__=='__main__':main()
