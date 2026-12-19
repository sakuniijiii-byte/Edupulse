#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.4 (printed p.47)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z03.json'
REVIEW='pdf-ray-optics-ex1-page4-source-review.json';MANIFEST='pdf-ray-optics-ex1-page4-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,4,3,2,3,3,1,4,1,4,3,4,1]
CODES=['GO0031','GO0032','GO0033','GO0034','GO0035','GO0036','GO0037','GO0038','GO0039','GO0040','GO0041','GO0042','GO0101']
HELD={}
# Ordered options read from rendered PDF p.4; grid independently read from rendered p.9.
CARDS={
26:('White light enters from glass toward air as in the source diagram. Green is at the critical angle. Which colours emerge into air?', ['yellow, orange, red','violet, indigo, blue','all colours','all except green'], 'In glass the refractive index is larger for shorter wavelengths. With green at critical incidence, red, orange and yellow have smaller refractive indices and larger critical angles, so they can refract into air.'),
27:('A plane glass slab is placed over differently coloured letters. Which colour appears least raised?', ['blue','violet','green','red'], 'Normal dispersion makes the refractive index smallest for red. Apparent shift t(1−1/n) is therefore least for red.'),
28:('A bubble within a glass slab of refractive index 1.5 appears 5 cm deep from one side and 2 cm deep from the other. What is the slab thickness?', ['3.75 cm','3 cm','10.5 cm','2.5 cm'], 'The two apparent depths sum to t/n=7 cm, so the actual thickness is 1.5×7=10.5 cm.'),
29:('A ray of light enters water from air. Which of its wavelength λ, frequency ν, speed v and intensity I remains the same?', ['wavelength λ','frequency ν','speed v','intensity I'], 'Frequency is fixed by the source and remains continuous at the interface. Speed and wavelength change, and reflected light can reduce transmitted intensity.'),
30:('Light crosses a glass plate of thickness t and refractive index n. If vacuum light speed is c, what is the travel time across the thickness for normal passage?', ['t/(nc)','tnc','nt/c','tc/n'], 'The speed inside is c/n, so crossing thickness t takes t/(c/n)=nt/c.'),
31:('A ray travels from glass of refractive index 3/2 into water of index 4/3. What is the critical angle?', ['arcsin(1/2)','arcsin(√8/9)','arcsin(8/9)','arcsin(5/7)'], 'The limiting refracted ray has sin θc=n_water/n_glass=(4/3)/(3/2)=8/9. Source choice 2 has √8/9, unlike choice 3, which has 8/9.'),
32:('How does the critical angle of water into air compare with that of glass into air?', ['Cwater > Cglass','Cwater < Cglass','Cwater = Cglass','both zero'], 'Water has a lower refractive index than glass, so arcsin(1/n_water)>arcsin(1/n_glass).'),
33:('For which colour is the critical angle of light from glass to air smallest?', ['red','green','yellow','violet'], 'Normal dispersion makes violet’s glass refractive index largest; arcsin(1/n) is then smallest.'),
34:('Which phenomenon is used to guide light in optical fibres?', ['total internal reflection','scattering','diffraction','refraction'], 'Light repeatedly reflects at the high-index core and lower-index cladding boundary above the critical angle.'),
35:('What principally accounts for the brilliance of diamond?', ['shape','cutting','ordinary reflection','total internal reflection'], 'Diamond’s high refractive index gives a small critical angle, allowing many total internal reflections before light emerges.'),
36:('What optical phenomenon is responsible for a mirage?', ['reflection','refraction only','total internal reflection','diffraction'], 'In the standard textbook model light bends through layers of changing air refractive index and undergoes effective total internal reflection near the hot ground.'),
37:('An object is immersed in a fluid. What refractive-index condition makes it optically invisible at the boundary?', ['perfect reflection','perfect absorption','index equal to one','index exactly matching the surrounding fluid'], 'With equal refractive index on both sides the boundary does not refract or reflect light by index contrast; option 4.'),
38:('A microscope is focused on a mark. A 3 cm glass slab of refractive index 1.5 is placed over the mark. How must the microscope move to refocus?', ['1 cm upward','4.5 cm downward','1 cm downward','2 cm upward'], 'The apparent position moves upward by t(1−1/n)=3(1−2/3)=1 cm, so the microscope must move upward 1 cm.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][25:38]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==432 and idx['chapterCounts']['Physics|'+CH]==24
 assert set(CARDS)|set(HELD)==set(range(26,39)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[3].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 fig='pdf-figures/physics-ray-optics-and-optical-instruments-ex1-q26-critical-colours.png'
 fig_data=doc[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(200,120,300,190),alpha=False).tobytes('png')
 assert (R/'images'/fig).read_bytes()==fig_data
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-26];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[fig] if n==26 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':4,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n-26]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n-26],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.4; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[4],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n-26],'printed_key':KEY[n-26],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{'q26-critical-colours':sha(fig_data)},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{'q26-critical-colours':fig},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.4: 13 cards, one source diagram; no holds; production unverified')
if __name__=='__main__':main()
