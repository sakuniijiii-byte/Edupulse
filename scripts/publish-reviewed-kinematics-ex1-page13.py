#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.13 Q110–117."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z11.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z04.json'}
REVIEW='pdf-kinematics-ex1-page13-source-review.json';MANIFEST='pdf-kinematics-ex1-page13-chapter-manifest.json'
KEY=[3,2,2,2,3,3,1,3];CODES=[f'KN{n:04}' for n in range(107,115)]
BOXES={'q110-plot':(127,114,220,173),'q110-opt1':(71,181,158,254),'q110-opt2':(177,181,275,254),'q110-opt3':(71,256,158,326),'q110-opt4':(177,256,275,326),'q111-plot':(107,408,224,481),'q112-plot':(91,585,250,663),'q113-plot':(443,119,545,211),'q115-plot':(468,422,544,483)}
CARDS={
110:('For the printed acceleration–time graph (positive, then zero, then positive), which ordered velocity–time graph has the correct shape?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'Acceleration is slope of v–t. Positive/zero/positive acceleration requires rising/flat/rising velocity: source option 3.'),
111:('In the printed v–t graph, what is displacement during the two intervals with nonzero acceleration?',['60 m','50 m','30 m','40 m'],'The rising and falling ramps each have average speed (1+4)/2=2.5 m/s for 10 s, giving 25+25=50 m.'),
112:('In the printed velocity–time graph, what is signed displacement from 0 to t₄?',['A+B+C+D+E','A+C−B−D','A+B+C+D','A+C+E−B+D'],'Area A is positive, B negative, C positive and D negative; region E occurs after t₄ and is excluded.'),
113:('A particle starts from rest and its acceleration drops linearly from 5 m/s² at t=0 to zero at t=6 s, as in the printed graph. What is maximum speed?',['7.5 m/s','15 m/s','30 m/s','37.5 m/s'],'Area under positive a–t triangle is Δv=½×6×5=15 m/s.'),
114:('A car accelerates from rest at 2 m/s², then brakes at 4 m/s² to rest. If total motion time is 3 s, what peak speed does it reach?',['2 m/s','3 m/s','4 m/s','6 m/s'],'taccelerate=v/2 and tbrake=v/4; total 3v/4=3 s gives v=4 m/s.'),
115:('In ideal projectile motion, which quantity is constant versus time in the source horizontal-line graph?',['kinetic energy','momentum','horizontal velocity','none of the above'],'Gravity does not change horizontal component of velocity, u cosθ; overall momentum and kinetic energy change.'),
116:('A projectile launched at 45° with speed u returns to the same elevation. What is horizontal range?',['u²/g','u²/(2g)','2u²/g','4u²/g'],'R=u²sin(2θ)/g=u²/g for θ=45°.'),
117:('A shell is fired vertically upward at speed v₁ relative to a ship moving horizontally at v₂. What horizontal range does a shore observer see on landing at launch height?',['2v₁²v₂/g','2v₁v₂²/g','2v₁v₂/g','2v₁²v₂²/g'],'Vertical flight time=2v₁/g and horizontal velocity=v₂; range=2v₁v₂/g.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][109:117]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(110,118))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==527 and idx['chapterCounts']['Physics|'+STRAIGHT]==119 and idx['chapterCounts']['Physics|'+PLANE]==123
 assert not any((D/f).exists() for f in (*BANKS.values(),REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[12];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions={STRAIGHT:[],PLANE:[]};rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  ch=STRAIGHT if n<=114 else PLANE;a=KEY[n-110];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[f'q{n}-plot']] if n in (110,111,112,113,115) else []
  opts=[[figs[f'q110-opt{i}']] for i in range(1,5)] if n==110 else [[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':13,'lockOrder':True,'img':imgs,'optionImages':opts,'note':f'Exercise 1 · Q{n} · PDF p.13 · {CODES[n-110]}','pdfReviewComplete':False}
  questions[ch].append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n-110],'printed_key':a,'chapter':ch,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 ordered=sorted([q for group in questions.values() for q in group],key=lambda q:q['no'])
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.13; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(ordered,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(BANKS.values()),'chapter_bank_files':BANKS,'new_questions':8,'new_ordered_choices':32,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 for ch,name in BANKS.items():
  (D/name).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':questions[ch]},ensure_ascii=False,indent=2)+'\n');idx['chapterCounts']['Physics|'+ch]+=len(questions[ch])
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(BANKS.values()));(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.13: five straight-line, three planar cards, nine figures; production unverified')
if __name__=='__main__':main()
