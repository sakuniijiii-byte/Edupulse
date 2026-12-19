#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.12 Q104–109."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z10.json';REVIEW='pdf-kinematics-ex1-page12-source-review.json';MANIFEST='pdf-kinematics-ex1-page12-chapter-manifest.json'
KEY=[4,2,2,3,1,2];CODES=[f'KN{n:04}' for n in range(101,107)]
BOXES={'q104-plot':(129,121,224,206),'q106-plot':(128,567,244,646),'q107-plot':(367,140,495,222),
'q108-opt1':(330,300,424,358),'q108-opt2':(330,358,424,419),'q108-opt3':(330,420,424,478),'q108-opt4':(330,482,424,539),
'q109-opt1':(326,606,431,672),'q109-opt2':(445,606,551,672),'q109-opt3':(326,678,431,743),'q109-opt4':(445,678,551,743)}
HELD={105:'The source shades area under a nonnegative velocity–time graph. Its keyed displacement (choice 2) is also numerically the distance/speed integral (choice 1); because v≥0 throughout, both alternatives describe that shaded area. Hold multiple correct choices.'}
CARDS={
104:('At which labelled point on the source position–time curve is instantaneous velocity negative?',['D','F','C','E'],'Velocity is the tangent slope of x–t; at E the curve falls, whereas D has zero slope and C/F rise.'),
106:('For the source x–t graph, which ordered signs describe acceleration on intervals OA, AB, BC and CD?',['+, 0, +, +','−, 0, +, 0','+, 0, −, +','−, 0, −, 0'],'OA is concave down (negative a), AB straight (zero), BC concave up (positive), CD straight (zero).'),
107:('What distance does the source velocity–time graph show over its first four seconds?',['60 m','25 m','55 m','30 m'],'Area under nonnegative velocity: triangle 0–1=10 m, rectangle 1–2=20 m, trapezoid 2–3=15 m, rectangle 3–4=10 m; total 55 m.'),
108:('Which ordered source velocity–time graph represents uniform motion?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'Uniform velocity is constant in time: horizontal line in source graph 1.'),
109:('Which ordered source velocity–time graph can describe a physically single-valued velocity at every instant?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'At fixed t, a velocity–time curve must give one velocity; only source graph 2 passes the vertical-line test.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][103:109]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)|set(HELD)==set(range(104,110))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==526 and idx['chapterCounts']['Physics|'+CH]==114
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[11];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-104];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  images=[figs[f'q{n}-plot']] if n in (104,106,107) else []
  options=[[figs[f'q{n}-opt{i}']] for i in range(1,5)] if n in (108,109) else [[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,'img':images,'optionImages':options,'note':f'Exercise 1 · Q{n} · PDF p.12 · {CODES[n-104]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-104],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':images,'ordered_option_figures':options,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.12; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{'105':{'pdf_page':12,'publisher_code':CODES[1],'printed_key':KEY[1],'chapter':CH,'reason':HELD[105]}},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':5,'new_ordered_choices':20,'held_questions':[105],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=5;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.12: 5 cards, Q105 held, 11 source figures; production unverified')
if __name__=='__main__':main()
