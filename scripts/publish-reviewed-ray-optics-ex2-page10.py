#!/usr/bin/env python3
"""One-shot, source-reviewed Ray Optics Exercise II PDF p.10 (printed p.53)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z01.json'
REVIEW='pdf-ray-optics-ex2-page10-source-review.json';MANIFEST='pdf-ray-optics-ex2-page10-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[4,2,1,2,1,2,4]
CODES=['GO0123','GO0124','GO0125','GO0126','GO0127','GO0132','GO0133']
HELD={2:'This is a verbatim repeat of Exercise I Q46 already locally published with the same ordered choices and printed answer. Do not create a duplicate Practice card.'}
# Ordered options read from rendered PDF p.10; grid independently read from rendered p.14.
CARDS={
1:('If the objective focal length increases, how do the magnifications of a compound microscope and an astronomical telescope change respectively?', ['microscope increases, telescope decreases','both increase','both decrease','microscope decreases, telescope increases'], 'For fixed tube geometry the microscope objective magnification falls as its focal length increases, while a telescope magnification fo/fe rises for fixed eyepiece.'),
3:('A prism has apex angle A and material index cot(A/2). What is its angle of minimum deviation?', ['180°−2A','90°−A','180°+2A','180°−3A'], 'At minimum deviation n=sin((A+δ)/2)/sin(A/2)=cot(A/2), so sin((A+δ)/2)=cos(A/2), giving δ=180°−2A in the physical range.'),
4:('Two identical thin plano-convex glass lenses (index 1.5, curved radius 20 cm) touch at their convex centres. Oil of index 1.7 fills the intervening space. What is the combined focal length?', ['−25 cm','−50 cm','+50 cm','−20 cm'], 'The two curved glass/oil boundaries each contribute negative power (1.5−1.7)/0.20 m; total power −2 D gives focal length −50 cm.'),
5:('Red, green and blue light enter the right-angle prism as in the source figure. Their prism indices are 1.39, 1.44 and 1.47 respectively. What happens at the exit face?', ['red separates from green and blue','blue separates from red and green','all three separate','none separate'], 'Internal incidence is 45°. Red has critical angle arcsin(1/1.39)>45° and can emerge; green and blue have critical angles less than 45° and undergo total internal reflection.'),
6:('A ray is incident at 45° on a prism of apex angle 60° and passes at minimum deviation. What are the deviation and material index?', ['45°, 1/√2','30°, √2','45°, √2','30°, 1/√2'], 'Minimum-deviation symmetry gives i=e=45°, r=30°. Thus δ=2i−A=30° and n=sin45°/sin30°=√2.'),
7:('An astronomical telescope has objective and eyepiece focal lengths 40 and 4 cm. For a distant-point final image of an object 200 cm in front of the objective, what lens separation is needed?', ['37.3 cm','46.0 cm','50.0 cm','54.0 cm'], 'The objective forms the intermediate image at v=50 cm because 1/v=1/40−1/200. The eyepiece must be 4 cm beyond it for a final image at infinity, so separation=54 cm.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==438 and idx['chapterCounts']['Physics|'+CH]==87
 assert set(CARDS)|set(HELD)==set(range(1,8)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[9].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q05-prism-colours':(339,197,509,307)}
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-'+name+'.png' for name in boxes}
 fig_data={name:doc[9].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q05-prism-colours']] if n==5 else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-ray-optics','section':'ex2','sourcePdf':PDF,'sourcePage':10,'lockOrder':True,
   'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 2 · Q{n} · PDF p.10 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]], 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-ray-optics','sourceLabel':'ALLEN PDF · Ray Optics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED RAY OPTICS EXERCISE II PDF P.10; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':14,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Ray Optics Exercise II p.10: six cards, one diagram; duplicate Q2 held; production unverified')
if __name__=='__main__':main()
