#!/usr/bin/env python3
"""Review rendered Kinematics Exercise II p.25 Q19–26, source displacement graph and singular-motion hold."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-page25-source-review.json';MANIFEST='pdf-kinematics-ex2-page25-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z03.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z03.json'}
CODES=dict(zip(range(19,27),'KN0308 KN0309 KN0310 KN0311 KN0312 KN0313 KN0314 KN0315'.split()))
FIGURES={'q22-slopes':((76,596,225,721),'935103814a9dec223e7e1f56b3145991f8eabc6d80c30cc36bae04096eb613fc')}
def fig(name):return f'pdf-figures/physics-kinematics-ex2-{name}.png'
HELD={20:'The stem asserts zero initial velocity at the origin but v=ax⁻² is singular at x=0 for nonzero a. The keyed (3at)^(1/3) follows formal integration for t>0, yet has divergent speed at launch, contradicting the stated initial condition.'}
CARDS={
19:('A particle moves at uniform speed around a circle of radius R in period T. If projected at that speed at angle θ, its maximum projectile height equals 4R. Which expression gives θ?',
 ['cos⁻¹√(gT²/(π²R))','cos⁻¹√(π²R/(gT²))','sin⁻¹√(π²R/(gT²))','sin⁻¹√(2gT²/(π²R))'],4,'Circular speed is 2πR/T. H=u²sin²θ/(2g)=4R gives sin²θ=2gT²/(π²R).'),
21:('A ball is thrown from above the ground. For maximum horizontal range before it lands, how does the optimum launch angle compare with 45°?',
 ['Zero','45°','Greater than 45°','Less than 45°'],4,'A positive launch height contributes extra flight time; the optimum angle falls below the 45° value for equal launch and landing heights.'),
22:('Two displacement–time graphs start at the origin and make angles 30° and 45° with the time axis, respectively. What is the ratio of their velocities in the order shown?',
 ['1:1','1:2','1:√3','√3:1'],3,'Velocity is graph slope. tan30°:tan45°=(1/√3):1=1:√3.'),
23:('A body falls freely from rest. What is the ratio of distances it travels in the first, second, third and fourth seconds?',
 ['1:4:9:16','1:3:5:7','1:1:1:1','1:2:3:4'],2,'The distance in the nth second from rest under uniform acceleration is (g/2)(2n−1).'),
24:('A ball is projected at 10 m/s at 60° to the vertical. What is its speed at the highest point?',
 ['5√3 m/s','5 m/s','10 m/s','Zero'],1,'Horizontal speed remains 10sin60°=5√3 m/s at the apex.'),
25:('A stone is thrown vertically down from a building at 40 m/s and reaches ground at 60 m/s. Find building height using g=10 m/s².',
 ['140 m','80 m','100 m','120 m'],3,'From v²=u²+2gh, h=(60²−40²)/(20)=100 m.'),
26:('Rain falls vertically at 35 m/s. Wind begins to blow east-to-west at 12 m/s. At what angle relative to the original rain direction should a stationary boy hold his umbrella?',
 ['tan⁻¹(12/37) with wind','tan⁻¹(12/35) with rain','tan⁻¹(12/35) with wind','tan⁻¹(12/37) with rain'],2,'The resultant rain velocity has horizontal component 12 and downward component 35; its angle from vertical rain is tan⁻¹(12/35).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==35
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==309 and idx['chapterCounts']['Physics|Motion in a Straight Line']==88
 assert set(CODES)==set(range(19,27))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[24].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Plane' if n in (19,21,24,26) else 'Motion in a Straight Line'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q22-slopes')] if n==22 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex2','sourcePdf':PDF,'sourcePage':25,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.25 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':25,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE II PDF P.25 EXCEPT Q20 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[25],
  'printed_key_pdf_page':27,'questions':review,'held_source_questions':{str(n):{'pdf_page':25,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Kinematics Exercise II p.25: seven cards, Q20 held; Q27–35 pending; production unverified')
if __name__=='__main__':main()
