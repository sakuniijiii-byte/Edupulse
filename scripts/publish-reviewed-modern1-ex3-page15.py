#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise III PDF p.15 (Q10–18)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z02'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex3-page15-source-review.json'; MANIFEST='pdf-modern1-ex3-page15-chapter-manifest.json'
KEY=[1,1,1,2,3,3,3,2,4]; CODES=['MP0122','MP0123','MP0124','MP0125','MP0127','MP0128','MP0129','MP0064','MP0065']
BOXES={'q11-stopping-graph':(112,360,222,492)}
HELD={17:'A photocell converting incident light intensity changes into photocurrent repeats Exercise I Q19’s fixed-frequency photocurrent/intensity relation; hold semantic duplicate.'}
CARDS={
10:('A 500 W bulb is centered in a perfectly absorbing black sphere of radius 1 m. What pressure do its walls experience (4π≈12.6)?',
 ['1.3×10⁻⁷ N/m²','2.5×10⁻⁷ N/m²','6.3×10⁻⁷ N/m²','3.14×10⁻⁷ N/m²'],
 'Isotropic flux at the wall is 500/(4πr²)≈39.7 W/m². Absorption pressure I/c≈1.32×10⁻⁷ N/m², without a reflection factor.'),
11:('The original stopping-potential versus incident-frequency graph marks a vertical rise ab and horizontal run cb. What is Planck’s constant in terms of a, b, c and elementary charge e?',
 ['e·ab/cb','e·cb/ab','e·ac/bc','e·ac/ab'],
 'The graph slope is ab/cb=ΔVstop/Δν=h/e, so h=e·ab/cb. The labeled source graph is attached.'),
12:('Light at 10¹⁵ Hz hits a surface of 2.5 eV work function. What stopping potential in volts results?',
 ['1.6 V','2.5 V','4.1 V','6.6 V'],
 'Photon energy hν≈4.14 eV, so Kmax≈1.64 eV and stopping potential≈1.6 V.'),
13:('Potassium has work function 2.30 eV. At light frequency 8×10¹⁴ Hz, what is the stopping potential?',
 ['0.1 V','1.0 V','2.3 V','3.3 V'],
 'Photon energy hν≈3.31 eV; maximum kinetic energy≈1.01 eV and stopping potential≈1.0 V.'),
14:('A proton circles at radius 6.6×10⁻³ m in a perpendicular magnetic field of 0.625 T. What is its de Broglie wavelength?',
 ['1 Å','0.1 Å','0.01 Å','0.001 Å'],
 'Magnetic rigidity gives p=qBr. Then λ=h/(eBr)≈1.0×10⁻¹² m=0.01 Å.'),
15:('At what speed is the relativistic mass twice the rest mass?',
 ['2c/3','c/2','√3c/2','3c/4'],
 'γ=2=1/√(1−v²/c²) implies v/c=√3/2.'),
16:('An electron of rest mass m₀ moves at 0.8c. What is its relativistic mass?',
 ['m₀','m₀/6','5m₀/3','3m₀/5'],
 'γ=1/√(1−0.8²)=5/3, so m=5m₀/3 in the source’s relativistic-mass convention.'),
18:('Photoelectrons have maximum kinetic energy K when photons of energy hν hit aluminium of work function E₀. If frequency doubles, what is the new maximum KE?',
 ['K+E₀','2K','K','K+hν'],
 'K=hν−E₀; at doubled frequency, Knew=2hν−E₀=K+hν.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][9:18]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==494 and idx['chapterCounts']['Physics|'+CH]==99
 assert set(CARDS)|set(HELD)==set(range(10,19)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[14];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-10];ident=f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex3','sourcePdf':PDF,'sourcePage':15,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.15 · {CODES[n-10]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n-10],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE III PDF P.15; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n-10],'printed_key':KEY[n-10],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise III p.15: eight reviewed analytical cards, one graph and one duplicate hold; production unverified')
if __name__=='__main__':main()
