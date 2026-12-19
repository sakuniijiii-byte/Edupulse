#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.11 (Q107–112)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z10'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page11-source-review.json'; MANIFEST='pdf-rotational-ex1-page11-chapter-manifest.json'
KEY=[3,1,2,3,1,2]; CODES=[f'RT{n:04}' for n in range(105,111)]
BOXES={}
HELD={
108:'The printed question asks about “a sphere of moment of inertia I” but specifies neither a uniform solid sphere nor a thin hollow shell and supplies no relation I/(MR²). Rotational energy fraction I/(MR²+I) is 2/7≈28% only for a solid sphere; a shell gives 2/5=40% (none of the listed values). Hold omitted construction despite keyed 28%.'
}
CARDS={
107:('A mass slides down an incline and reaches the bottom at speed v. If the same mass is formed into a thin ring rolling without slipping from the same height, what is its bottom speed?',
 ['v','v√2','v/√2','v√(2/5)'],
 'Sliding from height h gives v²=2gh. A thin ring rolls with equal rotational and translational energies, so vring²=gh and vring=v/√2.'),
109:('During pure rolling down an incline, into which forms is a body’s lost gravitational potential energy converted?',
 ['translational kinetic energy only','translational and rotational kinetic energy','rotational kinetic energy only','neither'],
 'The centre of mass accelerates while the body spins; no-slip rolling produces both translational and rotational kinetic energy.'),
110:('A uniform solid cylinder rolls without slipping down a slope from rest through vertical height h. What is its centre-of-mass speed at the bottom?',
 ['√(2gh)','√(3gh/4)','√(4gh/3)','√(4gh)'],
 'With I=MR²/2, mgh=(1/2)mv²+(1/4)mv²=3mv²/4, hence v=√(4gh/3).'),
111:('For a uniform cylinder rolling down a fixed straight slope without slipping, what happens to the direction and magnitude of its spin angular momentum about its centre?',
 ['magnitude changes but direction stays fixed','both magnitude and direction change','only direction changes','neither changes'],
 'The cylinder axis remains fixed in orientation while its angular speed increases; spin Lcm=Icmω grows in magnitude with a fixed axial direction.'),
112:('A uniform solid sphere and uniform solid disc of equal mass and radius roll without slipping on the same incline. Which relation holds among their accelerations aₛ, a𝒹 and g?',
 ['aₛ>a𝒹>g','g>aₛ>a𝒹','aₛ>g>a𝒹','a𝒹>aₛ>g'],
 'aₛ=(5/7)g sinθ, a𝒹=(2/3)g sinθ, and sinθ≤1, so g>aₛ>a𝒹 for a nonzero nonvertical incline.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][106:112]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==473 and idx['chapterCounts']['Physics|'+CH]==93
 assert set(CARDS)|set(HELD)==set(range(107,113)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[10];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-107];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':11,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.11 · {CODES[n-107]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n-107],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.11; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n-107],'printed_key':KEY[n-107],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.11: five reviewed final cards and one underspecified-sphere hold; production unverified')
if __name__=='__main__':main()
