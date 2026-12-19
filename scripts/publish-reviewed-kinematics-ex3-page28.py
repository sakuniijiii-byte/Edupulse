#!/usr/bin/env python3
"""Review rendered Kinematics Exercise III p.28 Q1–8, preserving launch diagrams and holding Q3."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex3-page28-source-review.json';MANIFEST='pdf-kinematics-ex3-page28-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex3z01.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex3z01.json'}
CODES=dict(zip(range(1,9),'KN0240 KN0244 KN0245 KN0246 KN0247 KN0249 KN0250 KN0251'.split()))
FIGURES={'q7-launch':((329,335,473,437),'6474da0819087b2a6b1df2b546b50498bad7e6763ff6aa37f36a99adf769fc53'),
 'q8-trajectory':((350,595,574,681),'7f22d503006331b4a7c25322f0fea9dec84902935c81640d868339f379479d50')}
def fig(name):return f'pdf-figures/physics-kinematics-ex3-{name}.png'
HELD={3:'The return crossing occurs at t=2u/g−t₁ from launch, while the printed keyed choice (2) is 2(u/g−t₁)=2u/g−2t₁. None of the four displayed choices gives the requested time.'}
CARDS={
1:('A particle moves along the x-axis with x=2+8t−4t². What distance does it travel from t=0 to t=2?',
 ['0','8','12','16'],2,'The turning point v=8−8t=0 is at t=1. Positions at t=0,1,2 are 2,6,2; total distance is 4+4=8.'),
2:('A stone falls from a height h. Simultaneously a second stone is thrown upward from the ground so that its maximum height is 4h. When do they cross?',
 ['√(h/(8g))','√(8gh)','√(2gh)','√(h/(2g))'],1,'The upward launch speed satisfies u²/(2g)=4h, so u=√(8gh). Relative acceleration is zero and their separation h closes at speed u, giving t=h/u=√(h/(8g)).'),
4:('A stone is dropped from the top of a tower of height h. One second later another is dropped from a balcony 20 m below the top. They hit the ground together. Take g=10 m/s². Find h.',
 ['3125 m','312.5 m','31.25 m','25.31 m'],3,'If the first falls for t seconds, h=5t² and h−20=5(t−1)²; subtract to obtain t=2.5 s, h=31.25 m.'),
5:('A particle starts from rest, accelerates uniformly over distance S, then moves uniformly over 2S, then decelerates uniformly to rest over 3S in one straight line. Find average speed divided by maximum speed.',
 ['6/7','4/5','3/5','2/5'],3,'For maximum speed v the segment times are 2S/v, 2S/v and 6S/v; distance 6S in 10S/v gives mean/max=3/5.'),
6:('A hall ceiling is 40 m above the launch point. A ball is thrown at 56 m/s without hitting the ceiling. Which listed launch angle gives the greatest horizontal range? Take g=9.8 m/s².',
 ['25°','30°','45°','60°'],2,'Peak height 56² sin²θ/(2×9.8)≤40 means sin²θ≤1/4, so θ≤30°. Range increases with θ up to 45°, making 30° the largest allowed angle.'),
7:('Two particles are projected simultaneously from the same building: A at speed 2V and angle 30° above horizontal, B at speed V and angle 60° above horizontal. Which lands first?',
 ['Particle A','Particle B','Both at the same time','None of these'],2,'Vertical launch speeds are V and (√3/2)V. With equal launch height and gravity, time to ground increases with initial vertical speed; B arrives earlier.'),
8:('A projectile launched from a height H hits the floor after 1.5 s with velocity 10(î−ĵ) m/s. Find its initial speed.',
 ['10√5 m/s','5√5 m/s','15 m/s','30 m/s'],2,'Using the conventional g≈10 m/s², horizontal velocity starts at 10 m/s and initial vertical velocity is −10+10×1.5=5 m/s; initial speed is √(10²+5²)=5√5 m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==25
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==299 and idx['chapterCounts']['Physics|Motion in a Straight Line']==66
 assert set(CODES)==set(range(1,9))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[27].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Straight Line' if n<=5 else 'Motion in a Plane'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig(f'q{n}-launch' if n==7 else 'q8-trajectory')] if n in (7,8) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex3','sourcePdf':PDF,'sourcePage':28,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.28 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':28,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE III PDF P.28 EXCEPT Q3 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[28],
  'printed_key_pdf_page':30,'questions':review,'held_source_questions':{str(n):{'pdf_page':28,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Kinematics Exercise III p.28: seven cards, Q3 held; production unverified')
if __name__=='__main__':main()
