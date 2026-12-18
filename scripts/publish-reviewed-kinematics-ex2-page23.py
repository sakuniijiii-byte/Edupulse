#!/usr/bin/env python3
"""Review rendered Kinematics Exercise II p.23 Q1–8, source-locked previous-year cards."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-page23-source-review.json';MANIFEST='pdf-kinematics-ex2-page23-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z01.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z01.json'}
CODES=dict(zip(range(1,9),'KN0231 KN0232 KN0233 KN0234 KN0235 KN0236 KN0237 KN0238'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-kinematics-ex2-{name}.png'
HELD={6:'The stem asks for distance for v(t)=At+Bt² with arbitrary constants A and B. The keyed integral is displacement; if velocity reverses sign between 1 s and 2 s, distance is ∫|v|dt instead. No sign condition is given.'}
CARDS={
1:('A projectile fired from Earth at 5 m/s and angle θ has the same trajectory as one fired on another planet at 3 m/s and the same angle. Given Earth g=9.8 m/s², what is the planet’s gravitational acceleration?',
 ['3.5 m/s²','5.9 m/s²','16.3 m/s²','110.8 m/s²'],1,'Same trajectory at equal angle requires u²/g equal: gplanet=9.8×(3/5)²≈3.5 m/s².'),
2:('A particle has coordinates (2 m,3 m) at t=0, (6 m,7 m) at t=2 s and (13 m,14 m) at t=5 s. Find its average velocity vector from t=0 to 5 s.',
 ['(13î+14ĵ)/5','7(î+ĵ)/3','2(î+ĵ)','11(î+ĵ)/5'],4,'Displacement from t=0 to 5 is (11,11) m; divide by 5 s for 11(î+ĵ)/5 m/s.'),
3:('A particle moves in one dimension with velocity v(x)=βx^(−2n), where β and n are constants. Find its acceleration as a function of x.',
 ['−2nβ²x^(−4n−1)','−2β²x^(−2n+1)','−2nβ²e^(−4n+1)','−2nβ²x^(−2n−1)'],1,'a=v dv/dx=(βx^(−2n))(−2nβx^(−2n−1))=−2nβ²x^(−4n−1).'),
4:('Ship A moves west at 10 km/h while ship B, initially 100 km south of A, moves north at 10 km/h. After how long is their separation smallest?',
 ['5 h','5√2 h','10√2 h','0 h'],1,'Relative position of B is (0,−100) km; relative velocity is (10,10) km/h. Minimum distance occurs at t=−r·v/|v|²=1000/200=5 h.'),
5:('Particles A and B move at constant velocities v⃗₁ and v⃗₂ from initial positions r⃗₁ and r⃗₂. Which condition is necessary for their collision?',
 ['r⃗₁−r⃗₂=v⃗₁−v⃗₂','(r⃗₁−r⃗₂)/|r⃗₁−r⃗₂|=(v⃗₂−v⃗₁)/|v⃗₂−v⃗₁|','r⃗₁·v⃗₁=r⃗₂·v⃗₂','r⃗₁×v⃗₁=r⃗₂×v⃗₂'],2,'For a future collision (r₁−r₂)=(v₂−v₁)t with t>0; their unit directions must coincide.'),
7:('Cars P and Q start simultaneously with xP(t)=at+bt² and xQ(t)=ft−t². When do they have the same velocity?',
 ['(a+f)/(2(1+b))','(f−a)/(2(1+b))','(a−f)/(1+b)','(a+f)/(2(b−1))'],2,'Set a+2bt=f−2t and solve t=(f−a)/(2(1+b)).'),
8:('Preeti walks up a stationary escalator in time t₁; standing on the moving escalator takes time t₂. How long does she take walking on the moving escalator?',
 ['t₁t₂/(t₂−t₁)','t₁t₂/(t₂+t₁)','t₁−t₂','(t₁+t₂)/2'],2,'For fixed escalator length L, walking and escalator speeds are L/t₁ and L/t₂; combined travel time is L/(L/t₁+L/t₂)=t₁t₂/(t₁+t₂).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==35
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==305 and idx['chapterCounts']['Physics|Motion in a Straight Line']==80
 assert set(CODES)==set(range(1,9))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[22].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Plane' if n in (1,2,4,5) else 'Motion in a Straight Line'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex2','sourcePdf':PDF,'sourcePage':23,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.23 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':23,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE II PDF P.23 Q1–8; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[23],
  'printed_key_pdf_page':27,'questions':review,'held_source_questions':{str(n):{'pdf_page':23,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Kinematics Exercise II p.23: seven cards, Q6 held; Q9–35 pending; production unverified')
if __name__=='__main__':main()
