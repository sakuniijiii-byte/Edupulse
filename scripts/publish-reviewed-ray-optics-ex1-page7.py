#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise I PDF p.7 (printed p.50)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z06.json'
REVIEW='pdf-ray-optics-ex1-page7-source-review.json';MANIFEST='pdf-ray-optics-ex1-page7-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,3,4,3,2,2,2,2,3,4,2,1]
CODES=['GO0062','GO0063','GO0064','GO0065','GO0066','GO0067','GO0068','GO0070','GO0071','GO0072','GO0073','GO0074']
HELD={}
# Ordered options read from rendered PDF p.7; grid independently read from rendered p.9.
CARDS={
61:('An equiconvex glass lens has power 5 D and glass refractive index 1.5 in air. What is the magnitude of the radius of curvature of each surface?', ['20 cm','10 cm','40 cm','infinite'], 'Lensmaker: P=(n−1)(1/R−1/(−R))=1/R if R is in metres. P=5 D yields R=0.2 m=20 cm.'),
62:('An object is 9 cm from the first focus of a convex lens and its real image is 25 cm from the second focus. What is the focal length?', ['9 cm','25 cm','15 cm','17 cm'], 'Newton’s lens equation x₁x₂=f² gives f=√(9×25)=15 cm.'),
63:('A glass convex lens of index 1.5 has focal length 8 cm in air. Approximately what is its focal length immersed in water of index 1.33?', ['2 m','4 cm','16 cm','32 cm'], 'Lens power scales with relative index minus one. fwater≈8×(1.5−1)/(1.5/1.33−1)≈31.3 cm, close to 32 cm (exactly 32 cm if nwater≈4/3).'),
64:('Convex lenses of focal lengths 10 cm and 15 cm are separated by 10 cm. What is their effective focal length?', ['4.2 cm','6 cm','10 cm','15 cm'], 'For thin lenses separated by d, 1/F=1/f₁+1/f₂−d/(f₁f₂), so F=150/(10+15−10)=10 cm.'),
65:('How does the power of an ordinary convex lens change when it is immersed in water instead of air?', ['increases','decreases','unchanged','increases for red and decreases for blue'], 'The relative refractive index n_lens/n_medium decreases as the surrounding medium changes from air to water, reducing lensmaker power.'),
66:('A convex lens has three differently refracting material bands as drawn in the original diagram. How many images can an axial point object form?', ['one','three','four','five'], 'Each of the three differently indexed zones has a distinct focal length and forms its own image of the axial object.'),
67:('A convex lens has focal length 10 cm and index 1.5. One surface has curvature radius 7.5 cm. What is the magnitude of the second surface radius?', ['7.5 cm','15 cm','75 cm','5 cm'], 'Lensmaker: 1/10=0.5(1/7.5−1/R₂); hence R₂=−15 cm and its magnitude is 15 cm.'),
68:('A plano-convex lens has index 1.6 and curved-face radius 60 cm. What is its focal length?', ['50 cm','100 cm','200 cm','400 cm'], 'For a plano-convex lens in air, f=R/(n−1)=60/0.6=100 cm.'),
69:('A plano-convex lens has curved-face radius 10 cm and focal length 30 cm. What is its refractive index?', ['1.5','1.66','1.33','3'], '1/f=(n−1)/R gives n=1+10/30≈1.33.'),
70:('A convex lens of focal length 80 cm and a concave lens of focal length 50 cm are combined. What is the resulting power?', ['+6.5 D','−6.5 D','+7.5 D','−0.75 D'], 'Net power +1/0.8−1/0.5=1.25−2=−0.75 D.'),
71:('A convex lens is placed in a liquid with the same refractive index as the lens. What happens to its focal length?', ['becomes zero','becomes infinite','becomes small but nonzero','unchanged'], 'Index matching removes refractive power, so 1/f=0 and f tends to infinity.'),
72:('The equiconvex lens in the original diagram is cut along its optical axis XOX′, or separately across YOY′. If its original focal length is f, what are the focal lengths f′ and f″ of each half respectively?', ['f′=f, f″=2f','f′=2f, f″=f','f′=f, f″=f','f′=2f, f″=2f'], 'Cutting along the optical axis reduces aperture but leaves both curvatures and focal length f. Cutting perpendicular to the axis gives each plano-convex half half the original optical power, hence focal length 2f.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][60:72]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==435 and idx['chapterCounts']['Physics|'+CH]==58
 assert set(CARDS)|set(HELD)==set(range(61,73)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[6].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q66-three-material-lens':(244,548,273,623),'q72-lens-cut-axes':(444,653,525,747)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex1-'+name+'.png' for name in boxes}
 fig_data={name:doc[6].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-61];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q66-three-material-lens']] if n==66 else [figs['q72-lens-cut-axes']] if n==72 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex1','sourcePdf':PDF,'sourcePage':7,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n-61]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n-61],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE I PDF P.7; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[7],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n-61],'printed_key':KEY[n-61],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise I p.7: 12 cards, two original diagrams; no holds; production unverified')
if __name__=='__main__':main()
