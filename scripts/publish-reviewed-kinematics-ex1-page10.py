#!/usr/bin/env python3
"""One-shot rendered-print publisher for Kinematics Exercise I PDF p.10 Q91–99."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z08.json';REVIEW='pdf-kinematics-ex1-page10-source-review.json';MANIFEST='pdf-kinematics-ex1-page10-chapter-manifest.json'
KEY=[1,1,2,2,4,2,3,4,1];CODES=[f'KN{n:04}' for n in range(88,97)]
BOXES={'q91-plot':(91,128,247,250),'q92-plot':(84,336,266,451),'q93-plot':(88,541,276,711),'q94-opt1':(332,102,414,161),'q94-opt2':(437,102,529,161),'q94-opt3':(332,166,414,224),'q94-opt4':(437,166,529,224),'q95-rocket':(326,312,552,392)}
CARDS={
91:('In the source x–t plot, position changes from 60 m at t=0 to 40 m at t=10 s. What is the magnitude of average velocity over those ten seconds?',['2 m/s','4 m/s','6 m/s','8 m/s'],'Average velocity=(x₁₀−x₀)/10=(40−60)/10=−2 m/s; magnitude 2 m/s.'),
92:('The source graph shows displacement from home during an east–west walk. What is average velocity over the whole 21 s interval?',['0','23 m/s','8.4 m/s','none of the above'],'x(0)=x(21)=0, so net displacement and average velocity are zero.'),
93:('For the source velocity–time graph, what are the distance travelled and displacement in the first 5 s (metres), respectively?',['75, 75','110, 70','110, 110','110, 40'],'Signed areas: 0–2:60, 2–3:20, 3–4:10, 4–5:−20 m. Distance=110 m, displacement=70 m.'),
94:('A body is projected vertically upward from Earth. Which ordered source velocity–time graph represents its ideal motion through the return to its launch height?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'With upward positive, v=v₀−gt crosses zero at the top and becomes negative on descent; only source option 2 is a straight line through zero.'),
95:('In the source rocket velocity–time graph, speed increases from 0 to 1000 m/s in 20 s and then decreases to 0 at 120 s. What is maximum height?',['1 km','10 km','100 km','60 km'],'Positive v–t area up to B is ½×120 s×1000 m/s=60,000 m=60 km.'),
96:('In the same source rocket v–t graph, how much height is gained before retardation begins at 20 s?',['1 km','10 km','20 km','60 km'],'Acceleration phase O–A: height=½×20×1000=10,000 m=10 km.'),
97:('In the same source rocket v–t graph, what is mean velocity from launch until maximum height at 120 s?',['100 m/s','50 m/s','500 m/s','25/3 m/s'],'Height 60,000 m in 120 s, mean upward velocity=500 m/s.'),
98:('In the same source rocket v–t graph, what is the magnitude of retardation between 20 and 120 s?',['50 m/s²','100 m/s²','500 m/s²','10 m/s²'],'Slope=(0−1000)/(120−20)=−10 m/s²; retardation magnitude 10 m/s².'),
99:('In the same source rocket v–t graph, what is the acceleration during the first 20 s?',['50 m/s²','100 m/s²','10 m/s²','1000 m/s²'],'Slope=(1000−0)/(20−0)=50 m/s².')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][90:99]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(91,100))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==524 and idx['chapterCounts']['Physics|'+CH]==102
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[9];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-91];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  images=[figs[f'q{n}-plot']] if n in (91,92,93) else ([figs['q95-rocket']] if n in (95,96,97,98,99) else [])
  options=[[figs[f'q94-opt{i}']] for i in range(1,5)] if n==94 else [[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':10,'lockOrder':True,'img':images,'optionImages':options,'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n-91]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n-91],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':images,'ordered_option_figures':options,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.10; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':9,'new_ordered_choices':36,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=9;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.10: 9 straight-line cards, 8 preserved source figures; production unverified')
if __name__=='__main__':main()
