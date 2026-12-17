#!/usr/bin/env python3
"""Stage Exercise I Q26–35 from printed PDF pp.4–5; source graphs stay intact.

Produces an ignored unpublished overlay only. Printed answer grid: PDF p.9.
"""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/work-energy-ex1-graphs'
NAME='Work_ Energy and Power - Exercise (1).pdf'
BANK='physics-work-energy-and-power-allen-pdf-work-energy-ex1z03.json'
KEYS=[3,1,2,3,4,2,2,2,1,1]
# PDF-point bounds: four separate labelled graph choices each for Q26/Q27,
# one complete velocity-time stem plot for Q28. No neighbour choice is included.
FIGURES={
 26:[(339,134,415,191),(457,134,532,191),(339,201,415,262),(459,201,532,262)],
 27:[(339,338,397,400),(457,338,519,400),(339,405,401,465),(457,405,519,465)],
 28:[(378,555,469,640)]}
CARDS={
 26:(r'The graph between $\sqrt{E_k}$ and $\frac{1}{p}$ is ($E_k$ = kinetic energy and p = momentum) –',
     ['Graph (1)','Graph (2)','Graph (3)','Graph (4)']),
 27:(r'The graph between kinetic energy $E_k$ and velocity V is –',
     ['Graph (1)','Graph (2)','Graph (3)','Graph (4)']),
 28:('Velocity–time graph of a particle of mass 2 kg moving in a straight line is as shown in figure. Work done by all the forces on the particle is :',
     ['400 J','−400 J','−200 J','200 J']),
 29:('The kinetic energy of a body becomes four times of its initial value. The new linear momentum will be :-',
     ['Four times the initial value','Thrice the initial value','Twice the initial value','Same as the initial value']),
 30:('A 0.5 kg ball is thrown up with an initial speed 14 m/s and reaches a maximum height of 8.0 m. How much energy is dissipated by air drag acting on the ball during the ascent ?',
     ['19.6 J','4.9 J','10 J','9.8 J']),
 31:(r'If the kinetic energy of a body is double of its initial kinetic energy, then the momentum of the body will be :-',
     [r'$2\sqrt{2}$ times',r'$\sqrt{2}$ times',r'$\frac{1}{\sqrt{2}}$ times','none of these']),
 32:('A ball of mass 2 kg and another of mass 4 kg are dropped together from a 60 feet tall building. After a fall of 30 feet each towards earth, their respective kinetic energies will be in the ratio of :-',
     ['1 : 4','1 : 2',r'$1 : \sqrt{2}$',r'$\sqrt{2} : 1$']),
 33:('Two bodies of mass 1kg and 4kg have equal K.E. then the ratio of their momentum is :-',
     ['2 : 1','1 : 2','4 : 1','1 : 4']),
 34:('If the kinetic energy is increased by 300%, the momentum will increase by :-',
     ['100%','200%','150%','300%']),
 35:('If the kinetic energy of a body increases by 4% the momentum :',
     ['increases by 2%','increases by 4%','increases by 8%','increases by 16%']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    pdf=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(pdf)==src['sha256']
    doc=pymupdf.open(stream=pdf,filetype='pdf');assert len(doc)==14
    assert src['sections'][0]['text_layer_key_candidate'][25:35]==KEYS
    prior=json.loads((ROOT/'data/pdf-work-energy-ex1-kinetic-chapter-manifest.json').read_text())
    assert prior['new_questions']==7 and prior['source_sha256']==src['sha256']
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
          if r['source_pdf']==NAME and r['exercise']=='ex1'];assert len(rows)==76
    assert [(r['printed_number_candidate'],r['code_pdf_page'],r['publisher_code_candidate']) for r in rows[25:35]]==[
      (n,4 if n<=28 else 5,f'WE{n-2:04}') for n in range(26,36)]
    (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={};figure_records=[]
    for n,clips in FIGURES.items():
      figures[n]=[]
      for i,clip in enumerate(clips,1):
        slot='stem' if n==28 else f'option_{i}'
        ref=f'pdf-figures/physics-work-energy-ex1-q{n:03}'+('' if n==28 else f'-o{i}')+'.png'
        target=OUT/'images'/ref
        doc[3].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(target)
        record={'ref':ref,'sha256':sha(target.read_bytes()),'pdf_page':4,'clip_points':list(clip),
                'printed_number':n,'slot':slot,'visually_compared_with_print':True,
                'excludes_neighbouring_options':True}
        figures[n].append(record);figure_records.append(record)
    entries=[];audit=[]
    for n,key in zip(range(26,36),KEYS):
      stem,choices=CARDS[n];row=rows[n-1];page=4 if n<=28 else 5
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
       'stem_figures':stem_refs,'ordered_option_figures':opt_refs,'transcribed_from_print':True})
    bank={'sourceId':'allen-pdf-work-energy','sourceLabel':'ALLEN PDF · Work, Energy and Power (Exercise I partial; held rows excluded)',
       'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Work, Energy and Power',
       'subject':'Physics','sourcePdf':NAME,'questions':entries}
    (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    held=[8,18]+list(range(36,77))
    record={'status':'UNPUBLISHED GRAPH-PAGE PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
      'pdf_pages_question':[4,5],'pdf_page_printed_key':9,'printed_key_transcription':KEYS,
      'published_prior_ex1':23,'published_prior_II_III':29,'ex1_total':76,'held_numbers':held,
      'bank_file':BANK,'questions':audit,'figures':figure_records,
      'all_scientific_answers_independently_verified':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    count=index['chapterCounts']['Physics|Work, Energy and Power'];assert count in (52,62)
    if count==62:
      assert BANK in index['files'] and (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes()
      index['files'].remove(BANK)
    else: assert BANK not in index['files']
    index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Work, Energy and Power']=62
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Exercise I Q26–35: ten source-reviewed cards, eight option plots and one stem plot; Q8, Q18, Q36–76 held')
if __name__=='__main__':main()
