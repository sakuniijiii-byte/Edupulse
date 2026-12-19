#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.2 (printed p.45)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z01.json'
REVIEW='pdf-ray-optics-ex1-page2-source-review.json';MANIFEST='pdf-ray-optics-ex1-page2-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,1,2,1,2,2,1,3,4,1,2,3]
CODES=['GO0001','GO0002','GO0007','GO0010','GO0011','GO0118','GO0012','GO0013','GO0014','GO0015','GO0016','GO0017']
HELD={2:'The source does not specify whether its 30° angle is measured to the mirror surface or the normal. These give deviations 60° and 120° respectively; the printed key 1 assumes the normal without stating it.'}
# Ordered options read from rendered PDF p.2; grid independently read from rendered p.9.
CARDS={
1:('When a ray of light is incident normally on a plane mirror, what is the angle of reflection?', ['0°','90°','180°','−90°'], 'The incident ray is along the normal, so its angle to the normal after reflection is 0°.'),
3:('A 6-foot-tall person wants to see their full image in a plane mirror. What is the minimum mirror length?', ['12 feet','3 feet','6 feet','any length'], 'The reflection points for the head and feet are separated by half the person’s height: 3 feet.'),
4:('A concave mirror has focal length 50 cm. How far away should an object be for its image to be real, inverted and twice as large?', ['75 cm','72 cm','63 cm','50 cm'], 'With magnification −2, v=−2u. The mirror equation gives object distance 3f/2=75 cm.'),
5:('An object 7.5 cm high is 40 cm in front of a convex mirror of radius of curvature 25 cm. What is its image height?', ['2.3 cm','1.78 cm','1 cm','0.8 cm'], 'f=12.5 cm; v=fu/(u−f) in magnitudes gives v≈9.52 cm and m=v/40≈0.238; height≈1.78 cm.'),
6:('A 10 cm rod lies along the principal axis of a concave mirror of focal length 10 cm. Its nearer end is 20 cm from the mirror. What is the length of its image?', ['2.5 cm','5 cm','10 cm','15 cm'], 'The near end at 20 cm images at 20 cm and the far end at 30 cm images at 15 cm; image length is 5 cm.'),
7:('A square wire of side 3 cm lies in a plane normal to the axis at 25 cm from a concave mirror of focal length 10 cm. What area does its image enclose?', ['4 cm²','6 cm²','16 cm²','36 cm²'], 'The image distance is 50/3 cm, giving transverse magnification 2/3. Image area is 9×(2/3)²=4 cm².'),
8:('A concave mirror has focal length 12 cm. At what distance must a 4 cm object be placed for a real image 1 cm high?', ['48 cm','3 cm','60 cm','15 cm'], 'Magnification magnitude is 1/4, so image distance is one quarter of object distance; the mirror formula gives object distance 5f=60 cm.'),
9:('An object is 90 cm from a concave mirror of focal length 30 cm. Which image position and nature are correct?', ['45 cm, same size as object','90 cm, smaller than object','30 cm, bigger than object','−45 cm, smaller than object'], 'The Cartesian mirror formula with u=−90 cm and f=−30 cm gives v=−45 cm and magnification −1/2.'),
10:('An object of height 1.5 cm is 15 cm from a concave mirror, which forms a real image 3.0 cm high. What is its focal length?', ['−10 cm','−20 cm','20 cm','30 cm'], 'The real inverted image gives m=−2, hence v=−30 cm. Thus 1/f=1/(−15)+1/(−30) and f=−10 cm.'),
11:('A person standing 30 cm from a mirror sees an erect image one-fifth of their actual height. Which mirror is it?', ['plane mirror','convex mirror','concave mirror','none'], 'A convex mirror forms an erect diminished image for a real object; a plane mirror gives unit magnification.'),
12:('An object moving toward a concave mirror of focal length 24 cm is 60 cm away and has speed 9 cm/s. What is the image speed at that instant?', ['5 cm/s','12 cm/s','4 cm/s','9 cm/s'], 'The image distance is 40 cm; differentiating 1/f=1/u+1/v gives |dv/dt|=(v/u)²|du/dt|=(40/60)²×9=4 cm/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:12]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==430 and idx['chapterCounts']['Physics|'+CH]==0
 assert set(CARDS)|set(HELD)==set(range(1,13)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[1].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':2,'lockOrder':True,
   'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.2; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[2],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.2: 11 cards; Q2 held; production unverified')
if __name__=='__main__':main()
