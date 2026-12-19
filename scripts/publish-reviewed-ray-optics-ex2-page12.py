#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise II PDF p.12 (printed p.55)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z03.json'
REVIEW='pdf-ray-optics-ex2-page12-source-review.json';MANIFEST='pdf-ray-optics-ex2-page12-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[3,4,2,4,1,2,1,2,3,2,1]
CODES=['GO0212','GO0213','GO0214','GO0215','GO0216','GO0217','GO0218','GO0219','GO0221','GO0223','GO0225']
HELD={}
# Ordered options read from rendered PDF p.12; grid independently read from rendered p.14.
CARDS={
17:('A biconvex glass lens has focal length 25 cm and index 1.5. One curved-face radius has twice the magnitude of the other. Which radii are possible?', ['100 cm and 50 cm','25 cm and 50 cm','18.75 cm and 37.5 cm','50 cm and 100 cm'], 'For opposite-signed biconvex radii of magnitudes R and 2R, 1/25=(1.5−1)(1/R+1/(2R))=0.75/R. Thus R=18.75 cm and 2R=37.5 cm.'),
18:('A ray enters a small-angle prism of apex angle A and index μ, then emerges normally from its other face. Approximately what is the first-face incidence angle?', ['μA/2','A/(2μ)','2A/μ','μA'], 'Normal emergence means second internal refraction angle r₂=0 and first r₁=A; for small angles Snell’s law gives i≈μA.'),
19:('A plano-convex lens has unknown index and focal length. Which quantity can a spherometer directly measure?', ['focal length','radius of curvature of the curved surface','aperture','refractive index'], 'A spherometer measures sagitta for a known base radius and thereby the curved surface’s radius of curvature.'),
20:('A biconvex lens has power 10 D and equal surface-curvature radii 10 cm. What is the glass refractive index?', ['4/3','9/8','5/3','3/2'], 'P=2(n−1)/R with R=0.10 m, giving 10=20(n−1), so n=3/2.'),
21:('An object is 1.5 times the focal-length magnitude from a concave mirror. Which image-distance expression holds using the source’s focal-length magnitude f?', ['−3f','+1.5f','−1.5f','+3f'], 'With u=−1.5f and mirror focal length −f, the mirror equation gives v=−3f in Cartesian signs.'),
22:('The critical angle from a material into vacuum is 45°. What is light speed in the material?', ['1.5×10⁸ m/s','(3/√2)×10⁸ m/s','√2×10⁸ m/s','3×10⁸ m/s'], 'n=1/sin45°=√2. The speed is c/n=(3/√2)×10⁸ m/s; the rendered second option has 3 over √2, not the lossy text-layer string.'),
23:('A ray enters the right-angle prism perpendicular to the hypotenuse as shown, with hypotenuse/base angle 60° and glass index √3. What is its emergence angle?', ['60°','30°','45°','90°'], 'Normal entry leaves its direction unchanged. At the vertical face internal incidence is 30°; Snell’s law into air gives sin e=√3 sin30°=√3/2, hence e=60°.'),
24:('A convex lens of focal length 20 cm and a concave lens of focal length magnitude 5 cm are separated by d. What d makes a parallel incoming beam leave parallel?', ['25 cm','15 cm','50 cm','30 cm'], 'The first lens focuses a parallel beam 20 cm to its right. To make the second diverging lens send it out parallel, that focus must be 5 cm to its right (virtual object for that lens), so d=20−5=15 cm.'),
25:('An object approaches a concave mirror of focal-length magnitude 20 cm at 40 cm/s. At object distance 60 cm, what is the instantaneous image speed?', ['15 cm/s','20 cm/s','10 cm/s','5 cm/s'], 'At object distance 60 cm the image is 30 cm away. Speed ratio is (v/u)²=(30/60)²=1/4, so image speed=10 cm/s.'),
26:('A biconvex lens has two equal surface-curvature radii 20 cm and material index 1.5. What is its power?', ['+20 D','+5 D','infinite','+2 D'], 'P=2(n−1)/R=2×0.5/0.20=+5 D.'),
27:('Media A and B have light speeds 1.5×10⁸ and 2.0×10⁸ m/s. What is the critical angle from the optically denser medium into the other?', ['arcsin(0.750)','arctan(0.500)','arctan(0.750)','arcsin(0.500)'], 'Medium A has the lower speed and larger index. sin θc=nB/nA=vA/vB=1.5/2.0=0.750.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][16:27]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==440 and idx['chapterCounts']['Physics|'+CH]==100
 assert set(CARDS)|set(HELD)==set(range(17,28)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[11].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q23-prism-ray':(375,235,465,315)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-'+name+'.png' for name in boxes}
 fig_data={name:doc[11].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-17];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q23-prism-ray']] if n==23 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex2','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n-17]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-17],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE II PDF P.12; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':14,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n-17],'printed_key':KEY[n-17],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise II p.12: eleven cards, one prism diagram; no holds; production unverified')
if __name__=='__main__':main()
