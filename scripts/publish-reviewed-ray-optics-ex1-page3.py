#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.3 (printed p.46)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z02.json'
REVIEW='pdf-ray-optics-ex1-page3-source-review.json';MANIFEST='pdf-ray-optics-ex1-page3-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,4,2,4,1,4,3,1,3,2,3,2,1]
CODES=['GO0018','GO0019','GO0020','GO0021','GO0022','GO0023','GO0024','GO0025','GO0026','GO0027','GO0028','GO0029','GO0030']
HELD={}
# Ordered options read from rendered PDF p.3; grid independently read from rendered p.9.
CARDS={
13:('A concave mirror forms a real image three times as large as an object 20 cm away. What is its focal length?', ['−10 cm','−15 cm','−20 cm','−30 cm'], 'For real inverted magnification −3, u=−20 cm and v=−60 cm; 1/f=1/u+1/v gives f=−15 cm.'),
14:('What is the minimum separation between an object and its real image in a concave mirror?', ['f','2f','4f','zero'], 'At the centre of curvature (2f), the real image forms at the same position as the object, giving zero separation.'),
15:('A convex mirror has radius of curvature 22 cm. An object is 14 cm in front of it. Where is the image?', ['6.2 cm in front','6.2 cm behind','51.3 cm in front','51.3 cm behind'], 'With f=+11 cm and u=−14 cm, 1/v=1/f−1/u=1/11+1/14; v≈+6.16 cm, behind the mirror.'),
16:('How does the focal length of a spherical mirror vary with the colour of light?', ['greatest for red','greatest for blue','greatest for white','the same for all colours'], 'Reflection does not involve refractive dispersion. The geometrical focal length R/2 is independent of wavelength.'),
17:('A concave mirror forms a real image at 20 cm for an object at 10 cm. If the object moves 0.1 cm toward the mirror, how far and in which direction does the image shift approximately?', ['0.4 cm away from the mirror','0.4 cm toward the mirror','0.8 cm away from the mirror','0.8 cm toward the mirror'], 'For a small displacement |dv/du|=(v/u)²=4. Moving the object 0.1 cm toward the mirror moves its real image approximately 0.4 cm farther away.'),
18:('A convex mirror has focal length 20 cm. What is its radius of curvature?', ['10 cm','20 cm','30 cm','40 cm'], 'The radius of curvature is R=2f=40 cm.'),
19:('Which mirror can form a diminished virtual image of a real object?', ['plane mirror','concave mirror','convex mirror','none'], 'A convex mirror forms a virtual, erect and diminished image for every real object position.'),
20:('Which property of light fundamentally determines its colour?', ['frequency','amplitude','wavelength','speed'], 'Frequency remains unchanged across media and characterises the perceived colour; wavelength and speed change on refraction.'),
21:('The wavelengths of the same light in liquids x and y are 3500 Å and 7000 Å. What is the critical angle at their boundary (from x into y)?', ['60°','45°','30°','15°'], 'nₓ/nᵧ=λᵧ/λₓ=2. From the denser x to y, sin θc=nᵧ/nₓ=1/2; θc=30°.'),
22:('A microscope is focused on a mark. A glass slab of refractive index 1.5 and thickness 6 cm is placed over it. By how much must the microscope be moved to refocus?', ['4 cm','2 cm','6 cm','8 cm'], 'The apparent upward shift is t(1−1/μ)=6(1−2/3)=2 cm.'),
23:('Light travels at 2×10⁸ m/s in glass of refractive index 1.5 relative to air, and at 2.5×10⁸ m/s in a liquid. What is the liquid’s refractive index relative to air?', ['0.64','0.80','1.20','1.44'], 'The speed in air is 1.5×2×10⁸=3×10⁸ m/s; n_liquid=3/2.5=1.20.'),
24:('A point light source is 4 m below a water surface of refractive index 5/3. What is the minimum diameter of an opaque disc on the surface centered above it that blocks all emerging light?', ['2 m','6 m','4 m','3 m'], 'sin θc=3/5, so tan θc=3/4. The escape circle radius is 4×3/4=3 m; diameter 6 m.'),
25:('A light ray enters a medium of refractive index μ and its refraction angle is half its incidence angle. Which expression gives the incidence angle?', ['2 arccos(μ/2)','arccos(μ/2)','2 arccos(μ)','2 arcsin(μ/2)'], 'Snell’s law sin i=μ sin(i/2) gives 2cos(i/2)=μ for a nonzero incidence angle, hence i=2 arccos(μ/2).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][12:25]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==431 and idx['chapterCounts']['Physics|'+CH]==11
 assert set(CARDS)|set(HELD)==set(range(13,26)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[2].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-13];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':3,'lockOrder':True,
   'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n-13]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n-13],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.3; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[3],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n-13],'printed_key':KEY[n-13],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.3: 13 cards; no holds; production unverified')
if __name__=='__main__':main()
