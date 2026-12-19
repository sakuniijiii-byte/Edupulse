#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.19 Q177–186."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z13.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z10.json'}
REVIEW='pdf-kinematics-ex1-page19-source-review.json';MANIFEST='pdf-kinematics-ex1-page19-chapter-manifest.json'
KEY=[1,3,4,3,4,2,1,4,1,2];CODES=[f'KN{n:04}' for n in range(171,181)]
BOXES={'q177-square-pursuit':(113,134,220,203),'q178-hexagon-pursuit':(112,358,225,423)}
HELD={180:'The source says the jet ejects products at 1500 km/h relative to the aircraft and asks for the speed of “the latter” relative to ground. It never explicitly gives the exhaust direction, and “the latter” can refer to the jet plane (already 500 km/h) or the products. Backward exhaust would yield the printed key 1000 km/h; forward exhaust would give 2000 km/h. Hold the single-answer cell instead of silently specifying an unstated direction and referent.'}
CARDS={
177:('Four equal-speed people start at the corners of the source square of side d. Each continually runs toward the next corner’s person at speed u. When do they meet?',['d/u','2d/(3u)','2d/u','d√3/u'],'For symmetric pursuit the distance from center is d/√2, and radial speed is u/√2, giving meeting time d/u.'),
178:('Six equal-speed people start at the vertices of the source regular hexagon of side d. Each continually runs toward the next person at speed u. When do they meet?',['d/u','2d/(3u)','2d/u','d√3/u'],'For a regular hexagon circumradius=d. Each runner’s velocity has radial component u sin30°=u/2, giving time d/(u/2)=2d/u.'),
179:('Walking up a stopped escalator takes 90 s, and standing on the moving escalator takes 60 s. How long does walking on the moving escalator take?',['27 s','72 s','18 s','36 s'],'The independent rates add: 1/90+1/60=1/36 escalator lengths per second; total time 36 s.'),
181:('A 150 m train moves north at 10 m/s; a parrot flies south at 5 m/s parallel to its track. How long does the parrot take to cross the train?',['12 s','8 s','15 s','10 s'],'Relative closing speed=10+5=15 m/s. Crossing 150 m of train length takes 150/15=10 s.'),
182:('Two trains 50 m long each move in opposite directions at 10 and 15 m/s. What is the total crossing time?',['2 s','4 s','2√3 s','4√3 s'],'To clear one another they travel a relative 50+50=100 m at relative speed 10+15=25 m/s, taking 4 s.'),
183:('Two cars travel in the same direction at 30 km/h, 5 km apart. An oncoming car meets them 4 minutes apart. What is its speed?',['45 km/h','60 km/h','105 km/h','none of these'],'The relative speed needed to close their 5 km separation in 4/60 h is 75 km/h. For opposite directions v+30=75, so v=45 km/h.'),
184:('A stone thrown vertically upward rises 200 m above the ground. Where is its speed relative to Earth greatest?',['at 100 m','at 150 m','at its highest point','at the ground'],'Without drag, mechanical energy gives maximum speed at minimum height. At the apex speed is zero; the ground has maximum speed.'),
185:('A bus starts from rest with acceleration 2 m/s². A cyclist starts 96 m behind it at the same instant, riding at constant 20 m/s. When does the cyclist first overtake it?',['8 s','10 s','12 s','1 s'],'Bus x=t² and cyclist x=−96+20t; equal positions give t²−20t+96=0 with roots 8 and 12 s. The first overtaking occurs at 8 s.'),
186:('A train moves east at 20 m/s. A person runs west on its roof at 3 m/s relative to the train. What velocity does a ground observer see?',['23 m/s east','17 m/s east','23 m/s west','17 m/s west'],'Galilean addition: 20 m/s east−3 m/s east=17 m/s east.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][176:186]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)|set(HELD)==set(range(177,187))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==535 and idx['chapterCounts']['Physics|'+STRAIGHT]==127 and idx['chapterCounts']['Physics|'+PLANE]==181
 assert not any((D/f).exists() for f in (*BANKS.values(),REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[18];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions={STRAIGHT:[],PLANE:[]};rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  ch=STRAIGHT if n>=179 else PLANE;a=KEY[n-177];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q177-square-pursuit' if n==177 else 'q178-hexagon-pursuit']] if n in (177,178) else []
  opts=[[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':19,'lockOrder':True,'img':imgs,'optionImages':opts,'note':f'Exercise 1 · Q{n} · PDF p.19 · {CODES[n-177]}','pdfReviewComplete':False}
  questions[ch].append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':19,'publisher_code':CODES[n-177],'printed_key':a,'chapter':ch,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 ordered=sorted([q for group in questions.values() for q in group],key=lambda q:q['no'])
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.19; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[19],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{'180':{'pdf_page':19,'publisher_code':CODES[3],'printed_key':KEY[3],'chapter':STRAIGHT,'reason':HELD[180]}},'transcription_digest':sha(json.dumps(ordered,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(BANKS.values()),'chapter_bank_files':BANKS,'new_questions':9,'new_ordered_choices':36,'held_questions':[180],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 for ch,name in BANKS.items():
  (D/name).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':questions[ch]},ensure_ascii=False,indent=2)+'\n');idx['chapterCounts']['Physics|'+ch]+=len(questions[ch])
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(BANKS.values()));(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.19: seven straight-line, two planar cards, Q180 held, two source figures; production unverified')
if __name__=='__main__':main()
