#!/usr/bin/env python3
"""Review rendered Kinematics Exercise II p.24 Q9–18, conservative inclined-plane hold."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-page24-source-review.json';MANIFEST='pdf-kinematics-ex2-page24-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z02.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z02.json'}
CODES=dict(zip(range(9,19),'KN0239 KN0299 KN0300 KN0301 KN0302 KN0303 KN0304 KN0305 KN0306 KN0307'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-kinematics-ex2-{name}.png'
HELD={11:'The stem does not state whether the object is launched along the inclined surface or projected as a free projectile, nor specify a launch direction. The keyed ratio 1:√3 assumes motion up the smooth plane, with stopping distance u²/(2g sinα).'}
CARDS={
9:('A particle has x=5t−2t² and y=10t in metres. What is its acceleration at t=2 s?',
 ['5 m/s²','−4 m/s²','−8 m/s²','0'],2,'The component accelerations are d²x/dt²=−4 m/s² and d²y/dt²=0, so acceleration is −4 m/s² along x.'),
10:('A swimmer can move at 20 m/s in still water while the river flows east at 10 m/s. From the south bank, what angle west of north should the swimmer aim to cross in the shortest path?',
 ['30° west','0°','60° west','45° west'],1,'To make the ground track due north the westward swimming component must cancel the current: 20sinθ=10, giving θ=30°.'),
12:('A person in a uniformly moving elevator drops a coin to its floor. Compare the fall time t₁ when the elevator is at rest and t₂ when it moves at constant velocity.',
 ['Depends on direction','t₁<t₂','t₁>t₂','t₁=t₂'],4,'A constant-velocity elevator is an inertial frame; relative initial velocity of coin to floor is zero and relative acceleration is g in either case.'),
13:('Two bullets are fired horizontally toward one another simultaneously at 25 m/s from roofs 100 m apart, each 200 m high. When and at what height do they collide? Take g=10 m/s².',
 ['After 2 s at 180 m','After 2 s at 20 m','After 4 s at 120 m','They do not collide'],1,'Horizontal closing speed is 50 m/s, so t=100/50=2 s. Each falls (1/2)10(2²)=20 m from 200 m, colliding at 180 m.'),
14:('A person travels distance x at constant speed v₁ and an equal distance x at speed v₂. Which relation gives the average speed v?',
 ['1/v=1/v₁+1/v₂','2/v=1/v₁+1/v₂','v/2=(v₁+v₂)/2','v=√(v₁v₂)'],2,'Total distance 2x and time x/v₁+x/v₂ give v=2/(1/v₁+1/v₂).'),
15:('A ball thrown vertically downward at 20 m/s from a tower reaches ground at 80 m/s. Find tower height for g=10 m/s².',
 ['300 m','360 m','340 m','320 m'],1,'v²=u²+2gh gives h=(80²−20²)/(20)=300 m.'),
16:('A ball dropped from a building roof crosses a 1.5 m high top-floor window in 0.1 s. What was its speed at the uppermost point of the window? Take g=10 m/s².',
 ['15.5 m/s','14.5 m/s','4.5 m/s','20 m/s'],2,'Across the window, 1.5=0.1v+0.5(10)(0.1)²; v=(1.5−0.05)/0.1=14.5 m/s.'),
17:('A block starts from rest on a smooth inclined plane. Sₙ is the distance it travels between t=n−1 and t=n. Find Sₙ/Sₙ₊₁.',
 ['(2n−1)/(2n)','(2n−1)/(2n+1)','(2n+1)/(2n−1)','2n/(2n−1)'],2,'Uniform acceleration gives distance in the nth second (a/2)(2n−1), hence the ratio (2n−1)/(2n+1).'),
18:('A car accelerates from rest at 5 m/s². At t=4 s a ball is released from a window. What are the ball’s speed and acceleration at t=6 s? Take g=10 m/s².',
 ['20 m/s, 5 m/s²','20 m/s, 0','20√2 m/s, 0','20√2 m/s, 10 m/s²'],4,'The ball keeps horizontal velocity 20 m/s at release and gains downward velocity 20 m/s in 2 s. Speed is 20√2 m/s; acceleration remains g=10 m/s².')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==35
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==307 and idx['chapterCounts']['Physics|Motion in a Straight Line']==83
 assert set(CODES)==set(range(9,19))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[23].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Plane' if n in (9,10,13,18) else 'Motion in a Straight Line'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex2','sourcePdf':PDF,'sourcePage':24,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.24 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':24,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE II PDF P.24 EXCEPT Q11 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[24],
  'printed_key_pdf_page':27,'questions':review,'held_source_questions':{str(n):{'pdf_page':24,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Motion in a Straight Line','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics Exercise II p.24: nine cards, Q11 held; Q19–35 pending; production unverified')
if __name__=='__main__':main()
