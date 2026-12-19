#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise II PDF p.13 (printed p.56)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z04.json'
REVIEW='pdf-ray-optics-ex2-page13-source-review.json';MANIFEST='pdf-ray-optics-ex2-page13-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,4,4,3,2,3,4]
CODES=['GO0226','GO0227','GO0229','GO0230','GO0231','GO0232','GO0233']
HELD={33:'Equal-magnitude convex and concave lenses in contact already appear in Exercise I Q54, where zero net power is published; infinite equivalent focal length is the same limiting optical system. Hold semantic duplicate.',34:'Three-material convex lens producing three images of an axial point object repeats Exercise I Q66; the added beyond-2f placement only specifies that the same three images are real. Hold semantic duplicate.'}
# Ordered options read from rendered PDF p.13; grid independently read from rendered p.14.
CARDS={
28:('A concave lens of focal-length magnitude 25 cm is sandwiched between two convex lenses, each of focal length 40 cm. What is their combined power?', ['9 D','1 D','0.01 D','55 D'], 'Contact lens powers add: +1/0.40−1/0.25+1/0.40=+2.5−4+2.5=+1 D.'),
29:('A beam strikes normally a 1 cm glass slab of index 1.5. One fraction reflects at the front face; another reflects from the rear and emerges. What is their time delay?', ['5×10⁻¹⁰ s','10⁻¹¹ s','5×10⁻¹¹ s','10⁻¹⁰ s'], 'The second beam makes one extra round trip inside glass: Δt=2nt/c=2×1.5×0.01/(3×10⁸)=10⁻¹⁰ s.'),
30:('An astronomical telescope in normal adjustment has objective focal length 20 m and eyepiece 2 cm. Which statements hold: (a) separation 20.02 m; (b) angular magnification −1000; (c) planet image erect and diminished; (d) eyepiece aperture smaller than objective?', ['a, b, c','b, c, d','c, d, a','a, b, d'], 'a holds since fo+fe=20.02 m; b holds since signed angular magnification is −fo/fe=−1000; c is false since final image is inverted and magnified angularly; d is true for the standard telescope design.'),
31:('Light travels x in time t₁ in air and 10x in time t₂ in a denser medium. Which expression gives the critical angle from the denser medium to air?', ['arcsin(10t₂/t₁)','arcsin(t₁/(10t₂))','arcsin(10t₁/t₂)','arcsin(t₂/t₁)'], 'sin θc=v_medium/v_air=(10x/t₂)/(x/t₁)=10t₁/t₂. The rendered grid and choices have this as option 3.'),
32:('A thin biconvex lens of index n₁=1.5 lies inside a plane-sided slab of index n₂=1.6 as in the source figure; both lens radii have magnitude 20 cm. What is the effective focal length of the complete air-to-air arrangement?', ['−40 cm','−100 cm','−50 cm','+40 cm'], 'The surrounding slab has plane outer faces, hence no surface power. Curved glass/slab interface powers sum to 2(n₁−n₂)/R=2(−0.1)/(0.20 m)=−1 D for the complete air-to-air system; effective focal length −1 m=−100 cm.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][27:34]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==441 and idx['chapterCounts']['Physics|'+CH]==111
 assert set(CARDS)|set(HELD)==set(range(28,35)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[12].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q32-immersed-lens':(348,129,514,217)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-'+name+'.png' for name in boxes}
 fig_data={name:doc[12].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-28];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q32-immersed-lens']] if n==32 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex2','sourcePdf':PDF,'sourcePage':13,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 2 · Q{n} · PDF p.13 · {CODES[n-28]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n-28],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE II PDF P.13; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[13],'printed_key_pdf_page':14,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n-28],'printed_key':KEY[n-28],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise II p.13: five cards, one slab diagram; Q33/Q34 duplicates held; production unverified')
if __name__=='__main__':main()
