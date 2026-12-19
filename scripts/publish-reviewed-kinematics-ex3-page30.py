#!/usr/bin/env python3
"""Review rendered Kinematics Exercise III p.30 Q19–25; hold unit mismatch Q19 and signed-power ambiguity Q23."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex3-page30-source-review.json';MANIFEST='pdf-kinematics-ex3-page30-chapter-manifest.json'
CHAPTERS={'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex3z03.json',
 'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex3z03.json'}
CODES=dict(zip(range(19,26),'KN0203 KN0207 KN0208 KN0213 KN0215 KN0225 KN0227'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-kinematics-ex3-{name}.png'
HELD={19:'Printed stem asks “How long” (time) but all four choices are distances in metres. The printed key (4), 16 m, is the distance travelled to rest, whereas time to rest is 2 s.',
23:'For x=(t+5)⁻¹, velocity v=−(t+5)⁻² is negative on the physical time domain, while acceleration a=2(t+5)⁻³>0. Keyed (velocity)^(3/2) is not a real-valued quantity for negative v; only |v|^(3/2) would give the intended proportionality.'}
CARDS={
20:('A particle starts at zero velocity and has acceleration f(t)=f₀(1−t/T). At the instant f=0, what is its velocity?',
 ['f₀T/2','f₀T','f₀T²/2','f₀T²'],1,'Acceleration vanishes at t=T; integrating from 0 to T gives v=f₀[T−T/2]=f₀T/2.'),
21:('A particle has x=9t²−t³ metres. Find its position when its speed in the +x direction is greatest.',
 ['24 m','32 m','54 m','81 m'],3,'Velocity 18t−3t² has its positive maximum at t=3 s, when x=9×9−27=54 m.'),
22:('A body begins at rest and accelerates constantly for 20 s. Let S₁ be distance in the first 10 s, S₂ the distance in the next 10 s. What is S₂?',
 ['S₁','2S₁','3S₁','4S₁'],3,'With s(t)=at²/2, S₁=50a and S₂=s(20)−s(10)=150a=3S₁.'),
24:('A projectile has equal horizontal range and maximum height. What is its launch angle?',
 ['tan⁻¹(2)','45°','tan⁻¹(1/4)','tan⁻¹(4)'],4,'Equate u² sin2θ/g=u² sin²θ/(2g): 2sinθcosθ=sin²θ/2, hence tanθ=4.'),
25:('A stone dropped from height h hits the ground with momentum P. If dropped from a height 100% greater, by what percent does its impact momentum change?',
 ['200%','100%','68%','41%'],4,'Height doubles; free-fall impact speed and momentum scale with √h. Increase (√2−1)×100%≈41%.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==25
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==303 and idx['chapterCounts']['Physics|Motion in a Straight Line']==76
 assert set(CODES)==set(range(19,26))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[29].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Motion in a Plane' if n==24 else 'Motion in a Straight Line'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-kinematics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex3','sourcePdf':PDF,'sourcePage':30,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.30 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':30,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE III PDF P.30 EXCEPT Q19/Q23 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[30],
  'printed_key_pdf_page':30,'questions':review,'held_source_questions':{str(n):{'pdf_page':30,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Kinematics Exercise III p.30: five cards, Q19/Q23 held; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
