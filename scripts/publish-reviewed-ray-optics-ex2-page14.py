#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise II PDF p.14 (printed p.57)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z05.json'
REVIEW='pdf-ray-optics-ex2-page14-source-review.json';MANIFEST='pdf-ray-optics-ex2-page14-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,1,3]
CODES=['GO0235','GO0236','GO0237']
HELD={36:'The original diagram and question about white light with green at the critical angle repeats published Exercise I Q26: yellow, orange and red emerge. Do not publish the same source scenario twice.'}
# Ordered options read from rendered PDF p.14; grid independently read from rendered p.14.
CARDS={
35:('A horizontal ray enters the vertical face of the source’s right-angle glass prism (index 1.5, apex angle 6°) and exits the oblique face. What is the emergence angle relative to that face’s normal?', ['9°','10°','4°','6°'], 'The ray enters the first face normally. At the second face its internal incidence is 6°; Snell’s law gives e=arcsin(1.5 sin6°)≈9.0°.'),
37:('An object on one wall must form a same-size real image on a parallel wall. A convex lens is at distance x from the image wall. What focal length is needed?', ['less than x/4','between x/4 and x/2','x/2','x/4'], 'Equal-sized real image means magnification −1, hence object and image distances both equal x. The lens equation gives 1/f=1/x+1/x, so f=x/2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][34:37]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==442 and idx['chapterCounts']['Physics|'+CH]==116
 assert set(CARDS)|set(HELD)==set(range(35,38)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[13].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q35-shallow-prism':(125,137,242,245)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-'+name+'.png' for name in boxes}
 fig_data={name:doc[13].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-35];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q35-shallow-prism']] if n==35 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex2','sourcePdf':PDF,'sourcePage':14,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 2 · Q{n} · PDF p.14 · {CODES[n-35]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n-35],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE II PDF P.14; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':14,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':14,'publisher_code':CODES[n-35],'printed_key':KEY[n-35],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise II p.14: two final cards, prism diagram and complete 37-cell key; Q36 duplicate held; production unverified')
if __name__=='__main__':main()
