#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.8 (Q76–84)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z07'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page8-source-review.json'; MANIFEST='pdf-rotational-ex1-page8-chapter-manifest.json'
KEY=[3,2,3,2,2,4,4,3,3]; CODES=[f'RT{n:04}' for n in range(74,83)]
BOXES={}
HELD={
77:'Zero external torque conserves angular momentum, exactly the concept already published as Exercise I Q52. Hold semantic duplicate.',
81:'The rate of change of angular momentum is torque, the already published Newton rotational-law question Q37 (τ=dL/dt). Hold semantic duplicate.',
83:'The rendered source prints “contract to of its present size,” with no contraction fraction. The keyed 6-hour result requires a radius of half the original under angular-momentum conservation; missing source factor cannot be supplied silently.'
}
CARDS={
76:('An ant walks from one rim of a rotating disc through its centre to the opposite rim. With negligible external axle torque, how does the disc–ant angular speed change?',
 ['stays constant','decreases then increases','increases then decreases','increases throughout'],
 'As the ant’s radial distance falls from R to zero and returns to R, its mr² contribution first decreases then increases. Conservation of the disc–ant angular momentum makes the shared angular speed first rise then fall.'),
78:('A person on the edge of a freely rotating circular platform moves radially inward. What happens to its angular speed?',
 ['decreases','stays the same','increases','not enough data'],
 'Moving mass toward the axis lowers the combined platform–person I; with negligible external torque L=Iω is conserved, so ω increases.'),
79:('A thin ring of mass M and radius r rotates at angular speed ω. Four initially nonrotating objects of mass m each are gently attached at the ends of two perpendicular diameters. What is the new angular speed?',
 ['Mω/(4m)','Mω/(M+4m)','(M+4m)ω/M','(M+4m)ω/(M−4m)'],
 'Initial I=Mr²; attached masses add 4mr². Conserving angular momentum about the axis yields ωfinal=Mω/(M+4m).'),
80:('A stationary disc of moment of inertia I₂ is placed coaxially onto a disc of inertia I₁ spinning at ω; the two rotate together. What is their final angular speed?',
 ['ω','I₁ω/(I₁+I₂)','(I₁+I₂)ω/I₁','I₂ω/(I₁+I₂)'],
 'Initial axial angular momentum is I₁ω, since the placed disc starts at rest; final inertia I₁+I₂ gives ωfinal=I₁ω/(I₁+I₂).'),
82:('A sphere tied to a string moves on a horizontal circle at angular speed 2ω. The string is pulled radially until its orbital radius is halved. With no external torque about the centre, what is its new angular speed?',
 ['2ω','4ω','6ω','8ω'],
 'Angular momentum mr²ω is conserved under radial pull. Halving r multiplies angular speed by four, from 2ω to 8ω.'),
84:('A stone whirls uniformly on a horizontal circle at the end of a string. Which of its momentum quantities is constant about the orbit centre?',
 ['both linear and angular momenta','only linear momentum','angular momentum but not linear momentum','neither'],
 'Linear momentum changes direction throughout the orbit. The central tension has zero torque about the centre, so angular momentum about the rotation axis is constant.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][75:84]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==470 and idx['chapterCounts']['Physics|'+CH]==67
 assert set(CARDS)|set(HELD)==set(range(76,85)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[7];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-76];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':8,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n-76]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n-76],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.8; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[8],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n-76],'printed_key':KEY[n-76],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.8: six reviewed cards and three duplicate/missing-data holds; production unverified')
if __name__=='__main__':main()
