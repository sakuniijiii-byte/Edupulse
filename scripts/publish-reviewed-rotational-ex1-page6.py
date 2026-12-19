#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.6 (Q53–62)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z05'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page6-source-review.json'; MANIFEST='pdf-rotational-ex1-page6-chapter-manifest.json'
KEY=[1,4,3,4,3,1,4,1,1,1]; CODES=['RT0053','RT0054','RT0055','RT0114','RT0120','RT0056','RT0057','RT0058','RT0059','RT0060']
BOXES={
 'q58-graph1':(321,103,400,161),
 'q58-graph2':(423,103,507,161),
 'q58-graph3':(321,164,400,222),
 'q58-graph4':(423,164,507,222),
}
HELD={
59:'The question repeats published Q57 on this same page: planar circular motion has angular momentum along the rotation axis, perpendicular to the plane. Only the wording and ordered distractors vary. Hold semantic duplicate.'
}
CARDS={
53:('A rotor of moment of inertia 50 kg·m² slows uniformly from 20 rad/s to rest in 10 seconds. What braking torque magnitude is needed?',
 ['100 N·m','150 N·m','200 N·m','250 N·m'],
 'Angular deceleration magnitude is 20/10=2 rad/s²; |τ|=I|α|=50×2=100 N·m.'),
54:('A force F=(2,0,−3) N acts at r=(0,0.5,−2) m. Find its torque about the point (2,0,−3) m.',
 ['(−3,−4.5,−1) N·m','(3,6,−1) N·m','(−20,4,1) N·m','(−1.5,−4,−1) N·m'],
 'Relative position is (−2,0.5,1) m; cross product (−2,0.5,1)×(2,0,−3)=(−1.5,−4,−1) N·m.'),
55:('A ladder leaning against a smooth vertical wall is at risk of slipping. For unchanged floor friction and ladder loading, which listed adjustment reduces the needed friction?',
 ['decrease ladder length','increase ladder length','increase its inclination above the floor','decrease its inclination above the floor'],
 'For a uniform ladder at a smooth wall, horizontal wall reaction and required floor friction decrease relative to the floor normal as the inclination increases (required μ≥(1/2)cotθ). The answer assumes floor friction is available, as the original equilibrium question does.'),
56:('For torque vector τ=r×F about the origin, which pair of dot products is always zero?',
 ['r·τ=0 and F·τ≠0','r·τ≠0 and F·τ=0','r·τ>0 and F·τ<0','r·τ=0 and F·τ=0'],
 'A vector cross product is perpendicular to each of its factors, so both scalar products vanish (including the zero-torque case).'),
57:('For a mass rotating in a plane around a fixed point, in which direction is its angular momentum vector?',
 ['along the radius','tangent to its orbit','normal to the plane of rotation','at 45° to the plane'],
 'L=r×p is perpendicular to the orbit plane by the right-hand rule. A second semantically identical source question, Q59, is held.'),
58:('For a rigid body with fixed moment of inertia I, which original graph of angular momentum J against angular velocity ω is correct?',
 ['line through origin with positive slope','decreasing hyperbola','straight line with negative slope','upward-curved increasing graph'],
 'J=Iω for a fixed axis and constant I, so the graph is a straight line through the origin with positive slope I. All four source graph choices are attached in order.'),
60:('A thin ring of mass 10 kg and diameter 0.4 m rotates about its normal central axis at 1200 rpm. What pair gives its moment of inertia and angular momentum?',
 ['0.4 kg·m² and 50.28 J·s','0.4 kg·m² and 0.4 J·s','50.28 kg·m² and 0.4 J·s','0.4 kg·m² and zero'],
 'I=MR²=10(0.2)²=0.4 kg·m². Angular speed 1200/60×2π=40π rad/s, so L=16π≈50.27 J·s.'),
61:('Two bodies have moments of inertia 9 and 1 kg·m² but equal rotational kinetic energies. What is the ratio of their angular momenta?',
 ['3:1','1:3','9:1','1:9'],
 'K=L²/(2I). Equal K means L∝√I, so L₁:L₂=√9:√1=3:1.'),
62:('A fan of moment of inertia 0.6 kg·m² reaches 0.5 revolutions per second. What is its angular momentum magnitude?',
 ['0.6π kg·m²/s','6π kg·m²/s','3π kg·m²/s','π/6 kg·m²/s'],
 'ω=0.5×2π=π rad/s; L=Iω=0.6π kg·m²/s.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][52:62]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==468 and idx['chapterCounts']['Physics|'+CH]==50
 assert set(CARDS)|set(HELD)==set(range(53,63)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[5];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-53];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[figs[f'q58-graph{i}']] for i in range(1,5)] if n==58 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':6,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n-53]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n-53],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.6; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[6],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n-53],'printed_key':KEY[n-53],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.6: nine reviewed cards, one duplicate hold and four source graphs; production unverified')
if __name__=='__main__':main()
