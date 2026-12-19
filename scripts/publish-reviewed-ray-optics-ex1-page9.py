#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.9 (printed p.52)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z08.json'
REVIEW='pdf-ray-optics-ex1-page9-source-review.json';MANIFEST='pdf-ray-optics-ex1-page9-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,4,3,3,4,1,2,1]
CODES=['GO0086','GO0087','GO0088','GO0089','GO0090','GO0091','GO0092','GO0093']
HELD={89:'The stated magnifying power 6 for a simple microscope does not specify normal adjustment (M=D/f) or a final image at the least distance (M=1+D/f). The printed 0.05 m answer assumes the latter; the former gives about 0.0417 m. The viewing condition is missing.'}
# Ordered options read from rendered PDF p.9; grid independently read from rendered p.9.
CARDS={
84:('An astronomical telescope has tube length 105 cm and angular magnification 20 in normal adjustment. What is its objective focal length?', ['100 cm','10 cm','20 cm','25 cm'], 'For normal adjustment, fo+fe=105 cm and fo/fe=20, giving fe=5 cm and fo=100 cm.'),
85:('A simple microscope of focal length 5 cm forms its final image at the near point 25 cm. What is its angular magnification?', ['1/5','5','1/6','6'], 'The near-point magnification is M=1+D/f=1+25/5=6.'),
86:('In normal use of a compound microscope, what kind of intermediate image does the objective produce?', ['virtual, erect and magnified','real, erect and magnified','real, inverted and magnified','virtual, inverted and magnified'], 'The objective forms a real, inverted magnified intermediate image for the eyepiece to magnify.'),
87:('A telescope has objective focal length 100 cm and eyepiece focal length 2 cm. If the Moon subtends 0.5° unaided, approximately what angle does its image subtend through the telescope?', ['100°','50°','25°','10°'], 'The normal-adjustment angular magnification magnitude fo/fe=50, giving a textbook small-angle estimate 50×0.5°=25°, nearest the printed option.'),
88:('Four lenses L₁, L₂, L₃ and L₄ have focal lengths 2, 4, 6 and 8 cm. Which ordered objective/eyepiece pair makes a 10 cm telescope with magnification 4?', ['L₂ and L₃','L₁ and L₄','L₃ and L₂','L₄ and L₁'], 'Normal telescope length fo+fe=10 cm and fo/fe=4; fo=8 cm (L₄), fe=2 cm (L₁).'),
90:('An astronomical telescope has angular magnification 10 and eyepiece focal length 20 cm in normal adjustment. What is its objective focal length?', ['2 cm','200 cm','1/2 cm','1/200 cm'], 'The normal telescope ratio fo/fe=10 implies fo=10×20=200 cm.'),
91:('A telescope objective has focal length 200 cm. A 50 m tall building is 2 km away. Approximately how tall is the image formed by the objective?', ['5 cm','10 cm','1 cm','2 cm'], 'The distant objective image lies near its focal plane. Similar triangles give h_image≈(200 cm/200000 cm)×5000 cm=5 cm (exact thin-lens result ≈5.005 cm).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][83:91]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==437 and idx['chapterCounts']['Physics|'+CH]==80
 assert set(CARDS)|set(HELD)==set(range(84,92)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[8].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-84];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':9,'lockOrder':True,
   'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n-84]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n-84],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.9; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n-84],'printed_key':KEY[n-84],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.9: seven final Exercise I cards; Q89 held; production unverified')
if __name__=='__main__':main()
