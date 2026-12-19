#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.4 (Q25–37)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z03'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page4-source-review.json'; MANIFEST='pdf-rotational-ex1-page4-chapter-manifest.json'
KEY=[1,2,2,2,2,2,3,4,2,4,4,2,3]; CODES=[f'RT{n:04}' for n in range(25,38)]
BOXES={
 'q29-equilateral-masses':(174,589,279,679),
 'q34-rectangle-axes':(375,367,497,426),
}
HELD={}
CARDS={
25:('To maximize the moment of inertia of a circular iron–aluminium composite disc about its normal central axis, how should its materials be arranged?',
 ['aluminium inside with iron around it','iron inside with aluminium around it','alternating iron and aluminium layers','iron sheets on both flat faces with aluminium sandwiched between'],
 'Iron is denser; placing it farther from the central axis maximizes ∫r² dm. This matches the printed first arrangement: aluminium interior and iron surrounding it.'),
26:('Which translational quantity is analogous to moment of inertia in rotational motion?',
 ['linear velocity','mass','frequency','electric current'],
 'I is the resistance to angular acceleration under torque, analogous to inertial mass under force in linear motion.'),
27:('Two identical thin rods of mass m and length ℓ cross at their midpoints. What is the total moment of inertia about an axis through that midpoint normal to their plane?',
 ['mℓ²/12','mℓ²/6','mℓ²/3','mℓ²/2'],
 'Each rod gives mℓ²/12 for its central normal axis; summing two rods yields mℓ²/6.'),
28:('Find the ratio of radii of gyration of an equal-mass, equal-radius uniform disc and thin ring, each about a tangent axis in its own plane.',
 ['2:1','√5:√6','2:3','1:√2'],
 'Disc: I=M R²/4+M R²=5MR²/4. Ring: I=MR²/2+MR²=3MR²/2. Taking square roots of I/M gives √5:√6.'),
29:('Three equal masses m sit at the vertices of the original equilateral triangle ABC of side ℓ. What is their moment of inertia about the in-plane AX line through A perpendicular to AB?',
 ['2mℓ²','5mℓ²/4','3mℓ²/2','3mℓ²/4'],
 'A lies on the axis; B is distance ℓ away and C is distance ℓ/2 away, so I=m(ℓ²+ℓ²/4)=5mℓ²/4. Source geometry attached.'),
30:('A uniform solid cylinder of mass 20 kg, radius 0.2 m and length 1 m rotates about its geometric symmetry axis. What is its moment of inertia?',
 ['0.8 kg·m²','0.4 kg·m²','0.2 kg·m²','20.2 kg·m²'],
 'For its longitudinal symmetry axis I=MR²/2=(20)(0.2)²/2=0.4 kg·m²; length does not enter.'),
31:('In general three-dimensional rigid-body mechanics, what type of quantity describes moment of inertia before an axis is specified?',
 ['vector','scalar','tensor','not calculable'],
 'The full inertia is a second-rank tensor, though its moment about any one specified axis is scalar. This distinguishes the printed general question from the specified-axis cases.'),
32:('What is the moment of inertia of a thin ring of mass M and radius R about an axis tangent to it and normal to its plane?',
 ['MR²/2','MR²','3MR²/2','2MR²'],
 'About the central normal axis I=MR². Translating that parallel axis by R adds MR², giving 2MR².'),
33:('What is the moment of inertia of a thin circular ring about an in-plane diameter?',
 ['MR²','MR²/2','3MR²/4','5MR²/4'],
 'By symmetry the moments about two perpendicular diameters are equal and sum to the central normal moment MR²; each is MR²/2.'),
34:('For the uniform rectangular lamina in the original diagram, AB=BC/2. Which shown in-plane axis has the smallest moment of inertia?',
 ['AB','BC','EG','FH'],
 'FH is the central horizontal axis parallel to the long side, giving M(AB)²/12; the vertical central EG gives M(BC)²/12 and side axes add a positive parallel-axis correction. Original axes attached.'),
35:('For equal mass and radius, which object has the smallest central moment of inertia about the conventional stated symmetry axis?',
 ['thin ring','uniform disc','thin hollow sphere','uniform solid sphere'],
 'Their coefficients of MR² are respectively 1, 1/2, 2/3, and 2/5. The solid sphere is smallest.'),
36:('A thin ring and a uniform solid sphere of equal mass and radius spin about diameters at the same angular velocity. Under the same opposing braking torque, which is easier to stop?',
 ['ring','solid sphere','equally difficult','neither can be stopped'],
 'The ring has I=MR²/2 about a diameter; the solid sphere has I=2MR²/5. At the same ω its angular momentum is lower, so a given braking torque stops the solid sphere sooner.'),
37:('Which printed equation is Newton’s second law for rotational motion?',
 ['ω²=ω₀²+2αθ','F=dp/dt','τ=dL/dt','F₁₂=F₂₁'],
 'Net external torque equals the time derivative of angular momentum about the chosen origin: τ=dL/dt. The other expressions describe rotational kinematics or translational laws.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][24:37]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==466 and idx['chapterCounts']['Physics|'+CH]==24
 assert set(CARDS)|set(HELD)==set(range(25,38)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[3];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-25];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':4,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n-25]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n-25],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.4; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[4],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n-25],'printed_key':KEY[n-25],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.4: thirteen reviewed cards and two original figures; production unverified')
if __name__=='__main__':main()
