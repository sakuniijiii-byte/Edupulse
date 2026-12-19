#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.6 (printed p.49)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z05.json'
REVIEW='pdf-ray-optics-ex1-page6-source-review.json';MANIFEST='pdf-ray-optics-ex1-page6-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,4,1,1,4,4,2,2,3,3,1,4]
CODES=['GO0052','GO0054','GO0110','GO0055','GO0056','GO0102','GO0106','GO0057','GO0058','GO0059','GO0060','GO0061']
HELD={52:'The glass rod and air are named but the glass refractive index is not specified in the printed question or diagram. Its keyed 30 cm left assumes n_glass=1.5; varying that index changes the image location.'}
# Ordered options read from rendered PDF p.6; grid independently read from rendered p.9.
CARDS={
49:('Three prisms have the same apex angle 6°, but indices 1.4, 1.5 and 1.6 respectively. How do their small-angle deviations compare?', ['δ₃>δ₂>δ₁','δ₁>δ₂>δ₃','all equal','δ₂>δ₁>δ₃'], 'At equal small apex angle A, deviation is approximately (n−1)A, increasing with refractive index.'),
50:('A prism has refractive index √2 and angle 30°. Its second surface is silvered. What incidence angle on the first face makes a ray retrace its path after reflection?', ['60°','0°','30°','45°'], 'The ray must strike the silvered face normally, requiring r=A=30° at the first face. Since the printed index is √2 (not 2 as in the text layer), sin i=√2 sin30°=1/√2 and i=45°.'),
51:('A light ray passes through a 60° prism at minimum deviation. What is its refraction angle at the first face?', ['30°','45°','60°','zero'], 'At minimum deviation the internal angles are symmetric: r₁=r₂=A/2=30°.'),
53:('A spherical glass surface of radius R separates air (n=1) from glass (n=1.5), with its centre in the glass. A real image inside glass is as far from the surface as the object in air. What is that distance?', ['R','3R','2R','5R'], 'With u=−d, v=d and n₂/v−n₁/u=(n₂−n₁)/R, (1.5+1)/d=0.5/R; d=5R.'),
54:('A convex lens and a concave lens with equal focal-length magnitudes 25 cm are placed in contact. What is their combined power in diopters?', ['25','50','infinite','zero'], 'Their powers are +4 D and −4 D, which cancel.'),
55:('Two coaxial thin lenses of focal lengths f₁ and f₂ are in contact. Which expression gives the combined power if lengths are in metres?', ['(f₁+f₂)/2','(f₁+f₂)/(f₁f₂)','√(f₁/f₂)','√(f₂/f₁)'], 'P=1/f₁+1/f₂=(f₁+f₂)/(f₁f₂) when the focal lengths are measured in metres.'),
56:('Two convex lenses of focal lengths 20 cm and 25 cm are in contact. What is their combined power?', ['+1 D','+9 D','−1 D','−9 D'], 'P=(1/0.20)+(1/0.25)=5+4=+9 D.'),
57:('Lenses with powers +2.50 D and −3.75 D are combined. What is their focal length in cm?', ['40','−40','−80','160'], 'Net power is −1.25 D, hence f=−0.80 m=−80 cm.'),
58:('Lenses of powers +3 D and −5 D are combined. An object is 50 cm in front. What is its image position in Cartesian sign convention?', ['−10 cm','+10 cm','−25 cm','+25 cm'], 'Net power −2 D gives f=−50 cm. With u=−50 cm, 1/v=1/f+1/u=−4 m⁻¹, so v=−25 cm.'),
59:('A convex lens of focal length 40 cm contacts a concave lens of focal length 25 cm. What is the combined power?', ['−1.5 D','−6.5 D','+6.5 D','+6.67 D'], 'Power sums: 1/0.40−1/0.25=2.5−4=−1.5 D.'),
60:('An object is 5 cm from the first focus of a convex lens of focal length 10 cm, and forms a real image. How far from the lens is the image?', ['15 cm','20 cm','25 cm','30 cm'], 'A real image requires object distance 15 cm (not 5 cm). With f=10 cm, 1/v=1/f−1/15=1/30, so v=30 cm.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][48:60]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==434 and idx['chapterCounts']['Physics|'+CH]==47
 assert set(CARDS)|set(HELD)==set(range(49,61)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[5].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-49];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':6,'lockOrder':True,
   'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n-49]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n-49],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.6; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[6],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n-49],'printed_key':KEY[n-49],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.6: 11 cards; Q52 held; production unverified')
if __name__=='__main__':main()
