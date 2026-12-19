#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.3 (Q11–24)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Solids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z02'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page3-source-review.json'; MANIFEST='pdf-properties-ex1-page3-chapter-manifest.json'
KEY=[1,1,2,3,2,3,1,4,1,2,2,4,3,2]; CODES=['FL0011','FL0012','FL0013','FL0014','FL0015','FL0016','FL0018','FL0020','FL0022','FL0023','FL0024','FL0025','FL0026','FL0027']
BOXES={'q17-load-elongation':(174,675,270,744)}
HELD={
12:'A loaded metal wire suddenly breaking does not specify how released elastic energy is partitioned among fracture, kinetic energy, sound and heat, or the thermomechanical response. The keyed temperature rise is not established by the stated conditions; hold.',
13:'“Work done” after suspending 0.5 kg and extending 3 mm does not say whether gravitational work mgΔL≈0.0147 J or quasi-static strain energy ½mgΔL≈0.00735 J is requested. Printed answer (2) assumes the latter without stating a loading process; hold.',
18:'The keyed force YA for a steel wire to “make its length double” applies Hooke’s linear Young-modulus law at 100% tensile strain, far beyond the elastic range and breaking point of steel. Hold unphysical extrapolation.'
}
CARDS={
11:('Equal-length same-material wires have diameters in the ratio 1:2 and carry the same force. What is the ratio of elastic energy per unit volume in the narrower wire to the wider?',
 ['16:1','4:1','2:1','1:1'],
 'Energy density=stress²/(2Y), stress F/A∝1/d². Stresses differ 4:1, so energy densities differ 16:1.'),
14:('A wire of diameter 1 mm has Young modulus 2×10¹¹ N/m² and maximum allowed strain 10⁻³. What maximum suspended weight follows?',
 ['110 N','125 N','157 N','168 N'],
 'F=Y ε A=2×10¹¹×10⁻³×π(0.0005)²≈157 N.'),
15:('A wire of length ℓ, radius r extends by e under F. Another of the same material has length 2ℓ, radius 2r and tension 2F. What is its extension?',
 ['0.5e','1.0e','1.5e','2.0e'],
 'ΔL∝FL/r². New ratio is 2×2/(2²)=1, so extension stays e.'),
16:('What force produces 0.2% elongation in brass wire of diameter 0.6 mm and Young modulus 0.9×10¹¹ N/m²?',
 ['nearly 17 N','nearly 34 N','nearly 51 N','nearly 68 N'],
 'F=YεA=0.9×10¹¹×0.002×π(0.0003)²≈50.9 N.'),
17:('The attached source load-versus-elongation plot shows four equal-length wires of one material. Which labeled line is the thinnest?',
 ['OA','OB','OC','OD'],
 'Slope load/extension=YA/L, so smallest cross-section gives the shallowest line, OA.'),
19:('A brass rod has diameter 4 mm and Young modulus 9×10¹⁰ N/m². What force gives 0.1% tensile strain?',
 ['360π N','36 N','144π×10³ N','36π×10⁵ N'],
 'A=π(0.002)² m². F=YAε=9×10¹⁰×4π×10⁻⁶×0.001=360π N.'),
20:('For an isotropic stable linear elastic material, which listed value cannot be Poisson’s ratio?',
 ['0.1','0.7','0.2','0.5'],
 'The isotropic stability bound is −1<ν<0.5 (with 0.5 an incompressible limiting case). 0.7 exceeds the bound.'),
21:('Equal loads hang from two wires with radii r₁ and r₂. What is stress in wire 2 divided by stress in wire 1?',
 ['r₁/r₂','r₁²/r₂²','(r₁/r₂)^(5/2)','√(r₁/r₂)'],
 'σ=F/(πr²), so σ₂/σ₁=r₁²/r₂². Fraction and exponent order checked on rendered page.'),
22:('A liquid of bulk modulus 2100 MPa has its volume reduced by 0.004%. What pressure increase is required?',
 ['188 kPa','8.4 kPa','18.8 kPa','84 kPa'],
 'Δp=B|ΔV|/V=2.1×10⁹×0.00004=84,000 Pa=84 kPa.'),
23:('For wire tensile stress S and Young modulus Y, what is elastic energy stored per unit volume?',
 ['S/(2Y)','2Y/S²','S²/(2Y)','2S²Y'],
 'Strain=S/Y; strain energy density=½stress×strain=S²/(2Y).'),
24:('At fixed hydraulic stress, how does fractional volume change magnitude scale with bulk modulus B?',
 ['proportional to B','proportional to 1/B','proportional to B²','proportional to B⁻²'],
 'From B=|Δp|/(|ΔV|/V), fixed pressure change gives |ΔV|/V=|Δp|/B.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][10:24]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==498 and idx['chapterCounts']['Physics|'+CH]==9
 assert set(CARDS)|set(HELD)==set(range(11,25)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[2];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-solids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-11];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':3,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n-11]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n-11],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.3; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[3],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n-11],'printed_key':KEY[n-11],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.3: eleven reviewed elasticity cards, one graph and three holds; production unverified')
if __name__=='__main__':main()
