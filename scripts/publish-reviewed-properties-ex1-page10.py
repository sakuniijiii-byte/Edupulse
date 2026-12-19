#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.10 (Q96–106)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z07'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page10-source-review.json'; MANIFEST='pdf-properties-ex1-page10-chapter-manifest.json'
KEY=[1,2,1,1,3,2,4,1,4,4,1]; CODES=['FL0098','FL0099','FL0100','FL0101','FL0102','FL0103','FL0104','FL0105','FL0106','FL0107','FL0108']
BOXES={}
HELD={
100:'Curvature radius for contacting 0.03/0.04 cm soap bubbles is the same 1/R=1/r₁−1/r₂ calculation as published Q89 (4/5 cm bubbles), only numerical scale differs. Hold semantic duplicate.',
102:'“At which angle liquid will not wet solid” with keyed obtuse angle repeats published Q91 word-for-word in substance. Hold direct duplicate.'
}
CARDS={
96:('A wetting-water capillary supports a 75×10⁻⁴ N column by surface tension 6×10⁻² N/m. What is its internal circumference?',
 ['12.5×10⁻² m','6.5×10⁻² m','0.5×10⁻² m','1.25×10⁻² m'],
 'For wetting water F=T×circumference. Thus C=0.0075/0.06=0.125 m=12.5×10⁻² m.'),
97:('Two equal mercury drops of radius R merge. What is total surface energy before:after merging?',
 ['1:2^(1/3)','2^(1/3):1','2:1','1:2'],
 'Final radius=2^(1/3)R. Before area=2×4πR², after=2^(2/3)×4πR²; ratio before/after=2^(1/3).'),
98:('For equal liquid and surface tension, which drop diameter has the greatest internal excess pressure?',
 ['0.200 μm','20.0 μm','200 μm','2.0 μm'],
 'Laplace pressure for one surface is 2T/r, largest at smallest radius (0.200 μm diameter).'),
99:('A water drop of diameter 0.2 cm breaks into 1000 equal droplets. With T=7×10⁻² N/m, what work creates the new surfaces?',
 ['7.9×10⁻⁶ J','5.92×10⁻⁶ J','2.92×10⁻⁶ J','1.92×10⁻⁶ J'],
 'Initial radius 10⁻³ m; each new radius r/10. Final total area 10 times initial, so ΔE=9×4πr²T≈7.92×10⁻⁶ J.'),
101:('If creating a soap bubble of radius R costs surface energy W, what is the surface energy cost of creating one of radius 2R?',
 ['2W','4W','W/2','W/4'],
 'Soap film has two interfaces, but both energies scale with area R²; doubling R quadruples W. Source prints fourth choice with duplicated numeral (3); ordinal is preserved.'),
103:('For a wetting water capillary of internal radius 1/28 cm and water surface tension 70 dyne/cm, what rise is expected (ρ≈1 g/cm³, g≈980 cm/s²)?',
 ['4 cm','2 cm','14 cm','18 cm'],
 'h=2T/(ρgr)=140/(980/28)=4 cm with zero contact angle as specified in print.'),
104:('A thin liquid film changes area from 6×10 cm² to 12×10 cm² under surface tension 20 dyne/cm. What work is required?',
 ['120 J','120 erg','1200 J','2400 erg'],
 'Film has two surfaces: ΔA=60 cm² each, so ΔE=2TΔA=2×20×60=2400 erg.'),
105:('What surface energy is required to create a soap bubble of radius 0.2 m when T=60×10⁻³ N/m?',
 ['24π×10⁻⁴ J','8π×10⁻⁴ J','96π×10⁻⁴ J','192π×10⁻⁴ J'],
 'Two surfaces give E=2×4πr²T=8π×0.2²×0.06=192π×10⁻⁴ J.'),
106:('Why does adding detergent help remove greasy stains? Choose the correct pair of printed statements.',
 ['reduces oil-water surface tension and surrounds/suspends dirt','increases oil-water surface tension only','increases viscosity and surrounds dirt','surrounds dirt only'],
 'Detergent lowers oil-water interfacial tension and forms aggregates around grease, suspending dirt. Original (b) and (d) are true.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][95:106]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==506 and idx['chapterCounts']['Physics|'+CH]==56
 assert set(CARDS)|set(HELD)==set(range(96,107)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[9];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-96];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':10,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n-96]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n-96],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.10; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n-96],'printed_key':KEY[n-96],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.10: nine reviewed surface-tension cards and two duplicate holds; production unverified')
if __name__=='__main__':main()
