#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise II PDF p.9 (Q72–77)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex2z03'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex2-page12-source-review.json'; MANIFEST='pdf-modern1-ex2-page12-chapter-manifest.json'
KEY=[4,4,1,1,1,3,3,2,4,3]; CODES=['MP0471','MP0472','MP0473','MP0474','MP0475','MP0477','MP0478','MP0486','MP0487','MP0489']
BOXES={}
HELD={
21:'Wavelength 1.227×10⁻² nm corresponds to exactly 10,000 V, already published as Exercise II Q16 on p.11. Hold direct numerical duplicate.',
28:'The de Broglie wavelength versus momentum inverse plot repeats Q6’s already-published momentum versus wavelength inverse plot with the axes swapped. Hold semantic graph duplicate.'
}
CARDS={
19:('A flux of 20 W/cm² falls on a non-reflecting 20 cm² surface for one minute. What energy does the surface receive?',
 ['48×10³ J','10×10³ J','12×10³ J','24×10³ J'],
 'Received power=20 W/cm²×20 cm²=400 W; one minute gives 400×60=24,000 J.'),
20:('A DNA bond requires 10⁻²⁰ J to break. Approximately how many eV is this?',
 ['0.006 eV','6 eV','0.6 eV','0.06 eV'],
 'Divide by 1.602×10⁻¹⁹ J/eV: ~0.062 eV.'),
22:('Light initially at 1.5 times threshold frequency ejects electrons. If its frequency halves and its intensity doubles, what is the new photocurrent?',
 ['zero','doubled','fourfold','one fourth'],
 'Final frequency=0.75ν₀, below threshold, so no electrons are ejected irrespective of intensity.'),
23:('What is the approximate de Broglie wavelength of an electron at 144 eV?',
 ['102×10⁻³ nm','102×10⁻⁴ nm','102×10⁻⁵ nm','102×10⁻² nm'],
 'λ≈12.27/√144 Å=1.0225 Å=0.10225 nm.'),
24:('A 600 nm monochromatic source emits 3.3×10⁻³ W. Approximately how many photons per second are emitted (h=6.6×10⁻³⁴ J·s)?',
 ['10¹⁸','10¹⁷','10¹⁶','10¹⁵'],
 'Photon energy hc/λ=3.3×10⁻¹⁹ J, so rate P/E=10¹⁶ per second.'),
25:('A photon of wavelength λ ejects an electron of mass m from a negligible-work-function surface. If the electron de Broglie wavelength is λd, which relation holds?',
 ['λ=(2m/(hc))λd²','λd=(2mc/h)λ²','λ=(2mc/h)λd²','λ=(2h/(mc))λd²'],
 'K=hc/λ=h²/(2mλd²); rearranging gives λ=(2mc/h)λd². Source fractions checked in rendered print.'),
26:('For λ below cutoff λ₀, photoelectric incident wavelength decreases from λ to λ/4. How does final maximum kinetic energy compare with initial?',
 ['equal to fourfold','more than fourfold','less than fourfold','equal to twofold'],
 'Let x=hc/λ and Φ=hc/λ₀>0. Kfinal/Kinitial=(4x−Φ)/(x−Φ)>4.'),
27:('A particle’s mass rises by 20% and speed falls by 50%. What is its new nonrelativistic de Broglie wavelength in terms of initial λ?',
 ['3λ/4','3λ/5','4λ/3','5λ/3'],
 'New momentum=1.2×0.5=0.6 times original, so λnew=λ/0.6=5λ/3.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][18:28]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==13
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==491 and idx['chapterCounts']['Physics|'+CH]==79
 assert set(CARDS)|set(HELD)==set(range(19,29)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[11];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-19];ident=f'physics-dual-nature-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex2','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n-19]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-19],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE II PDF P.12; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':13,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n-19],'printed_key':KEY[n-19],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise II p.12: eight reviewed PYQ cards and two duplicate holds; production unverified')
if __name__=='__main__':main()
