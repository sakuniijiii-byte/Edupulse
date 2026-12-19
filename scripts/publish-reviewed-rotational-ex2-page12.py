#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise II PDF p.12 (Q1–7)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex2z01'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex2-page12-source-review.json'; MANIFEST='pdf-rotational-ex2-page12-chapter-manifest.json'
KEY=[4,1,2,3,3,2,1]; CODES=[f'RT{n:04}' for n in range(124,131)]
BOXES={
 'q03-string-through-hole':(119,420,228,502),
 'q05-three-shells-axis':(392,176,513,236),
 'q07-masses-rod-axis':(354,560,534,625),
}
HELD={}
CARDS={
1:('A uniform solid cylinder of mass 50 kg and radius 0.5 m is mounted on a frictionless axle. What string tension at its rim produces angular acceleration 2 revolutions per second squared?',
 ['25 N','50 N','78.5 N','157 N'],
 'I=MR²/2=6.25 kg·m² and α=4π rad/s². Thus tension T=Iα/R=50π≈157 N.'),
2:('For a solid sphere on an incline, what is the ratio of its acceleration rolling without slipping to its acceleration sliding without rotating on a frictionless incline?',
 ['5:7','2:3','2:5','7:5'],
 'The rolling sphere has a=(5/7)g sinθ while a sliding nonrotating mass has g sinθ. Their ratio is 5:7.'),
3:('A particle on a smooth table moves at speed v₀ in a circle of radius R₀, its string passing through a smooth central hole. What is its final kinetic energy when the string is pulled slowly to radius R₀/2?',
 ['(1/4)mv₀²','2mv₀²','(1/2)mv₀²','mv₀²'],
 'The tension is radial, so angular momentum mrv is conserved. Halving r doubles v, quadrupling initial (1/2)mv₀² to 2mv₀². Source apparatus retained.'),
4:('A horizontal rod of weight W rests on two parallel supports A and B separated by d. Its centre of mass is x from A. What is the reaction at A?',
 ['Wd/x','W(d−x)/x','W(d−x)/d','Wx/d'],
 'Taking moments about B gives R_A d=W(d−x), hence R_A=W(d−x)/d.'),
5:('Three identical thin spherical shells, each of mass m and radius r, are arranged as in the original figure. Axis XX′ goes through the top shell centre and is tangent to both lower shells. What is total inertia?',
 ['3mr²','16mr²/5','4mr²','11mr²/5'],
 'Each shell about a diameter gives 2mr²/3. Each lower shell has its centre distance r from XX′, adding mr². Sum 2/3+2(2/3+1)=4 in units mr². Original shell geometry retained.'),
6:('A car travels at 54 km/h with wheel radius 0.45 m and wheel inertia 3 kg·m². If each wheel stops uniformly in 15 s, what mean braking torque magnitude acts on a wheel?',
 ['2.86 N·m','6.66 N·m','8.58 N·m','10.86 N·m'],
 '54 km/h=15 m/s, so ω₀=v/R=33.33 rad/s. Torque magnitude is Iω₀/t=(3)(33.33)/15≈6.67 N·m.'),
7:('Masses m₁ and m₂ are at the ends of a weightless rod of length L. An axis crosses the rod a distance x from m₁. Which x minimizes the rotational work to reach a fixed angular speed?',
 ['m₂L/(m₁+m₂)','m₁L/(m₁+m₂)','m₁L/m₂','m₂L/m₁'],
 'I=m₁x²+m₂(L−x)². Setting dI/dx=0 gives x=m₂L/(m₁+m₂). At fixed ω, work K=Iω²/2 is also minimized. Original axis diagram retained.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==476 and idx['chapterCounts']['Physics|'+CH]==106
 assert set(CARDS)|set(HELD)==set(range(1,8)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[11];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex2','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE II PDF P.12; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':16,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise II p.12: seven reviewed previous-year cards and three source diagrams; production unverified')
if __name__=='__main__':main()
