#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.9 (Q72–77)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z08'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page9-source-review.json'; MANIFEST='pdf-modern1-ex1-page9-chapter-manifest.json'
KEY=[1,3,3,1,1,1]; CODES=['MP0347','MP0351','MP0358','MP0366','MP0387','MP0407']
BOXES={}
HELD={}
CARDS={
72:('Which of the listed radiation types is used to study crystal structure in solids?',
 ['X-rays','gamma rays','cosmic rays','infrared rays'],
 'X-ray wavelengths are comparable to atomic lattice spacings, allowing crystal diffraction.'),
73:('Which listed rays are not deflected by electric or magnetic fields?',
 ['alpha rays','beta rays','X-rays','cathode rays'],
 'X-rays are neutral electromagnetic photons. The other choices are streams of charged particles.'),
74:('Which of the listed rays travels at the speed of light in vacuum?',
 ['cathode rays','anode rays','X-rays','positive rays'],
 'X-rays are electromagnetic radiation. Massive charged particles in the other rays move below c.'),
75:('Which tube parameter determines the shortest wavelength of bremsstrahlung X-rays?',
 ['applied accelerating voltage','gas in the tube','tube current','target material'],
 'Maximum photon energy is eV, so λmin=hc/(eV). Current controls intensity; target controls characteristic lines.'),
76:('Which wavelength cannot be emitted by an X-ray tube at 40 kV?',
 ['0.25 Å','0.5 Å','0.52 Å','0.34 Å'],
 'The shortest possible wavelength is hc/(40 keV)≈0.31 Å, so 0.25 Å is impossible.'),
77:('At 60 kV accelerating potential, what is the maximum emitted X-ray frequency?',
 ['1.45×10¹⁹ Hz','1.45×10¹⁵ Hz','1.25×10¹⁵ Hz','1.25×10¹³ Hz'],
 'fmax=eV/h≈(60,000×1.602×10⁻¹⁹)/(6.626×10⁻³⁴)≈1.45×10¹⁹ Hz.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][71:77]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==488 and idx['chapterCounts']['Physics|'+CH]==61
 assert set(CARDS)|set(HELD)==set(range(72,78)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[8];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-72];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':9,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n-72]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n-72],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.9; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n-72],'printed_key':KEY[n-72],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.9: six reviewed X-ray cards, no holds; production unverified')
if __name__=='__main__':main()
