#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise III PDF p.15 (printed p.58)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex3z01.json'
REVIEW='pdf-ray-optics-ex3-page15-source-review.json';MANIFEST='pdf-ray-optics-ex3-page15-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,4,2,4,4,4,2,2,2]
CODES=['GO0156','GO0143','GO0157','GO0158','GO0169','GO0159','GO0161','GO0105','GO0109']
HELD={9:'Total internal reflection requires incidence strictly greater than the critical angle arcsin(3/4). Printed choice 2 says equal to OR greater than, but at equality the limiting refracted ray runs along the boundary rather than undergoing TIR. No offered option states the strict condition.'}
# Ordered options read from rendered PDF p.15; grid independently read from rendered p.17.
CARDS={
1:('A person approaches a plane mirror at speed v along a direction making angle θ with its normal. What is the image’s velocity relative to the person along the mirror normal?', ['2v','2v cosθ','2v sinθ','2v/cosθ'], 'The approaching normal component is v cosθ; the reflected image moves oppositely at the same normal speed, giving relative normal speed 2v cosθ.'),
2:('A normal beam from source L reflects off a plane mirror distance x away to a nearby scale. A small rotation θ of the mirror moves the reflected spot distance y on the scale. What is θ approximately?', ['y/x','x/(2y)','x/y','y/(2x)'], 'The reflected ray rotates by 2θ and the scale is approximately x from the mirror. For small θ, y≈2xθ, so θ≈y/(2x).'),
3:('A concave mirror of radius of curvature 36 cm forms a virtual image three times the size of an object. What is the object distance?', ['5 cm','12 cm','10 cm','20 cm'], 'f=−18 cm, magnification m=+3=−v/u implies v=−3u. Then 1/f=1/u+1/v=2/(3u), giving u=−12 cm.'),
4:('A convex mirror of focal-length magnitude f produces an image 1/n times the size of the object. How far is the object from the mirror?', ['nf','f/n','(n+1)f','(n−1)f'], 'For a convex mirror f>0, m=+1/n=−v/u, so v=−u/n. The mirror equation gives object-distance magnitude (n−1)f.'),
5:('A short axial object of length L lies a distance u from a spherical mirror of focal length f. What is the magnitude of its axial image length L′ to first order in L?', ['L[f/(u−f)]^(1/2)','L[(u+f)/f]^(1/2)','L[(u−f)/f]²','L[f/(u−f)]²'], 'The mirror equation gives v=fu/(u−f) in distance magnitudes. Differentiating yields |dv/du|=[f/(u−f)]², so L′≈L[f/(u−f)]². The rendered fourth choice has exponent +2.'),
6:('A microscope is focused on a coin at the bottom of a beaker, then raised 1 cm. How deep must water of index 4/3 be poured in to refocus on the coin?', ['1 cm','4/3 cm','3 cm','4 cm'], 'Apparent upward shift is h(1−1/μ)=h/4. To match 1 cm microscope rise, h=4 cm.'),
7:('A vessel has equal-depth layers of immiscible liquids with indices μ and 1.5μ. Its apparent depth from above is half its actual depth. What is μ?', ['1.6','1.67','1.5','1.4'], 'If the two layers each have depth h, apparent depth=h/μ+h/(1.5μ)=5h/(3μ). Dividing by actual depth 2h gives 5/(6μ)=1/2, so μ=5/3≈1.67.'),
8:('A coin at the bottom of a liquid produces a ray that emerges along the surface as shown. The diagram marks liquid depth 4 cm and horizontal offset 3 cm. What is light speed in the liquid?', ['1.2×10⁸ m/s','1.8×10⁸ m/s','2.4×10⁸ m/s','3.0×10⁸ m/s'], 'The critical ray has a 3–4–5 triangle with sinθc=3/5. Thus n=5/3 and speed c/n=1.8×10⁸ m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==25 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==443 and idx['chapterCounts']['Physics|'+CH]==118
 assert set(CARDS)|set(HELD)==set(range(1,10)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[14].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q08-coin-critical-ray':(364,392,490,463)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex3-'+name+'.png' for name in boxes}
 fig_data={name:doc[14].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q08-coin-critical-ray']] if n==8 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex3','sourcePdf':PDF,'sourcePage':15,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 3 · Q{n} · PDF p.15 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE III PDF P.15; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise III p.15: eight analytical cards, one coin diagram; Q9 held; production unverified')
if __name__=='__main__':main()
