#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.20 Q187–195."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z14.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z11.json'}
REVIEW='pdf-kinematics-ex1-page20-source-review.json';MANIFEST='pdf-kinematics-ex1-page20-chapter-manifest.json'
KEY=[1,4,2,2,1,2,1,1,3];CODES=[f'KN{n:04}' for n in range(181,190)]
BOXES={}
HELD={}
CARDS={
187:('A motorcycle travels at 80 km/h ahead of a car moving in the same direction at 65 km/h. What is the motorcycle’s velocity relative to the car?',['15 km/h','20 km/h','25 km/h','145 km/h'],'The relative velocity is 80−65=15 km/h in the shared direction.'),
188:('A 100 m train crosses a person walking oppositely at 5 km/h in 7.2 s. What is the train’s speed?',['40 km/h','25 km/h','20 km/h','45 km/h'],'Relative speed=100/7.2 m/s=50 km/h. In opposite directions, train speed+5=50, so train speed=45 km/h.'),
189:('An elevator accelerates upward at 6 ft/s² when a bolt falls 9.5 ft from its ceiling to the floor. With g=32 ft/s², how long until it hits?',['√2 s','1/√2 s','2√2 s','1/(2√2) s'],'Relative downward acceleration of bolt versus rising elevator is g+6=38 ft/s². Thus 9.5=½×38t², t=1/√2 s.'),
190:('A 210 m train moves north at 25 m/s. A bird flies south just above it at 5 m/s. How long does the bird take to cross the train?',['6 s','7 s','9 s','10 s'],'Opposite relative speed=25+5=30 m/s, so crossing its 210 m length takes 7 s.'),
191:('Ball A is launched vertically up at 20 m/s from the ground while B is launched vertically down at 20 m/s from 40 m above it. Where do they collide (g=10 m/s²)?',['15 m above ground','15 m below the tower top','20 m above ground','20 m below the tower top'],'Both have identical gravitational acceleration; their closing speed stays 40 m/s, giving t=1 s. A then reaches y=20−5=15 m above ground.'),
192:('A is launched vertically upward from the ground at speed v₀ while B is dropped simultaneously from height H. If they meet at height H/2 above ground, what is v₀?',['√(2gH)','√(gH)','½√(gH)','√(2g/H)'],'The relative closing speed is v₀, so meeting time t=H/v₀. For A, H/2=v₀t−gt²/2=H−gH²/(2v₀²), hence v₀=√(gH).'),
193:('A runner moves horizontally at speed v holding a long hollow tube. Rain falls vertically at speed u relative to ground. At what angle to vertical should the tube point to admit rain without striking its sides?',['tan⁻¹(v/u)','sin⁻¹(v/u)','tan⁻¹(u/v)','cos⁻¹(v/u)'],'Relative to the runner the rain has horizontal speed v and vertical speed u; the angle from vertical satisfies tanθ=v/u.'),
194:('A river flows west at 5 m/min. A swimmer can move at 10 m/min relative to water and wants to cross from the south bank in the shortest time. Which way should they swim?',['due north','north-east','north-east at twice the stream speed','none of these'],'Crossing time depends on the northward swim component, which is maximized by swimming due north relative to water; drift does not change that time.'),
195:('A boat moves at (3î+4ĵ) relative to ground while river water moves at (−3î−4ĵ). What is boat velocity relative to water?',['8ĵ','5√2','6î+8ĵ','−6î−8ĵ'],'Subtract water ground velocity from boat ground velocity: (3,4)−(−3,−4)=(6,8).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][186:195]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)|set(HELD)==set(range(187,196))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==537 and idx['chapterCounts']['Physics|'+STRAIGHT]==134 and idx['chapterCounts']['Physics|'+PLANE]==183
 assert not any((D/f).exists() for f in (*BANKS.values(),REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[19];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions={STRAIGHT:[],PLANE:[]};rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  ch=STRAIGHT if n<=192 else PLANE;a=KEY[n-187];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  opts=[[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':20,'lockOrder':True,'img':imgs,'optionImages':opts,'note':f'Exercise 1 · Q{n} · PDF p.20 · {CODES[n-187]}','pdfReviewComplete':False}
  questions[ch].append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':20,'publisher_code':CODES[n-187],'printed_key':a,'chapter':ch,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 ordered=sorted([q for group in questions.values() for q in group],key=lambda q:q['no'])
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.20; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[20],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(ordered,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(BANKS.values()),'chapter_bank_files':BANKS,'new_questions':9,'new_ordered_choices':36,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 for ch,name in BANKS.items():
  (D/name).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':questions[ch]},ensure_ascii=False,indent=2)+'\n');idx['chapterCounts']['Physics|'+ch]+=len(questions[ch])
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(BANKS.values()));(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.20: six straight-line, three planar cards, no holds or figures; production unverified')
if __name__=='__main__':main()
