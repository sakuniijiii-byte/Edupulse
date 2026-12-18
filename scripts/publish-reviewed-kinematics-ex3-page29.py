#!/usr/bin/env python3
"""Review rendered Kinematics Exercise III p.29 Q9–18; hold Q12–13 due self-reference typo."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex3-page29-source-review.json';MANIFEST='pdf-kinematics-ex3-page29-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex3z02.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex3z02.json'}
CODES=dict(zip(range(9,19),'KN0252 KN0253 KN0254 KN0255 KN0256 KN0258 KN0259 KN0260 KN0262 KN0263'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-kinematics-ex3-{name}.png'
HELD={12:'Printed stem says “In above question 12” while itself numbered 12. It must implicitly mean Q11 to establish the belt, the insect and the markers. Preserve printed key (1), but do not silently correct its self-reference in a canonical card.',
13:'Printed stem refers to Q12, which is itself held for a self-reference to Q12 rather than the necessary belt setup Q11. Key (2) depends on that defective chain; hold rather than silently supplying missing context.'}
CARDS={
9:('For the projectile of Exercise III Q8 (final velocity 10(î−ĵ) m/s after 1.5 s), what is its angle of projection?',
 ['tan⁻¹(3/2)','tan⁻¹(1/2)','tan⁻¹(2)','tan⁻¹(1)'],2,'From Q8 initial velocity components are (10,5) m/s using g≈10 m/s². Hence tanθ=5/10=1/2.'),
10:('For the projectile of Exercise III Q8–9, what is its original height H above the floor?',
 ['3.75 m','2.25 m','1.50 m','4.75 m'],1,'Initial vertical speed 5 m/s; in 1.5 s vertical displacement is 5(1.5)−(1/2)(10)(1.5)²=−3.75 m. Thus H=3.75 m.'),
11:('A horizontal belt moves right at 2 m/s. Two marks on it are 60 m apart. An insect runs back and forth between them at constant speed 4 m/s relative to the belt. When it runs along belt motion, what speed does a stationary observer see?',
 ['6 m/s','2 m/s','1.5 m/s','4 m/s'],1,'Galilean addition along the belt: 4+2=6 m/s.'),
14:('In straight-line motion, distance travelled is proportional to the square root of elapsed time. Acceleration is proportional to which power of speed v?',
 ['v','v²','v³','√v'],3,'x∝t^1/2 implies v∝t^−1/2 and a∝t^−3/2∝v³.'),
15:('A particle travels 10 m in the first 5 s and 10 m in the next 3 s under constant acceleration. What distance does it travel in the following 2 s?',
 ['8.3 m','9.3 m','10.3 m','None of these'],1,'5u+(25/2)a=10 and 3u+(39/2)a=10 give a=1/3 m/s² and u=7/6 m/s. Distance from t=8 to t=10 is 2u+18a=25/3≈8.3 m.'),
16:('A balloon rises from the ground at acceleration 1.25 m/s². After 8 s a stone is released from it. Taking g=10 m/s², the stone will:',
 ['Have a displacement of 50 m','Cover 40 m to reach the ground','Reach the ground in 4 s','Begin moving downward immediately'],3,'At release y=40 m and upward velocity 10 m/s. Setting 40+10t−5t²=0 gives t=4 s to the ground.'),
17:('A man walks 2.5 km to a market at 5 km/h, immediately turns back, and walks home at 7.5 km/h. What is his average speed over the first 40 minutes?',
 ['5 km/h','25/4 km/h','30/4 km/h','45/8 km/h'],4,'First leg takes 30 min. In the remaining 10 min he returns 1.25 km; total distance 3.75 km in 2/3 h gives 45/8 km/h.'),
18:('A man throws balls vertically upward at the same speed every 2 s. What launch speed allows more than two balls to be in the air at some time? Take g=9.8 m/s².',
 ['More than 19.6 m/s','At least 9.8 m/s','Any speed less than 19.6 m/s','Only 19.6 m/s'],1,'For three launches two intervals apart to overlap while airborne, time of flight 2u/g must exceed 4 s, so u>19.6 m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==25
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==301 and idx['chapterCounts']['Physics|Motion in a Straight Line']==70
 assert set(CODES)==set(range(9,19))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[28].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Plane' if n<=10 else 'Motion in a Straight Line'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex3','sourcePdf':PDF,'sourcePage':29,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.29 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':29,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE III PDF P.29 EXCEPT Q12/Q13 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[29],
  'printed_key_pdf_page':30,'questions':review,'held_source_questions':{str(n):{'pdf_page':29,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Motion in a Straight Line','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics Exercise III p.29: eight cards, Q12/Q13 held; production unverified')
if __name__=='__main__':main()
