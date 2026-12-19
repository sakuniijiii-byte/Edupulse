#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.3 (Q13–24)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z02'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page3-source-review.json'; MANIFEST='pdf-rotational-ex1-page3-chapter-manifest.json'
KEY=[3,3,4,2,3,4,4,1,2,2,1,3]; CODES=[f'RT{n:04}' for n in range(13,25)]
BOXES={
 'q16-graph1':(70,464,143,522),
 'q16-graph2':(173,464,247,522),
 'q16-graph3':(70,524,143,583),
 'q16-graph4':(173,524,247,583),
 'q17-offset-ring-axis':(178,627,279,732),
 'q18-xy-point-array':(376,109,471,170),
}
HELD={}
CARDS={
13:('A solid sphere and a thin hollow sphere have equal mass and equal moments of inertia about their diameters. What is the ratio of their radii, solid to hollow?',
 ['1:2','√3:√5','√5:√3','5:4'],
 'Equate (2/5)MRₛ²=(2/3)MRₕ² to get Rₛ/Rₕ=√(5/3)=√5:√3.'),
14:('A square lamina has central perpendicular-axis moment of inertia 20 kg·m². What is its moment about an axis along a side, in its plane?',
 ['10 kg·m²','30 kg·m²','40 kg·m²','25 kg·m²'],
 'The side-parallel central in-plane moment is half the central normal moment, 10. With Iperp=Ma²/6=20, the parallel-axis correction Ma²/4=30 gives 40 kg·m².'),
15:('Each of four equal rods of length ℓ and mass M has central perpendicular-axis moment of inertia I. What is the normal central moment when they form a square frame?',
 ['4I','8I','12I','16I'],
 'Each rod’s centre lies ℓ/2 from the frame centre. Its contribution is I+M(ℓ/2)²=I+3I=4I since I=Mℓ²/12; four rods give 16I.'),
16:('For a sphere of fixed mass, which original graph correctly plots moment of inertia I against distance x between a parallel rotation axis and the sphere’s centre?',
 ['upward parabola through origin','upward parabola with positive intercept','decreasing straight line','decreasing curve approaching zero'],
 'The parallel-axis theorem gives I(x)=Icm+Mx². The graph is upward-curving with a positive y intercept Icm at x=0, the original second option. All four original option graphs are attached in printed order.'),
17:('For the original ring diagram, find moment of inertia about the drawn PQ axis parallel to ring diameter DD′ at perpendicular distance R.',
 ['MR²','MR²/2','3MR²/2','2MR²'],
 'A thin ring has Idiameter=MR²/2 by perpendicular axes. The pictured parallel axis PQ is R away, so IPQ=MR²/2+MR²=3MR²/2.'),
18:('Four masses m occupy the original plotted points (0,0), (a,a), (a,−a), and (2a,0). What is their moment of inertia about the Y axis?',
 ['ma²','2ma²','4ma²','6ma²'],
 'Iᵧ=Σmx²=m(0+a²+a²+4a²)=6ma². The labeled original X–Y plot is attached.'),
19:('For equal total mass M and outer radius R, which listed object has the greatest moment of inertia about its stated central axis?',
 ['thin hollow sphere about a diameter','solid sphere about a diameter','solid disc about its normal axis','thin ring about its normal axis'],
 'The four moments are 2MR²/3, 2MR²/5, MR²/2 and MR² respectively; the ring is greatest.'),
20:('A 10 kg disc has radius of gyration 0.40 m about an axis. What is its moment of inertia about that axis?',
 ['1.6 kg·m²','3.2 kg·m²','6.4 kg·m²','9.5 kg·m²'],
 'By definition I=Mk²=10(0.40)²=1.6 kg·m². No assumption about the disc’s radius is needed.'),
21:('For the same mass and radius, rank the moments of inertia of a solid sphere I₁, thin hollow sphere I₂ and thin ring I₃ about their stated geometric central axes.',
 ['I₁>I₂>I₃','I₃>I₂>I₁','I₂>I₁>I₃','I₂>I₃>I₁'],
 'The corresponding coefficients of MR² are 2/5, 2/3 and 1; therefore I₃>I₂>I₁.'),
22:('Three uniform rods, each of mass M and length L, extend from the origin along the X, Y and Z axes. What is their combined moment of inertia about the Z axis?',
 ['ML²/3','2ML²/3','ML²/6','ML²'],
 'Each rod along X or Y contributes ML²/3 about Z through one end; the Z-aligned rod contributes zero. Sum 2ML²/3.'),
23:('Four equal point masses occupy the corners of a square of side ℓ. What is their radius of gyration about the normal axis through its centre?',
 ['ℓ/√2','ℓ/2','ℓ','ℓ√2'],
 'Each corner lies ℓ/√2 from the centre; since I=(4m)(ℓ²/2), k=√(I/4m)=ℓ/√2.'),
24:('What is the moment of inertia of a uniform thin rod of mass M and length L about an axis through one end perpendicular to the rod?',
 ['ML²/12','ML²/6','ML²/3','ML²'],
 'Applying the parallel-axis theorem to Icm=ML²/12 gives Iend=ML²/12+M(L/2)²=ML²/3.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][12:24]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==465 and idx['chapterCounts']['Physics|'+CH]==12
 assert set(CARDS)|set(HELD)==set(range(13,25)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[2];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-13];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and not name.startswith('q16-graph')]
  optfigs=[[figs[f'q16-graph{i}']] for i in range(1,5)] if n==16 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':3,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n-13]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n-13],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.3; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[3],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n-13],'printed_key':KEY[n-13],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.3: twelve reviewed cards and six original figures; production unverified')
if __name__=='__main__':main()
