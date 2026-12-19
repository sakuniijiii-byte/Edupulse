#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.5 (Q31–38)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z04'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page5-source-review.json'; MANIFEST='pdf-modern1-ex1-page5-chapter-manifest.json'
KEY=[2,1,3,3,3,4,1,3]; CODES=['MP0014','MP0015','MP0018','MP0019','MP0026','MP0027','MP0028','MP0070']
BOXES={'q35-graph1':(331,145,405,205),'q35-graph2':(437,145,512,205),'q35-graph3':(331,207,405,268),'q35-graph4':(437,207,512,268)}
HELD={
33:'Kmax versus frequency has slope h, the same photoelectric slope principle as published Q31 (stopping potential slope h/e). Q33’s graph supplies no new discriminating inference here; hold repeated slope fact.',
36:'The Einstein slope of maximum kinetic energy versus frequency is the metal- and intensity-independent h already published as Q31 and Q33’s held duplicate; hold repeated slope fact.',
}
CARDS={
31:('For a fixed photoelectric surface, what is the slope of stopping potential versus incident-light frequency?',
 ['h','h/e','eh','e'],
 'From eVstop=hν−Φ, the slope dVstop/dν=h/e.'),
32:('Which relation about light does Einstein’s explanation of the photoelectric effect establish?',
 ['E=hν','KE=½mv²','E=mc²','E=−Rhc²/n²'],
 'The photoelectric energy balance establishes energy exchange in photons E=hν.'),
34:('A 6 eV photon hits a metal whose work function is 4 eV. What is the maximum emitted-electron kinetic energy?',
 ['0 eV','1 eV','2 eV','10 eV'],
 'Einstein’s equation gives Kmax=Ephoton−Φ=6−4=2 eV.'),
35:('Which original graph gives maximum photoelectron kinetic energy versus incident frequency according to Einstein’s equation?',
 ['graph (1): positive intercept at zero frequency','graph (2): line through origin','graph (3): positive threshold frequency, then rising line','graph (4): decreasing line'],
 'Kmax=hν−Φ exists only at ν≥Φ/h; graph (3) rises from a positive frequency-axis intercept. All four source graphs are attached as ordered choices.'),
37:('A 4 eV photon ejects electrons from a metal of 2 eV work function. What reverse potential just stops the photocurrent?',
 ['2 V','4 V','6 V','8 V'],
 'Kmax=4−2=2 eV and eVstop=Kmax, so Vstop=2 V.'),
38:('A photosensitive surface has 6.2 eV work function and 5 V stopping potential. In which region is the incident light?',
 ['infrared','X-ray','ultraviolet','visible'],
 'The incident photon energy is 6.2+5=11.2 eV, wavelength ~111 nm, in the ultraviolet.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][30:38]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==484 and idx['chapterCounts']['Physics|'+CH]==26
 assert set(CARDS)|set(HELD)==set(range(31,39)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[4];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-31];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[figs[f'q35-graph{k}']] for k in range(1,5)] if n==35 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':5,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n-31]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n-31],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.5; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[5],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n-31],'printed_key':KEY[n-31],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.5: six reviewed photoelectric cards and two repeat holds; production unverified')
if __name__=='__main__':main()
