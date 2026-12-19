#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.5 (Q33–45)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z02'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page5-source-review.json'; MANIFEST='pdf-properties-ex1-page5-chapter-manifest.json'
KEY=[3,2,1,3,3,3,1,3,3,1,1,4,3]; CODES=['FL0036','FL0037','FL0038','FL0039','FL0040','FL0041','FL0042','FL0043','FL0044','FL0045','FL0046','FL0047','FL0048']
BOXES={}
HELD={
39:'Pascal’s law says an externally applied pressure increment is transmitted undiminished through a confined fluid. The stem instead claims the absolute pressure is equal “in all parts”, contradicted by hydrostatic depth dependence. Hold source/key wording contradiction.',
41:'A hydraulic press operating by Pascal’s law is the same one-step device/principle question as published Q37’s hydraulic lift on this page. Hold semantic duplicate.',
42:'A submerged wooden block has constant buoyancy while fully immersed if drag is neglected, but a real ascent encounters speed-dependent drag and then partial emergence. The stem does not specify neglect of drag or ascent interval; keyed constant acceleration is not generally entailed. Hold.'
}
CARDS={
33:('What happens to the water level when an ordinary piece of pure ice floating in water melts?',
 ['rises','falls','stays unchanged','changes erratically'],
 'Floating ice displaces its own weight of water; melted ice occupies that same displaced volume, so level remains unchanged.'),
34:('A metal sample reads 210 g-equivalent in air and 180 g-equivalent in water. Which statement about its density is correct?',
 ['3 g/cm³','7 g/cm³','four times the unknown-liquid density','it floats in water'],
 'The 30 g-equivalent buoyancy represents 30 cm³ of water, so density=210/30=7 g/cm³. The additional 120 g-equivalent unknown-liquid reading is not needed.'),
35:('What physical quantity is measured in torr?',
 ['pressure','density','volume','flux'],
 'One torr is about 1/760 atmosphere, a unit of pressure.'),
36:('A sphere floats with one-third of its volume above water. In another liquid it floats with three-fourths above. What is that liquid’s density in g/cm³?',
 ['4/9','9/4','8/3','3/8'],
 'Sphere density=(2/3)ρwater. In new liquid one-quarter submerged, so ρliquid=ρsphere/(1/4)=8/3 g/cm³.'),
37:('Which of these devices operates by Pascal’s law?',
 ['sprayer','Venturimeter','hydraulic lift','aneroid barometer'],
 'A hydraulic lift transmits pressure through a confined fluid to produce force multiplication.'),
38:('An object of weight W and density ρ is fully submerged in a fluid of density ρ₁. What is its apparent weight?',
 ['W(ρ−ρ₁)','(ρ−ρ₁)/W','W(1−ρ₁/ρ)','W/(ρ−ρ₁)'],
 'Displaced fluid weighs ρ₁gV=(ρ₁/ρ)W; apparent weight is W−buoyancy=W(1−ρ₁/ρ).'),
40:('A body reads 5 N in air and 2 N when submerged in water. What is its buoyant force?',
 ['7 N','9 N','3 N','none of these'],
 'The loss of apparent weight equals buoyancy: 5−2=3 N.'),
43:('Two water pipes in series have diameters 2×10⁻² m (P) and 4×10⁻² m (Q). How does the flow speed in P compare with Q?',
 ['four times','twice','half','one quarter'],
 'For steady incompressible flow Av is constant, and AP=AQ/4, so vP=4vQ.'),
44:('A spray pump has tube radius R and n outlet holes each of radius r. At speed v in the tube, what is ejection speed from each hole?',
 ['(v/n)(R/r)','(v/n)(R/r)^(1/2)','(v/n)(R/r)^(3/2)','(v/n)(R/r)²'],
 'Continuity gives πR²v=nπr²veject, hence veject=(v/n)(R/r)².'),
45:('Water leaves a tap at 1.0 m/s through area 10⁻⁴ m². For a steady stream under constant pressure, what is its area 0.15 m below?',
 ['5.0×10⁻⁴ m²','1.0×10⁻⁴ m²','5.0×10⁻⁵ m²','2.0×10⁻⁵ m²'],
 'Bernoulli/free fall gives v²=1²+2g(0.15)≈4 and v≈2 m/s. Continuity halves area to 5×10⁻⁵ m².'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][32:45]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==501 and idx['chapterCounts']['Physics|'+CH]==7
 assert set(CARDS)|set(HELD)==set(range(33,46)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[4];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-33];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':5,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n-33]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n-33],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.5; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[5],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n-33],'printed_key':KEY[n-33],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.5: ten reviewed fluids cards and three wording/duplicate holds; production unverified')
if __name__=='__main__':main()
