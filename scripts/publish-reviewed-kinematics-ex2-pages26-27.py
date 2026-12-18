#!/usr/bin/env python3
"""Review rendered Kinematics Exercise II pp.26–27 Q27–35, ordered x–t choices and resistance hold."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-pages26-27-source-review.json';MANIFEST='pdf-kinematics-ex2-pages26-27-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z04.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z04.json'}
CODES=dict(zip(range(27,36),'KN0316 KN0317 KN0318 KN0319 KN0320 KN0321 KN0322 KN0323 KN0324'.split()))
FIGURES={
 'q27-stop':((90,119,262,216),'ee8548e82e36624a32ca76499d3d17614c73460237f7a71d39a0452084c95474'),
 'q29-opt1':((88,530,175,585),'6107bede5bf877a905737c3e6a501e0a20047dfee93017c24564b4b21dd5fc34'),
 'q29-opt2':((88,591,175,646),'a3d3d70299ddae5f5d404c1dd855d8e337f52289dd2361d3a662243eab7bdacb'),
 'q29-opt3':((88,652,175,707),'6dd1c6bba315321bd01eb9805dfb2fc45b4e403745fe53c17c01e96d3399bc88'),
 'q29-opt4':((88,713,175,768),'d326e25aed38862a8ea257c0c8cbdc0c88f8b0cb4b578f21c4806b892c3f2f72'),
 'q35-apex':((108,147,266,217),'54bfb2b7299c928d424f6bd05efcd361becaae734c8cc915f94ad84c06ffde26')}
def fig(name):return f'pdf-figures/physics-kinematics-ex2-{name}.png'
HELD={33:'The keyed total block length 27 cm assumes a constant opposing force (uniform deceleration) as the bullet penetrates. The stem specifies only a rectangular wooden block, with no constant-resistance model; velocity after 24 cm alone does not determine the remaining stopping distance.'}
CARDS={
27:('The shown displacement–time graph rises linearly until t₀ and then becomes horizontal. Which statement correctly describes the particle?',
 ['Accelerates throughout','Accelerates until t₀, then moves at constant velocity','Is at rest throughout','Moves at constant velocity until t₀, then stops'],4,'A straight nonhorizontal x–t line has constant velocity; the horizontal segment after t₀ has zero velocity.'),
28:('A cricket ball is thrown at 20 m/s at 30° above horizontal. What is its maximum height? Take g=10 m/s².',
 ['5 m','10 m','20 m','25 m'],1,'Vertical initial velocity is 20sin30°=10 m/s; H=u_y²/(2g)=100/20=5 m.'),
29:('Which of the four ordered position–time diagrams represents positive acceleration?',
 ['Diagram (1)','Diagram (2)','Diagram (3)','Diagram (4)'],1,'Positive acceleration increases the slope of an x–t curve. Diagram (1) is concave upward; (2) is concave downward, and (3)/(4) are linear.'),
30:('A bullet is fired at 280 m/s, 30° above horizontal. What maximum height does it attain? Take g=9.8 m/s².',
 ['2000 m','1000 m','3000 m','2800 m'],2,'Vertical launch speed 280sin30°=140 m/s; H=140²/(2×9.8)=1000 m.'),
31:('A vehicle travels half the distance at speed v and the other half at speed 2v. What is its average speed?',
 ['2v/3','4v/3','3v/4','v/3'],2,'For equal distances the harmonic mean is 2/(1/v+1/(2v))=4v/3.'),
32:('A student on a bridge throws a ball vertically upward at 4 m/s. The ball hits the river after 4 s. What is the bridge height above water? Take g=10 m/s².',
 ['60 m','64 m','68 m','56 m'],2,'From release to water, displacement is 4×4−(1/2)10×4²=16−80=−64 m.'),
34:('A particle has position r⃗(t)=4t î+2t² ĵ+5 k̂ metres. At t=1 s, find speed and direction of velocity relative to the x-axis.',
 ['4√2 m/s, 45°','4√2 m/s, 60°','3√2 m/s, 30°','3√2 m/s, 45°'],1,'Differentiating gives v⃗=4î+4tĵ. At t=1 its components are (4,4), speed 4√2 m/s and angle 45°.'),
35:('A ball is launched at 20 m/s, 60° above horizontal as shown. What is its speed at the highest point B?',
 ['20 m/s','10√3 m/s','Zero','10 m/s'],4,'At the apex vertical velocity vanishes but horizontal velocity remains 20cos60°=10 m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==35
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==311 and idx['chapterCounts']['Physics|Motion in a Straight Line']==91
 assert set(CODES)==set(range(27,36))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[26 if name=='q35-apex' else 25].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Straight Line' if n in (27,29,31) else 'Motion in a Plane'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q27-stop')] if n==27 else [fig('q35-apex')] if n==35 else []
  optfigs=[[fig(f'q29-opt{i}')] for i in range(1,5)] if n==29 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex2','sourcePdf':PDF,'sourcePage':26 if n<=34 else 27,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.{26 if n<=34 else 27} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':26 if n<=34 else 27,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE II PDF PP.26–27 EXCEPT Q33 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[26,27],
  'printed_key_pdf_page':27,'questions':review,'held_source_questions':{str(n):{'pdf_page':26 if n<=34 else 27,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Kinematics Exercise II pp.26–27: eight cards, Q33 held; Exercise II reviewed; production unverified')
if __name__=='__main__':main()
