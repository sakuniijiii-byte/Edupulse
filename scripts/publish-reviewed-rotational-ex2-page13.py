#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise II PDF p.13 (Q8–16)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex2z02'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex2-page13-source-review.json'; MANIFEST='pdf-rotational-ex2-page13-chapter-manifest.json'
KEY=[2,2,1,2,1,4,3,1,1]; CODES=['RT0131','RT0134','RT0135','RT0136','R`T0137','RT0138','RT0139','RT0141','RT0142']
BOXES={}
HELD={
11:'The question calls its rolling object only “a sphere,” without stating solid or hollow. A solid sphere beats a disc, but a thin hollow sphere rolls slower than a disc. The keyed sphere answer requires an unstated solid-sphere construction. Hold.',
15:'A 3 kg thin hollow cylinder of radius 0.40 m has I=MR²=0.48 kg·m². A 30 N pull at its rim applies 12 N·m, yielding α=25 rad/s², option 2, not the printed keyed option 1 (0.25 rad/s²). Hold key–calculation contradiction.'
}
CARDS={
8:('A force F=(α,3,6) N acts at position r=(2,−6,−12) m. For the angular momentum about the origin to be conserved, what is α?',
 ['1','−1','2','0'],
 'Conservation requires zero torque r×F, so F is parallel to r. Since 3/(−6)=−1/2, α=2(−1/2)=−1.'),
9:('A uniform disc of radius R and mass M has a circular hole of diameter R removed, with its rim passing through the original centre. What is the remaining moment about the original normal central axis?',
 ['15MR²/32','13MR²/32','11MR²/32','9MR²/32'],
 'Hole radius R/2, mass M/4 and centre offset R/2. Subtracted inertia is (M/4)(R/2)²/2+(M/4)(R/2)²=3MR²/32; original disc inertia 16MR²/32 leaves 13MR²/32.'),
10:('A disc of radius 0.5 m starts from rest with angular acceleration 2 rad/s². What is the magnitude of acceleration of a rim point after 2 s?',
 ['8.0 m/s²','7.0 m/s²','6.0 m/s²','3.0 m/s²'],
 'At t=2 s, ω=4 rad/s. Tangential acceleration αR=1 m/s²; normal acceleration ω²R=8 m/s². Their perpendicular resultant is √65≈8.06 m/s².'),
12:('Bodies A and B have moments of inertia I_A and I_B with I_B>I_A, but equal rotational kinetic energies. Which has greater angular momentum magnitude?',
 ['L_B>L_A','L_A>L_B','L_A=L_B/2','L_A=2L_B'],
 'K=L²/(2I). At fixed K, L=√(2IK) rises with inertia, so L_B>L_A.'),
13:('A uniform solid sphere and a uniform solid cylinder of equal mass and radius rotate about their central symmetry axes. The cylinder spins twice as fast as the sphere. What is their energy ratio, sphere to cylinder?',
 ['1:4','3:1','2:3','1:5'],
 'I_s=2MR²/5 and I_c=MR²/2. At ω_s=ω and ω_c=2ω, energies are (MR²ω²/5) and (MR²ω²), giving 1:5.'),
14:('Point masses m₁ and m₂ are attached to the ends of a light rod of length ℓ. What is their moment of inertia about the normal axis through their centre of mass?',
 ['(m₁+m₂)ℓ²','√(m₁m₂)ℓ²','m₁m₂ℓ²/(m₁+m₂)','(m₁+m₂)ℓ²/(m₁m₂)'],
 'Their distances from the centre of mass are m₂ℓ/(m₁+m₂) and m₁ℓ/(m₁+m₂), yielding reduced mass μℓ²=m₁m₂ℓ²/(m₁+m₂).'),
16:('Two coaxial discs, each of inertia I, initially spin at angular speeds ω₁ and ω₂. After being pressed together, what rotational energy is dissipated?',
 ['I(ω₁−ω₂)²/4','I(ω₁−ω₂)²','I(ω₁−ω₂)²/8','I(ω₁+ω₂)²/2'],
 'Axial momentum conservation gives common speed (ω₁+ω₂)/2. Subtract final energy I(ω₁+ω₂)²/4 from initial I(ω₁²+ω₂²)/2 to obtain I(ω₁−ω₂)²/4.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][7:16]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==477 and idx['chapterCounts']['Physics|'+CH]==113
 assert set(CARDS)|set(HELD)==set(range(8,17)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[12];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-8];ident=f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex2','sourcePdf':PDF,'sourcePage':13,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.13 · {CODES[n-8]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n-8],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE II PDF P.13; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[13],'printed_key_pdf_page':16,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n-8],'printed_key':KEY[n-8],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise II p.13: seven reviewed cards and two source holds; production unverified')
if __name__=='__main__':main()
