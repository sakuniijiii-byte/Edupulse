#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.8 (printed p.51)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z07.json'
REVIEW='pdf-ray-optics-ex1-page8-source-review.json';MANIFEST='pdf-ray-optics-ex1-page8-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,2,2,2,4,2,1,3,1,2,3]
CODES=['GO0075','GO0076','GO0077','GO0078','GO0079','GO0080','GO0081','GO0082','GO0083','GO0084','GO0085']
HELD={74:'The source specifies a dispersive-power ratio 5:3 but does not assign either ratio member to the concave lens. Assigning 5 to the concave lens gives the keyed +9 cm; assigning 3 gives +25 cm, not listed. No unique lens assignment is printed.'}
# Ordered options read from rendered PDF p.8; grid independently read from rendered p.9.
CARDS={
73:('An object and its real image are 25 cm and 40 cm respectively from the two principal foci of a convex lens. What is the approximate lateral magnification?', ['+1.3','−1.3','+1.8','−1.8'], 'Newton form gives |m|=√(image-focus distance/object-focus distance)=√(40/25)≈1.265. A real image is inverted, so m≈−1.3.'),
75:('Two lens materials have dispersive powers 0.024 and 0.036 respectively. Which ordered focal lengths yield an achromatic contact combination?', ['30 cm, −40 cm','30 cm, −45 cm','10 cm, 30 cm','20 cm, −35 cm'], 'Achromat condition ω₁/f₁+ω₂/f₂=0. With ω₁=0.024, ω₂=0.036 and f₁=+30 cm, f₂=−(0.036/0.024)×30=−45 cm.'),
76:('An achromatic convergent doublet has net power +2 D; its converging lens contributes +5 D. What is the ratio of convergent to divergent lens dispersive powers?', ['2:5','3:5','5:2','5:3'], 'The diverging lens power is −3 D. Cancellation of chromatic spread requires 5ωconv=3ωdiv, hence ωconv:ωdiv=3:5.'),
77:('Two lens materials have dispersive powers in ratio 4:3. An achromatic contact pair made of them has net focal length +60 cm. Which component focal lengths are possible?', ['−20 cm and +25 cm','+20 cm and −25 cm','−15 cm and +40 cm','+15 cm and −20 cm'], 'For the achromatic condition, the lower-dispersion converging lens has f=+15 cm and higher-dispersion diverging lens f=−20 cm, so their powers add to 1/60 cm⁻¹.'),
78:('Contact lenses of focal lengths +10 cm and −15 cm form a converging achromat. What ratio of their dispersive powers makes the longitudinal chromatic aberration zero?', ['+3/2','+2/3','−3/2','−2/3'], 'ω₁/f₁+ω₂/f₂=0 gives ω₁/ω₂=−f₁/f₂=10/15=+2/3.'),
79:('A lens material has violet, yellow and red indices 1.66, 1.64 and 1.62 and mean focal length 10 cm. Approximately what is the violet-to-red longitudinal chromatic aberration?', ['0.625 cm','0.125 m','0.02 cm','0 cm'], 'At fixed curvatures, the fractional focal-length difference is approximately (nV−nR)/(nmean−1)=0.04/0.64=0.0625; multiply by 10 cm to get 0.625 cm.'),
80:('A simple convex magnifier has focal length 2.5 cm. What is its angular magnification with the final image at the least distance of distinct vision (25 cm)?', ['25','52','11','1.1'], 'M=1+D/f=1+25/2.5=11.'),
81:('An astronomical telescope in normal adjustment has magnification 8 and lens separation 45 cm. What are the objective and eyepiece focal lengths?', ['40 cm and 5 cm','8 cm and 5 cm','5 cm and 47 cm','20 cm and 5 cm'], 'At normal adjustment fo+fe=45 cm and fo/fe=8, yielding fo=40 cm and fe=5 cm.'),
82:('A compound microscope has objective magnification 7 and total magnification 35. What is the eyepiece magnification?', ['245','5','28','42'], 'Total magnification is the product of objective and eyepiece magnifications; 35/7=5.'),
83:('An astronomical telescope has objective and eyepiece focal lengths 100 cm and 10 cm. What is its signed angular magnification when the final image is at the near point 25 cm?', ['−10','−11','−14','−15'], 'For the final image at the least distance D, M=−(fo/fe)(1+fe/D)=−(100/10)(1+10/25)=−14.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][72:83]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==436 and idx['chapterCounts']['Physics|'+CH]==70
 assert set(CARDS)|set(HELD)==set(range(73,84)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[7].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-73];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':8,'lockOrder':True,
   'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n-73]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n-73],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.8; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[8],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n-73],'printed_key':KEY[n-73],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.8: 10 cards; Q74 held; production unverified')
if __name__=='__main__':main()
