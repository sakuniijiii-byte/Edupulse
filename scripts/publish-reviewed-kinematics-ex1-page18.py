#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.18 Q168–176."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z12.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z09.json'}
REVIEW='pdf-kinematics-ex1-page18-source-review.json';MANIFEST='pdf-kinematics-ex1-page18-chapter-manifest.json'
KEY=[4,1,3,2,2,4,4,3,3];CODES=[f'KN{n:04}' for n in range(162,171)]
BOXES={'q171-velocity-sketch':(124,536,247,595),'q173-building-gaps':(363,167,484,244)}
CARDS={
168:('A stuntman runs horizontally off a roof. The next roof is 4.9 m lower and starts 6.2 m away. What is the minimum takeoff speed (g=9.8 m/s²)?',['3.1 m/s','4.0 m/s','4.9 m/s','6.2 m/s'],'Free-fall time √(2×4.9/9.8)=1 s. To cross 6.2 m horizontally requires at least 6.2 m/s.'),
169:('A ball is thrown horizontally from a 19.6 m tower. Its launch-to-impact displacement makes 45° with horizontal. What was its horizontal launch speed (g=9.8 m/s²)?',['9.8 m/s','4.9 m/s','14.7 m/s','2.8 m/s'],'A 45° displacement gives horizontal travel 19.6 m; fall time √(2×19.6/9.8)=2 s. Speed=19.6/2=9.8 m/s.'),
170:('A bomber flies horizontally at 150 m/s, 78.4 m above a level target. At what horizontal distance before the target must it release a bomb (g=9.8 m/s²)?',['0 m','300 m','600 m','1000 m'],'Free-fall time √(2×78.4/9.8)=4 s; horizontal travel=150×4=600 m.'),
171:('A body leaves a height horizontally at 20/√3 m/s, as in the source sketch. When does its velocity first make 60° with its initial velocity (g=10 m/s²)?',['1 s','2 s','1.5 s','2.5 s'],'tan60°=vvertical/vhorizontal=gt/(20/√3), hence gt=20 and t=2 s.'),
172:('For the source horizontally launched body with initial speed 20/√3 m/s, what horizontal displacement has it made when its velocity is at 60° to the initial velocity (g=10 m/s²)?',['20/√3 m','40/√3 m','50/√3 m','10/√3 m'],'At 60°, gt/u=√3, so t=2 s; horizontal displacement ut=(20/√3)×2=40/√3 m.'),
173:('The source diagram shows roofs A and B at heights 25 m and 5 m, separated horizontally by 4 m. What minimum horizontal jump speed lands on B (g=10 m/s²)?',['6 m/s','8 m/s','4 m/s','2 m/s'],'Roof-to-roof vertical drop=20 m, so time to B height=√(2×20/10)=2 s. Four-metre gap in 2 s requires 2 m/s.'),
174:('A train travels north at 54 km/h; a monkey runs south along its roof at 18 km/h relative to the train. What is the monkey’s velocity relative to the ground?',['5 m/s south','25 m/s south','10 m/s south','10 m/s north'],'Ground-frame velocity=15 m/s north−5 m/s north=10 m/s north.'),
175:('A lift accelerates downward at a . A dropped ball accelerates relative to an observer inside the lift and to a stationary observer on the ground, respectively, by how much?',['g, g','g−a, g−a','g−a, g','a, g'],'Ground acceleration is g downward; subtract the lift acceleration a downward to obtain g−a downward relative to the lift.'),
176:('A boat takes 2 h for an 8 km out-and-back trip on still water. If river current is 4 km/h, how long for 8 km upstream and 8 km downstream?',['140 min','150 min','160 min','170 min'],'Still-water speed=16 km/2 h=8 km/h. Upstream 8/(8−4)=2 h; downstream 8/(8+4)=2/3 h; total 160 min.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][167:176]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(168,177))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==533 and idx['chapterCounts']['Physics|'+STRAIGHT]==124 and idx['chapterCounts']['Physics|'+PLANE]==175
 assert not any((D/f).exists() for f in (*BANKS.values(),REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[17];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions={STRAIGHT:[],PLANE:[]};rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  ch=STRAIGHT if n>=174 else PLANE;a=KEY[n-168];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q171-velocity-sketch' if n in (171,172) else 'q173-building-gaps']] if n in (171,172,173) else []
  opts=[[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':18,'lockOrder':True,'img':imgs,'optionImages':opts,'note':f'Exercise 1 · Q{n} · PDF p.18 · {CODES[n-168]}','pdfReviewComplete':False}
  questions[ch].append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n-168],'printed_key':a,'chapter':ch,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 ordered=sorted([q for group in questions.values() for q in group],key=lambda q:q['no'])
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.18; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[18],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(ordered,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(BANKS.values()),'chapter_bank_files':BANKS,'new_questions':9,'new_ordered_choices':36,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 for ch,name in BANKS.items():
  (D/name).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':questions[ch]},ensure_ascii=False,indent=2)+'\n');idx['chapterCounts']['Physics|'+ch]+=len(questions[ch])
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(BANKS.values()));(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.18: three straight-line, six planar cards, two source figures; production unverified')
if __name__=='__main__':main()
