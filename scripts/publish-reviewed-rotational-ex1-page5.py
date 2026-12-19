#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.5 (Q38–52)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z04'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page5-source-review.json'; MANIFEST='pdf-rotational-ex1-page5-chapter-manifest.json'
KEY=[2,2,1,2,3,2,2,2,4,1,2,1,3,3,3]; CODES=[f'RT{n:04}' for n in range(38,53)]
BOXES={'q38-wood-steel-pivots':(83,147,259,204)}
HELD={
48:'Printed choices (2) and (3) are both π/15 N·m, yet only the second is keyed. The calculation does give π/15 N·m but cannot distinguish two identical printed answer positions. Hold duplicate answer choices.',
50:'Printed vector r=(3,2,3) is given in newtons while vector F=(2,−3,4) at the point is given in metres, reversing the units of position and force. Honoring the printed units gives r_position×F_force=(−17,6,13) N·m, choice 4; the keyed choice 3 instead treats the labeled r as position and labeled F as force. Hold dimensional and answer contradiction rather than silently swapping units.'
}
CARDS={
38:('In the original two half-wood, half-steel scale drawings, the same force acts at the same distance from a left pivot. Which configuration has the larger angular acceleration?',
 ['wood nearer pivot, steel farther (a)','steel nearer pivot, wood farther (b)','same in both','insufficient information'],
 'In (b) denser steel is closer to the pivot, so its moment of inertia is smaller than in (a) for the same applied torque and geometry. Hence α=τ/I is larger in (b). The original diagrams show both pivots and force points.'),
39:('A string tangent to a disc of radius 0.5 m is pulled by 10 N. What is the torque magnitude about its geometric central axis?',
 ['2.5 N·m','5 N·m','10 N·m','20 N·m'],
 'The tangential force has a 0.5 m lever arm, so τ=FR=10×0.5=5 N·m.'),
40:('Using the preceding disc with I=2 kg·m² and tangential force 10 N at radius 0.5 m, what is its angular acceleration?',
 ['2.5 rad/s²','5 rad/s²','10 rad/s²','20 rad/s²'],
 'The previous question gives τ=5 N·m. Therefore α=τ/I=5/2=2.5 rad/s².'),
41:('Starting from rest, what is the preceding disc’s angular velocity after 2 seconds under its constant 2.5 rad/s² acceleration?',
 ['2.5 rad/s','5 rad/s','10 rad/s','20 rad/s'],
 'With initial angular speed zero, ω=αt=(2.5)(2)=5 rad/s.'),
42:('What is the preceding disc’s change in angular momentum over its first 2 seconds under constant 5 N·m torque?',
 ['2.5 kg·m²/s','5 kg·m²/s','10 kg·m²/s','20 kg·m²/s'],
 'Angular impulse equals τt=(5 N·m)(2 s)=10 kg·m²/s.'),
43:('Starting from rest, through how many radians does the preceding disc turn in 2 seconds at 2.5 rad/s²?',
 ['2.5 rad','5 rad','10 rad','20 rad'],
 'θ=(1/2)αt²=(1/2)(2.5)(2²)=5 radians.'),
44:('A particle of mass m has radius of gyration K about the rotation axis and angular acceleration α. What is its net torque?',
 ['(1/2)mK²α','mK²α','mK²/α','(1/4)mK²α²'],
 'I=mK² by definition; hence τ=Iα=mK²α.'),
45:('A grinding stone rotates at 600 rad/s using 1.2 kW of mechanical power. What is its effective torque?',
 ['1 N·m','2 N·m','3 N·m','4 N·m'],
 'P=τω so τ=1200 W/(600 rad/s)=2 N·m.'),
46:('To change the rotational state of a rigid body about its axis, which listed influence must be applied?',
 ['pressure','force without a specified lever arm','momentum','torque'],
 'Angular acceleration about an axis requires a net torque. A force through the axis can have zero torque.'),
47:('A wheel of moment of inertia 5×10⁻³ kg·m² spins initially at 20 revolutions/s. What torque magnitude stops it uniformly in 10 seconds, expressed in ×10⁻² N·m?',
 ['2π','2.5π','4π','4.5π'],
 'ω₀=20(2π)=40π rad/s; |α|=4π rad/s², giving |τ|=(5×10⁻³)(4π)=2π×10⁻² N·m.'),
49:('A constant torque changes angular momentum from A₀ to 4A₀ in four seconds. What is its magnitude?',
 ['3A₀/4','A₀','4A₀','12A₀'],
 'τ=ΔL/Δt=(4A₀−A₀)/4 s=3A₀/(4 s). The printed options suppress an explicit per-second unit.'),
51:('What happens to a body under a nonzero constant net torque about its axis?',
 ['it keeps its state or moves straight at constant speed','it acquires linear acceleration only','it acquires angular acceleration','it rotates with constant angular velocity'],
 'For fixed moment of inertia, τ=Iα, so a nonzero constant torque produces angular acceleration.'),
52:('With zero net external torque about a chosen origin, which listed quantity is conserved?',
 ['force','linear momentum','angular momentum','angular impulse'],
 'τext=dL/dt=0, so angular momentum about that origin remains constant.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][37:52]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==467 and idx['chapterCounts']['Physics|'+CH]==37
 assert set(CARDS)|set(HELD)==set(range(38,53)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[4];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-38];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':5,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n-38]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n-38],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.5; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[5],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n-38],'printed_key':KEY[n-38],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.5: thirteen reviewed cards, two holds and one source diagram; production unverified')
if __name__=='__main__':main()
