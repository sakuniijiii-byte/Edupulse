#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.6 (Q46–57)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z03'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page6-source-review.json'; MANIFEST='pdf-properties-ex1-page6-chapter-manifest.json'
KEY=[1,1,1,3,4,1,1,4,4,1,1,1]; CODES=['FL0049','FL0050','FL0051','FL0052','FL0053','FL0054','FL0055','FL0056','FL0057','FL0058','FL0059','FL0060']
BOXES={'q46-duct':(120,120,219,153),'q46-graph1':(93,164,160,223),'q46-graph2':(204,164,265,223),'q46-graph3':(93,225,160,285),'q46-graph4':(204,225,265,285)}
HELD={
50:'The radius-halving continuity problem gives velocity ratio four, identical to already published Q43’s half-diameter pipes in series. Hold direct duplicate.',
55:'Identifying aircraft dynamic lift as a Bernoulli application is already required to answer Q49’s aircraft-wing dynamic-lift calculation on the same page. Hold semantic repeat.',
56:'Changing tube radius from 0.2 cm to 0.1 cm and obtaining fourfold speed repeats Q43’s same half-diameter, fourfold-velocity continuity calculation. Hold direct duplicate.'
}
CARDS={
46:('The original sketch shows water in a horizontal frictionless duct narrowing along +x. Which original graph gives pressure P along the duct axis?',
 ['graph (1): pressure drops across the narrowing','graph (2): pressure rises','graph (3): pressure stays constant','graph (4): local dip then recovery'],
 'Continuity raises speed in the narrow region. At equal elevation Bernoulli requires lower static pressure there, original graph (1). Duct sketch and ordered source plots are retained.'),
47:('A 5 m deep tank initially drains through a 1 cm² hole at its bottom. What is initial water volume flow rate (g≈10 m/s²)?',
 ['10⁻³ m³/s','10⁻⁴ m³/s','10 m³/s','10⁻² m³/s'],
 'Torricelli speed √(2gh)=√100=10 m/s; Q=Av=10⁻⁴×10=10⁻³ m³/s.'),
48:('Water pressure in a pipe is 3.0×10⁵ Pa with tap open and 3.5×10⁵ Pa with tap closed. What is open-flow speed for water density ≈1000 kg/m³?',
 ['10 m/s','5 m/s','20 m/s','15 m/s'],
 'Dynamic pressure difference=0.5×10⁵ Pa=½ρv²; v=√(2×5×10⁴/1000)=10 m/s.'),
49:('Air speed under an aeroplane wing is v and over it √2v. With density ρ and wing area A, what is idealized dynamic lift?',
 ['ρv²A','√2ρv²A','½ρv²A','2ρv²A'],
 'Bernoulli gives Δp=½ρ[(√2v)²−v²]=½ρv²; lift=AΔp. The upper speed radical is checked in rendered print.'),
51:('A steady incompressible stream enters a pipe at radius ratio 3:2 relative to its exit. What is entry:exit speed ratio?',
 ['4:9','9:4','8:27','1:1'],
 'Continuity A₁v₁=A₂v₂; ventry/vexit=(rexit/rentry)²=(2/3)²=4/9.'),
52:('An aeroplane of mass 3×10⁴ kg and total wing area 120 m² flies level. With g=10 m/s², what pressure difference supports it in kPa?',
 ['2.5','5.0','10.0','12.5'],
 'Balance lift ΔpA=mg: Δp=(3×10⁴×10)/120=2500 Pa=2.5 kPa.'),
53:('Which principle underlies a scent sprayer?',
 ['Charles’s law','Archimedes’s principle','Boyle’s law','Bernoulli’s theorem'],
 'Fast-moving air over the pickup tube lowers static pressure; the higher reservoir pressure lifts liquid into the stream.'),
54:('What conservation law is expressed by Bernoulli’s equation for steady, inviscid, incompressible flow along a streamline?',
 ['angular momentum','density','momentum','energy'],
 'The pressure, kinetic and gravitational potential energy terms sum to a constant along an ideal streamline.'),
57:('A small water droplet falls through a very large height h in air. How does its final speed depend on further increases in h after terminal speed is reached?',
 ['almost independent of h','proportional to √h','proportional to h','inversely proportional to h'],
 'At sufficiently large fall distance, drag balances weight and the drop approaches terminal velocity, nearly independent of additional height.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][45:57]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==502 and idx['chapterCounts']['Physics|'+CH]==17
 assert set(CARDS)|set(HELD)==set(range(46,58)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[5];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-46];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q46-duct']] if n==46 else []
  optfigs=[[figs[f'q46-graph{k}']] for k in range(1,5)] if n==46 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':6,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n-46]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n-46],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.6; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[6],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n-46],'printed_key':KEY[n-46],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.6: nine reviewed fluids cards, five source figures and three duplicate holds; production unverified')
if __name__=='__main__':main()
