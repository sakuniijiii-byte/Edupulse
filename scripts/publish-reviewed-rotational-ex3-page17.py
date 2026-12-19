#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise III PDF p.17 (Q1–7)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex3z01'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex3-page17-source-review.json'; MANIFEST='pdf-rotational-ex3-page17-chapter-manifest.json'
KEY=[1,3,2,1,3,2,2]; CODES=[f'RT{n:04}' for n in range(151,158)]
BOXES={
 'q03-two-wire-block':(112,460,234,510),
 'q04-square-axes':(70,615,144,702),
 'q05-force-triangle':(337,190,525,274),
 'q07-rolling-disc-ramp':(410,594,550,680),
}
HELD={}
CARDS={
1:('A 500 N ladder leans against a frictionless wall, with foot 4 m from it and top 6 m high. Its centre of gravity is one third of the ladder length from the foot. What is the wall reaction?',
 ['111 N','333 N','222 N','129 N'],
 'Taking moments about the foot, the weight acts at horizontal distance 4/3 m, while the horizontal wall reaction acts 6 m above the foot. Thus Rwall=(500×4/3)/6≈111 N.'),
2:('A string around a mounted uniform solid flywheel of mass 20 kg and radius 0.20 m is pulled tangentially with 25 N. What angular acceleration results?',
 ['50 rad/s²','25 rad/s²','12.5 rad/s²','6.25 rad/s²'],
 'Torque=FR=5 N·m, inertia=MR²/2=0.4 kg·m², and α=τ/I=12.5 rad/s².'),
3:('A horizontal block hangs by two vertical wires A and B with its centre of mass nearer B. Relative to the centre of mass, compare their torques and determine which wire has larger tension.',
 ['A torque larger; B tension larger','torques equal; B tension larger','A torque smaller; A tension larger','A torque larger; A tension larger'],
 'Static equilibrium requires the wire torque magnitudes about the centre of mass to be equal. B has a shorter moment arm, so it must exert more force than A. Original setup attached.'),
4:('For the original uniform square plate diagram, what is its moment about the central axis normal to the plate in terms of the numbered in-plane axes?',
 ['I₁+I₂','I₁+I₂+I₃+I₄','I₁−I₃','I₂−I₄'],
 'The numbered axes 1 and 2 are mutually perpendicular in the plane and cross at O. The perpendicular-axes theorem gives Inormal=I₁+I₂. Original labeled diagram attached.'),
5:('Three forces act along the sides of the original equilateral triangle: F₁=4 N and F₂=2 N in the marked directions. What F₃ cancels their torque about O?',
 ['2 N','4 N','6 N','8 N'],
 'The centroid O is equidistant from all three side lines. Forces F₁ and F₂ turn in the same sense, F₃ in the opposite, so F₃=4+2=6 N. Source arrows attached.'),
6:('A particle of mass m is launched at speed v at 45° to the horizontal. What is its angular momentum about launch point at maximum height?',
 ['zero','mv³/(4√2 g)','mv³/(√2 g)','m²√(2gh³)'],
 'At the apex y=v²/(4g), horizontal momentum pₓ=mv/√2 and vertical momentum vanishes. |r×p|=ypₓ=mv³/(4√2 g).'),
7:('A uniform solid disc rolls without slipping at centre speed v, then rolls up the pictured incline until momentarily at rest. What vertical height does its centre gain?',
 ['3v²/(2g)','3v²/(4g)','v²/(4g)','v²/(2g)'],
 'Initial total kinetic energy is (1/2)Mv²+(1/2)(MR²/2)(v/R)²=3Mv²/4. At maximum height it is Mgh, hence h=3v²/(4g). Source slope and height figure attached.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==9 and sec['printed_key_pdf_page']==18
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==474 and idx['chapterCounts']['Physics|'+CH]==98
 assert set(CARDS)|set(HELD)==set(range(1,8)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[16];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-rotational-motion-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex3','sourcePdf':PDF,'sourcePage':17,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.17 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE III PDF P.17; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':18,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise III p.17: seven reviewed analytical cards and four source diagrams; production unverified')
if __name__=='__main__':main()
