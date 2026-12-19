#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.8 (Q70–82)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z05'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page8-source-review.json'; MANIFEST='pdf-properties-ex1-page8-chapter-manifest.json'
KEY=[2,4,1,2,4,4,4,3,2,2,1,3,1]; CODES=['FL0073','FL0074','FL0117','FL0075','FL0076','FL0077','FL0078','FL0079','FL0080','FL0081','FL0082','FL0083','FL0084']
BOXES={}
HELD={71:'The keyed option (4) is plainly false because halving capillary radius doubles, not quadruples, rise. However the stem asks for the *one* false statement while alternatives (1)–(3) assert universal contact-angle conditions from bulk cohesive/adhesive force magnitudes with a √2 factor, without specifying interfacial energies/geometry. Their truth is not established; hold ambiguous multi-false-cell.'}
CARDS={
70:('A water drop divides into eight equal smaller drops. How does the excess pressure of the original drop compare with each small drop?',
 ['equal','half','one fourth','twice'],
 'Volume division by eight halves radius, while Laplace excess pressure 2T/r doubles in each small drop. Original pressure is half.'),
72:('What most directly indicates how well a liquid wets a given solid surface?',
 ['contact angle','viscosity','liquid surface tension alone','density'],
 'The equilibrium contact angle describes wetting of a particular solid-liquid-air interface; low angle means strong wetting.'),
73:('In a capillary of radius r, water rises height h with mass M. If capillary radius doubles, what is the new risen-water mass?',
 ['4M','2M','M','M/2'],
 'Capillary height h∝1/r. Raised mass ρπr²h∝r, so doubling radius doubles mass.'),
74:('The water raised in a capillary of radius r has gravitational potential energy u₁. At radius 2r the corresponding energy is u₂. What is u₁:u₂?',
 ['2:1','1:2','4:1','1:1'],
 'At fixed liquid/angle, capillary mass M∝r while height h∝1/r. Center-of-mass elevation is h/2, so u= Mgh/2 is radius-independent.'),
75:('Water has surface tension 75 dyne/cm and g=1000 cm/s². A vessel has a circular bottom hole of diameter 0.1 mm. What maximum water height avoids leakage?',
 ['100 cm','75 cm','50 cm','30 cm'],
 'Hole radius=0.005 cm. Capillary pressure 2T/r=30,000 dyne/cm² balances ρgh with ρ≈1 g/cm³, giving h=30 cm.'),
76:('A capillary makes water rise 0.1 m on Earth. On a freely orbiting satellite, to what height will water rise, within the same wetting tube?',
 ['0.1 m','0.98 m','9.8 m','the full capillary length'],
 'Effective gravity in free fall vanishes, eliminating the hydrostatic column opposing wetting; the tube fills along its available length.'),
77:('Soap bubbles of radii 3 cm and 4 cm in vacuum merge isothermally. What is the radius of the merged bubble?',
 ['2.3 cm','4.5 cm','5 cm','7 cm'],
 'Excess internal pressure is 4T/r. Isothermal gas amount ∝PV∝r², so rnew²=3²+4² and rnew=5 cm.'),
78:('Why do small raindrops tend toward a spherical shape?',
 ['liquid density','surface tension','atmospheric pressure','gravity'],
 'A sphere minimizes surface area, and hence surface energy, at fixed volume.'),
79:('Water rises 1.2 mm in a capillary. How high will it rise in a tube of half the radius under otherwise equal conditions?',
 ['1.2 mm','2.4 mm','0.6 mm','0.4 mm'],
 'Jurin rise h=2Tcosθ/(ρgr) is inversely proportional to radius, so it doubles to 2.4 mm.'),
80:('Water rises height h in an Earth capillary. What is its ideal capillary rise on the Moon, with gravity one-sixth as strong?',
 ['6h','h/6','h','zero'],
 'At fixed tube radius/contact angle h∝1/g, giving 6h on the Moon if tube length permits.'),
81:('What approximate meniscus shape occurs in a circular capillary when contact angle is zero, neglecting gravity across the cross-section?',
 ['plane','parabolic','hemispherical','cylindrical'],
 'A completely wetting liquid meets the wall tangentially; in the capillary approximation its curved interface is hemispherical.'),
82:('For which listed contact angle does a wetting liquid rise by capillary action in a narrow tube?',
 ['acute','obtuse','90°','180°'],
 'Rise h∝cosθ is positive for θ<90°, an acute contact angle.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][69:82]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==504 and idx['chapterCounts']['Physics|'+CH]==36
 assert set(CARDS)|set(HELD)==set(range(70,83)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[7];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-70];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':8,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n-70]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n-70],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.8; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[8],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n-70],'printed_key':KEY[n-70],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.8: twelve reviewed surface-tension cards and one ambiguous hold; production unverified')
if __name__=='__main__':main()
