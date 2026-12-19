#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise II PDF p.11 (printed p.54)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z02.json'
REVIEW='pdf-ray-optics-ex2-page11-source-review.json';MANIFEST='pdf-ray-optics-ex2-page11-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,2,1,2,2,1,2,4,4]
CODES=['GO0134','GO0135','GO0136','GO0146','GO0147','GO0207','GO0209','GO0210','GO0211']
HELD={11:'The rendered √2-index, silvered 30° prism retracing question repeats Exercise I Q50 with the same scientific situation and 45° answer (albeit reordered choices). Do not publish a second canonical copy.',16:'This cut-through-the-optical-axis equiconvex lens question repeats the first half of published Exercise I Q72 with the same power/focal-length result. Hold semantic duplicate.'}
# Ordered options read from rendered PDF p.11; grid independently read from rendered p.14.
CARDS={
8:('For a real object, match mirror magnification cases A: −2, B: −1/2, C: +2, D: +1/2 to mirror type and real/virtual image as in the original two columns. Which ordered mapping is correct?', ['A→concave/real, B→concave/real, C→concave/virtual, D→convex/virtual','A→convex/real, B→convex/virtual, C→convex/concave, D→real/virtual','A→convex/virtual, B→concave/real, C→concave/virtual, D→concave/real','A→real/virtual, B→concave/virtual, C→concave/real, D→convex/virtual'], 'Negative mirror magnification gives inverted real images, only for a concave mirror. Positive +2 gives upright magnified virtual concave-mirror image, while +1/2 gives diminished virtual convex-mirror image.'),
9:('Two identical equiconvex glass lenses (index 3/2), each of focal length f in air, are in contact with water of index 4/3 between them. What is their combined focal length?', ['4f/3','3f/4','f/3','f'], 'Each exterior air/glass and interior glass/water curved surface contributes power; relative to one original lens power 1/f=1/R, total is (1+1/3)/R=4/(3f), so F=3f/4.'),
10:('An air bubble inside a glass slab (index 1.5) appears 5 cm deep from one face and 3 cm from the opposite face at near-normal incidence. What is slab thickness?', ['12 cm','16 cm','8 cm','10 cm'], 'Each apparent depth is actual depth divided by n; thickness=n(5+3)=1.5×8=12 cm.'),
12:('An object starts 40 cm from a concave mirror of focal length 15 cm and is moved 20 cm toward it. What is the image displacement?', ['30 cm away','36 cm away','30 cm toward','36 cm toward'], 'Mirror equation gives initial real-image distance 24 cm at object distance 40 cm; at object distance 20 cm the real image is 60 cm away. Shift=36 cm away.'),
13:('Which visible-light colour has the longest wavelength?', ['red','blue','green','violet'], 'Red has the lowest visible-light frequency and therefore the longest wavelength in a common medium.'),
14:('Two identical thin equiconvex lenses each have focal length f in air. In contact their effective focal length is F₁. If the inter-lens space is filled with index-matched glycerin (index 1.5, the same as the glass), what is F₁:F₂?', ['2:1','1:2','2:3','3:4'], 'Air contact gives two lens powers, F₁=f/2. Index matching removes the two interior interface powers; the remaining outer surfaces together have the power of one original lens, F₂=f. Thus F₁:F₂=1:2.'),
15:('At the critical angle for total internal reflection between two media, what is the refracted angle?', ['180°','0°','equal to incidence','90°'], 'At critical incidence the transmitted limiting ray travels along the interface, so its refraction angle to the normal is 90°.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][7:16]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==439 and idx['chapterCounts']['Physics|'+CH]==93
 assert set(CARDS)|set(HELD)==set(range(8,17)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[10].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-8];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex2','sourcePdf':PDF,'sourcePage':11,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 2 · Q{n} · PDF p.11 · {CODES[n-8]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n-8],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE II PDF P.11; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':14,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n-8],'printed_key':KEY[n-8],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise II p.11: seven cards, Q11/Q16 semantic duplicates held; production unverified')
if __name__=='__main__':main()
