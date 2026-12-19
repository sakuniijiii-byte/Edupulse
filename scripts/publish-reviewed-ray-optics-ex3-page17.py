#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise III PDF p.17 (printed p.60)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex3z03.json'
REVIEW='pdf-ray-optics-ex3-page17-source-review.json';MANIFEST='pdf-ray-optics-ex3-page17-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[3,3,4,3,4,1,2,1]
CODES=['GO0112','GO0117','GO0121','GO0170','GO0167','GO0165','GO0164','GO0114']
HELD={19:'A glass lens index-matched to its surrounding liquid has zero power and behaves as a plane sheet. This duplicates the already published Exercise I Q71 index-matched-lens question. Do not add a second canonical card.'}
# Ordered options read from rendered PDF p.17; grid independently read from rendered p.17.
CARDS={
18:('An equiconvex lens has surface-curvature radius magnitude 20 cm and index 1.5. What image is formed of a 2 cm high object 30 cm away?', ['virtual, upright, 1 cm','virtual, upright, 0.5 cm','real, inverted, 4 cm','real, inverted, 1 cm'], 'Lensmaker gives f=R/[2(n−1)]=20 cm. With u=−30 cm, 1/v=1/f+1/u=1/60, so v=60 cm and magnification −2; image is real, inverted and 4 cm high.'),
20:('A plano-convex lens fits into a plano-concave lens with their plane faces parallel, their material indices μ₁ and μ₂ and common curved-interface radius R. What is the combined focal length?', ['2R/(μ₂−μ₁)','R/[2(μ₁+μ₂)]','R/[2(μ₁−μ₂)]','R/(μ₁−μ₂)'], 'Only the shared curved interface has nonzero net power in the thin fitted combination: 1/f=(μ₁−μ₂)/R, hence f=R/(μ₁−μ₂) with signed curvature/index ordering of the source.'),
21:('An object 10 cm from two contact lenses forms a real image three times as large. Lens B is concave of focal-length magnitude 30 cm. What is lens A?', ['convex, 12 cm','concave, 12 cm','convex, 6 cm','convex, 18 cm'], 'Real magnification −3 gives v=+30 cm for u=−10 cm, so equivalent f=7.5 cm. Since PB=−1/30 cm⁻¹, PA=1/7.5+1/30=1/6 cm⁻¹: convex fA=6 cm.'),
22:('A bulb on one wall must form a real image on a parallel wall distance d away using a convex lens between them. Which focal-length range permits the arrangement?', ['only d/4','only d/2','greater than d/4 but below d/2','less than or equal to d/4'], 'For positive object/image distances u+v=d and 1/f=1/u+1/v, f=uv/d≤d/4 by AM–GM, with equality at u=v=d/2.'),
23:('A film projector gives linear magnification 4 of a film of area 100 cm². What is the projected image area?', ['1600 cm²','800 cm²','400 cm²','200 cm²'], 'Area scales as the square of linear magnification: Aimage=100×4²=1600 cm².'),
24:('A telescope in normal adjustment has objective focal length 60 cm and eyepiece focal length 5 cm. An object subtends 2° at the objective. Approximately what is its angular width through the eyepiece?', ['10°','24°','50°','1/60°'], 'Textbook small-angle magnification fo/fe=12 gives an angular-width estimate 12×2°=24° (exact tangent-angle relation gives about 22.7°, still nearest 24°).'),
25:('A telescope has angular magnification 9 with parallel rays emerging, and objective/eyepiece separation 20 cm. What are their focal lengths?', ['18 cm and 2 cm','11 cm and 9 cm','10 cm and 10 cm','15 cm and 5 cm'], 'Normal adjustment gives fo+fe=20 cm, fo/fe=9, hence fo=18 cm and fe=2 cm.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][17:25]==KEY and sec['candidate_key_cells']==25 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==445 and idx['chapterCounts']['Physics|'+CH]==132
 assert set(CARDS)|set(HELD)==set(range(18,26)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[16].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-18];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex3','sourcePdf':PDF,'sourcePage':17,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 3 · Q{n} · PDF p.17 · {CODES[n-18]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n-18],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE III PDF P.17; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n-18],'printed_key':KEY[n-18],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise III p.17: seven final analytical cards, full 25-cell key; Q19 duplicate held; production unverified')
if __name__=='__main__':main()
