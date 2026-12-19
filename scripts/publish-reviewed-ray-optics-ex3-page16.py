#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise III PDF p.16 (printed p.59)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex3z02.json'
REVIEW='pdf-ray-optics-ex3-page16-source-review.json';MANIFEST='pdf-ray-optics-ex3-page16-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[4,1,3,1,1,4,2,4]
CODES=['GO0108','GO0160','GO0166','GO0171','GO0168','GO0119','GO0162','GO0107']
HELD={12:'The printed √(3/2) is the limiting refractive-index threshold for a grazing refracted ray. Total internal reflection requires n strictly greater than that value, so there is no attained minimum index as the wording asks; at equality the ray is critical, not totally reflected.',13:'Green just at the critical-angle white-light prism scenario and the keyed yellow/orange/red emerging colours repeat Exercise I Q26 and Exercise II Q36. Hold semantic duplicate.'}
# Ordered options read from rendered PDF p.16; grid independently read from rendered p.17.
CARDS={
10:('Light in a transparent medium strikes its air boundary at incidence 45°. Which listed refractive index permits total internal reflection?', ['1.25','1.33','1.40','1.50'], 'Critical sine is 1/μ. TIR at 45° requires μ>1/sin45°=√2≈1.414. Only 1.50 qualifies.'),
11:('A glass prism of index 1.5 is dipped in water of index 4/3. A ray enters its first face normally as in the original diagram. What inequality on the illustrated interior angle θ makes it totally reflect at the next face?', ['sinθ>8/9','2/3<sinθ<8/9','sinθ≤2/3','impossible'], 'Critical sine at glass/water is nwater/nglass=(4/3)/(3/2)=8/9. The diagram’s θ is the incidence at the oblique face, so TIR requires sinθ strictly greater than 8/9.'),
14:('A mixed red and green beam strikes one face of a rectangular parallel-sided glass slab obliquely. How do the two rays leave the opposite face?', ['at different points in parallel directions','from one point in different directions','from one point in the same direction','at different points in nonparallel directions'], 'Different wavelengths refract by different amounts inside the slab and experience different lateral shifts. At the parallel second boundary each emerges parallel to the original ray and to the other, but at a different point.'),
15:('A prism has minimum deviation equal to its prism angle A. Which range contains its refractive index?', ['below 1','above 2','between 1 and √2','between √2 and 2'], 'At minimum deviation n=sin((A+δ)/2)/sin(A/2). Setting δ=A yields n=2cos(A/2), which lies between √2 and 2 for usual prism apex angles 0<A<90°.'),
16:('A glass sphere of radius R and index 1.5 is immersed in liquid of index 1.25. Parallel rays converge how far from its centre?', ['−3R','+3R','−R','+R'], 'The relative index is 1.5/1.25=1.2. Ball-lens effective focal length from its centre for parallel rays is nrel R/[2(nrel−1)]=1.2R/(0.4)=+3R.'),
17:('A lens with focal length f and aperture diameter d gives image intensity I. Its central circular region of diameter d/2 is blocked. What are focal length and new intensity?', ['f/2 and I/2','f and I/4','3f/4 and I/2','f and 3I/4'], 'Masking the central quarter of the aperture area leaves three quarters of collected light; lens curvature and focal length remain f.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][9:17]==KEY and sec['candidate_key_cells']==25 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==444 and idx['chapterCounts']['Physics|'+CH]==126
 assert set(CARDS)|set(HELD)==set(range(10,18)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[15].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q11-prism-in-water':(191,279,286,350)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex3-'+name+'.png' for name in boxes}
 fig_data={name:doc[15].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-10];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q11-prism-in-water']] if n==11 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex3','sourcePdf':PDF,'sourcePage':16,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 3 · Q{n} · PDF p.16 · {CODES[n-10]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n-10],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE III PDF P.16; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n-10],'printed_key':KEY[n-10],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise III p.16: six analytical cards, one water-prism diagram; Q12/Q13 held; production unverified')
if __name__=='__main__':main()
