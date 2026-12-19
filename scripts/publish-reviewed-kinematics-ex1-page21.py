#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.21 Q196–204."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z12.json';REVIEW='pdf-kinematics-ex1-page21-source-review.json';MANIFEST='pdf-kinematics-ex1-page21-chapter-manifest.json'
KEY=[1,2,2,3,2,2,3,1,3];CODES=[f'KN{n:04}' for n in range(190,199)]
BOXES={'q203-relative-projectiles':(337,464,510,533)}
CARDS={
196:('A swimmer moves across a river at 9 km/h relative to water, perpendicular to its 6 km/h flow. What is the magnitude of ground velocity?',['√117 km/h','√340 km/h','√17 km/h','3√40 km/h'],'Perpendicular velocity components 9 and 6 km/h add by Pythagoras: √(9²+6²)=√117 km/h.'),
197:('A swimmer moves at 2 km/h relative to water against a 1 km/h current and wants to land exactly opposite the start. At what angle to the flow should they aim?',['60°','120°','145°','90°'],'Cancel the 1 km/h downstream flow with an upstream component: 2cosθ=−1, measured from the downstream flow, hence θ=120°.'),
198:('A boat rows at 10 km/h relative to water across a river 2 km wide with a 5 km/h current. If it lands directly opposite its start, what is crossing time?',['2√3/5 h','2/(5√3) h','3√2/5 h','5√2/3 h'],'Steer upstream with 5 km/h component to cancel flow; crossing component √(10²−5²)=5√3 km/h. Time=2/(5√3) h.'),
199:('A bird flies south at 40 km/h and a train moves east at 40 km/h. What is the bird velocity relative to a passenger in the train?',['40√2 km/h north-east','40√2 km/h south-east','40√2 km/h south-west','40√2 km/h north-west'],'Bird relative train has components 40 south and 40 west, so magnitude 40√2 km/h toward south-west.'),
200:('A bird flies north at 40 km/h while a train moves west at 40 km/h. What bird velocity does a passenger aboard the train observe?',['40 km/h north-east','40√2 km/h north-east','40 km/h north-west','40√2 km/h north-west'],'Relative to the westbound train, bird moves 40 km/h north and 40 km/h east, giving 40√2 km/h north-east.'),
201:('A particle changes velocity from 10 m/s east to 10 m/s north over 10 s. What is average acceleration?',['zero','√2 m/s² north-west','1/√2 m/s² north-east','1/√2 m/s² north-west'],'Δv=(−10 east,+10 north) m/s. Divide by 10 s: (−1,+1) m/s², magnitude √2 m/s² toward north-west.'),
202:('A person walks horizontally at 3 km/h while rain falls vertically at 10 km/h in the ground frame. What is the magnitude of rain velocity relative to the walker?',['√13 km/h','√7 km/h','√109 km/h','13 km/h'],'Subtracting the walker’s horizontal velocity leaves components 3 km/h horizontal and 10 km/h downward; magnitude √(3²+10²)=√109 km/h.'),
203:('Two particles start x apart in the source diagram. The left is launched rightward at u/√3 and 30°; the right is launched leftward at u and 60°. When does their horizontal separation reach zero?',['x/u','u/(2x)','2u/x','none of these'],'Horizontal closing speed=(u/√3)cos30°+u cos60°=u/2+u/2=u. Time=x/u, independently of vertical acceleration.'),
204:('Two positions are r₁(t)=3tî+4t²ĵ and r₂(t)=4t²î+3tĵ metres. What is their relative speed at t=1 s?',['1 m/s','3√2 m/s','5√2 m/s','7√2 m/s'],'Velocities at t=1 are (3,8) and (8,3) m/s. Their difference is (−5,+5), with magnitude 5√2 m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][195:204]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(196,205))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==539 and idx['chapterCounts']['Physics|'+CH]==186
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[20];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-196];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q203-relative-projectiles']] if n==203 else []
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':21,'lockOrder':True,'img':imgs,'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.21 · {CODES[n-196]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':21,'publisher_code':CODES[n-196],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.21; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[21],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':9,'new_ordered_choices':36,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=9;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.21: nine plane cards, one source figure; production unverified')
if __name__=='__main__':main()
