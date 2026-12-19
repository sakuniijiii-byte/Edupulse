#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise II PDF p.14 (Q17–25)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex2z03'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex2-page14-source-review.json'; MANIFEST='pdf-rotational-ex2-page14-chapter-manifest.json'
KEY=[4,1,4,2,4,1,1,4,4]; CODES=['RT0143','RT0145','RT0146','RT0147','RT0148','RT0177','RT0178','RT0179','RT0180']
BOXES={}
HELD={
17:'Keyed “(b) and (d)” includes statement (b), which equates centre of mass with zero total gravitational torque. This is guaranteed only in a uniform gravitational field; statement (a) explicitly says centre of gravity does not always coincide with centre of mass, acknowledging nonuniform fields. Under that same generality (b) is not always true. Hold inconsistent field assumptions.',
20:'The translational-to-total rolling energy ratio for a solid sphere is 5:7, the complement of the 2:7 rotational share already published as Exercise I Q92. Hold semantic duplicate.'
}
CARDS={
18:('A uniform solid sphere, thin circular disc and thin ring of equal mass and radius rotate at the same angular speed about their symmetry axes. Rank the work needed to stop them, ring to disc to sphere.',
 ['Wring>Wdisc>Wsphere','Wsphere>Wdisc>Wring','Wdisc>Wsphere>Wring','Wsphere>Wring>Wdisc'],
 'The stopping work is their rotational energy Iω²/2. Inertia coefficients for ring, disc and solid sphere are 1, 1/2 and 2/5, respectively, so ring>disc>sphere.'),
19:('A force F=(4,5,−6) N acts at (2,0,−3) m. What is its torque about the point (2,−2,−2) m?',
 ['(−8,−4,−7) N·m','(−4,−1,−8) N·m','(−7,−8,−4) N·m','(−7,−4,−8) N·m'],
 'Relative position is (0,2,−1) m; cross product (0,2,−1)×(4,5,−6)=(−7,−4,−8) N·m.'),
21:('A uniform solid sphere spins freely in space while its radius grows at constant mass. Which quantity stays constant in the absence of external torque?',
 ['angular velocity','moment of inertia','rotational kinetic energy','angular momentum'],
 'No external torque means dL/dt=0. Increasing radius increases I, so ω decreases and K=L²/(2I) also changes.'),
22:('A uniform solid disc of mass 100 kg and radius 2 m rolls without slipping at centre speed 20 cm/s. How much work is needed to stop it?',
 ['3 J','30 kJ','2 J','1 J'],
 'Rolling disc total kinetic energy is (3/4)Mv²=(3/4)(100)(0.20)²=3 J, the work magnitude to stop.'),
23:('A uniform solid cylinder of mass 2 kg and radius 4 cm rotates at 3 rpm. What constant opposing torque stops it after 2π complete revolutions?',
 ['2×10⁻⁶ N·m','2×10⁻³ N·m','12×10⁻⁴ N·m','2×10⁶ N·m'],
 'I=MR²/2=0.0016 kg·m², ω₀=3(2π)/60=π/10 rad/s, and 2π revolutions correspond to 4π² radians. Work-energy gives |τ|=(Iω₀²/2)/(4π²)=2×10⁻⁶ N·m.'),
24:('A uniform solid cylinder rolls without slipping uphill at initial speed 4 m/s on a 30° incline, with g=10 m/s². How far along the incline does it travel before stopping?',
 ['2.2 m','1.6 m','1.2 m','2.4 m'],
 'Its total initial energy is (3/4)Mv². At maximum height, Mgs sin30°=(3/4)Mv², giving s=(3×16)/(4×10×0.5)=2.4 m.'),
25:('A force of 3j N acts on a particle at position 2k m. What is the torque about the origin?',
 ['6k N·m','6i N·m','6j N·m','−6i N·m'],
 'τ=r×F=(2k)×(3j)=6(k×j)=−6i N·m.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][16:25]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==478 and idx['chapterCounts']['Physics|'+CH]==120
 assert set(CARDS)|set(HELD)==set(range(17,26)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[13];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-17];ident=f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex2','sourcePdf':PDF,'sourcePage':14,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.14 · {CODES[n-17]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n-17],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE II PDF P.14; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':16,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':14,'publisher_code':CODES[n-17],'printed_key':KEY[n-17],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise II p.14: seven reviewed cards and two source holds; production unverified')
if __name__=='__main__':main()
