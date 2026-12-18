#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.5 (printed p.48)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z04.json'
REVIEW='pdf-ray-optics-ex1-page5-source-review.json';MANIFEST='pdf-ray-optics-ex1-page5-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[4,2,2,4,1,3,1,2,2,1]
CODES=['GO0104','GO0043','GO0044','GO0045','GO0046','GO0047','GO0048','GO0049','GO0050','GO0051']
HELD={}
# Ordered options read from rendered PDF p.5; grid independently read from rendered p.9.
CARDS={
39:('Light of frequency 2×10¹⁴ Hz has wavelength 5000 Å inside a material. What is the material refractive index?', ['1.33','1.40','1.50','3.00'], 'The material speed is νλ=(2×10¹⁴)(5×10⁻⁷)=1×10⁸ m/s; c/v=3.00.'),
40:('A thin glass prism has angle 4.5° and refractive index 1.52. What is its minimum deviation approximately?', ['1.5°','2.3°','4.5°','2°'], 'The thin-prism approximation gives δmin≈(n−1)A=0.52×4.5°=2.34°, closest to 2.3°.'),
41:('An equilateral prism has equal incidence and emergence angles, each three quarters of the prism angle. What is the deviation?', ['60°','30°','45°','120°'], 'For A=60°, i=e=45° and δ=i+e−A=30°. The stated refractive index is not needed for this geometrical relation.'),
42:('A glass prism has red and violet refractive indices 1.51 and 1.52. What is its dispersive power approximately?', ['0.015','0.020','0.011','0.019'], 'Using mean index (1.51+1.52)/2=1.515, ω=(nV−nR)/(nmean−1)=0.01/0.515≈0.0194.'),
43:('Crown glass has refractive indices for red, yellow and violet of 1.5140, 1.5170 and 1.5318. Flint glass has 1.6434, 1.6499 and 1.6852. What are their respective dispersive powers?', ['0.034 and 0.064','0.064 and 0.034','1.00 and 0.064','0.034 and 1.0'], 'Using yellow as mean: crown=(1.5318−1.5140)/(1.5170−1)≈0.034; flint=(1.6852−1.6434)/(1.6499−1)≈0.064.'),
44:('A thin prism of angle 4° and refractive index 1.54 is combined oppositely with a thin prism of index 1.72 for dispersion with no net mean deviation. What is the second prism angle?', ['5.33°','4°','3°','2.6°'], 'For opposite thin prisms, cancelling mean deviations requires (1.54−1)×4°=(1.72−1)A₂; A₂=3°.'),
45:('A prism has apex angle 60° and minimum deviation 30°. What is its refractive index?', ['√2','2','3/2','4/3'], 'n=sin((A+δmin)/2)/sin(A/2)=sin45°/sin30°=√2.'),
46:('A prism of angle A has its second face silvered. A ray incident on the first face at 2A returns along the same path. What is its refractive index?', ['2 sin A','2 cos A','(1/2)cos A','tan A'], 'Retracing after reflection requires normal incidence at the silvered surface, giving first-face refracted angle A. Snell’s law yields n=sin(2A)/sin A=2cos A.'),
47:('A ray passes through the isosceles right prism ABC along the path shown in the source diagram. What is the minimum prism refractive index?', ['4/3','√2','1.5','√3'], 'The internal reflection at the second surface is at 45° incidence. Total internal reflection requires θc≤45°, hence n≥1/sin45°=√2.'),
48:('Which of the four original plotted curves shows prism deviation δ versus incidence angle i?', ['the U-shaped curve with a minimum','the decreasing curve','the rising straight line','the horizontal line'], 'Deviation falls to a nonzero minimum at the symmetric path, then rises with incidence angle. Only original graph 1 has that shape.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][38:48]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==433 and idx['chapterCounts']['Physics|'+CH]==37
 assert set(CARDS)|set(HELD)==set(range(39,49)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[4].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q47-prism-path':(468,362,574,461),'q48-option1':(341,573,416,644),'q48-option2':(469,573,540,644),'q48-option3':(341,662,416,732),'q48-option4':(469,662,540,732)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex1-'+name+'.png' for name in boxes}
 fig_data={name:doc[4].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-39];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q47-prism-path']] if n==47 else []
  optfigs=[[figs[f'q48-option{i}']] for i in range(1,5)] if n==48 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':5,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n-39]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n-39],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs, 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.5; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[5],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n-39],'printed_key':KEY[n-39],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.5: 10 cards, one diagram and four ordered graph options; no holds; production unverified')
if __name__=='__main__':main()
