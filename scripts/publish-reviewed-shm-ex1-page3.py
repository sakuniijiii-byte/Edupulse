#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.3 Q13–26, holding undefined initial phase."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page3-source-review.json';MANIFEST='pdf-shm-ex1-page3-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z02.json'}
CODES={n:f'SH{n:04}' for n in range(13,27)}
FIGURES={}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={13:'The printed key (1) asserts x=a/2 with positive velocity at phase π/6. This assumes the unprovided convention x=a sinφ. Under x=a cosφ the particle instead has x=√3a/2 and negative velocity, so no listed inference follows independently of a definition.',
 15:'The stated displacement x(3 s)=√3a/2 does not specify the initial displacement or phase. Infinitely many angular frequencies and periods satisfy it. Printed key (1), 18 s, assumes a sine oscillation starting at the mean with positive velocity and its first crossing.'}
CARDS={
14:('Two SHM particles of the same frequency move in opposite directions as they cross their common mean position. What is their phase difference?',
 ['2π','2π/3','π','π/2'],3,'Opposite velocities at the same position mean the oscillations are in antiphase, separated by π radians.'),
16:('For x=a sinωt, let t₁ be the first time to move from x=0 to a/2 and t₂ from a/2 to a. What is t₁:t₂?',
 ['1:1','1:2','1:3','2:1'],2,'The phase advances are π/6 and π/2−π/6=π/3 respectively, hence times are in ratio 1:2.'),
17:('How long does an SHM particle take to reach maximum displacement from its mean position?',
 ['T/8','T/6','T/2','T/4'],4,'The trip from mean to turning point is one quarter-cycle, T/4.'),
18:('An SHM particle has period 6 s. How long does its first trip from the mean to a displacement equal to half the amplitude take?',
 ['3 s','2 s','1 s','1/2 s'],4,'Starting at the mean, sin(ωt)=1/2 first at phase π/6, so t=T/12=0.5 s.'),
19:('What is the phase difference between displacement and acceleration of an SHM particle?',
 ['π/4','π/2','π','2π'],3,'a=−ω²x makes acceleration antiphase with displacement: difference π radians.'),
20:('What is the phase difference between displacement and velocity in SHM?',
 ['π/4','π/2','π','2π'],2,'Velocity is the time derivative of sinusoidal displacement and differs in phase by π/2 radians.'),
21:('The maximum SHM speed is v₀. What is the speed at a point half an amplitude away from a position of rest?',
 ['v₀/√2','v₀','v₀√(3/2)','v₀√3/2'],4,'A rest point is an extreme x=a, so this point has |x|=a/2; v=v₀√(1−x²/a²)=v₀√3/2.'),
22:('An SHM particle has speed √3/2 times its mean-position speed. What is its displacement magnitude?',
 ['a/2','√3a/2','a√2','√2a'],1,'v/vmax=√(1−x²/a²)=√3/2 implies |x|=a/2.'),
23:('An SHM particle has acceleration magnitude 20 cm/s² at 5 cm displacement. What is its angular frequency in rad/s?',
 ['2','4','10','14'],1,'ω²=|a|/|x|=20/5=4 s⁻², so ω=2 rad/s.'),
24:('An SHM particle has amplitude 5 cm and period π s. What is its speed at displacement 3 cm from the mean?',
 ['8 cm/s','12 cm/s','2 cm/s','16 cm/s'],1,'ω=2π/T=2 rad/s, so v=ω√(A²−x²)=2√(25−9)=8 cm/s.'),
25:('An SHM particle has maximum speed 100 cm/s and maximum acceleration 157 cm/s². What is its approximate period?',
 ['4 s','1.57 s','0.25 s','1 s'],1,'ω=amax/vmax=1.57 rad/s, giving T≈2π/1.57≈4 s.'),
26:('An SHM particle has displacement 1 cm, speed 1 cm/s and acceleration magnitude 1 cm/s² at the same instant. What is its period?',
 ['π s','0.5π s','2π s','1.5π s'],3,'ω²=|a|/|x|=1 s⁻², hence T=2π/ω=2π s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==319 and idx['chapterCounts']['Physics|Oscillations']==52
 assert set(CODES)==set(range(13,27))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[2].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Oscillations'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-shm-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':3,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.3 EXCEPT Q13/Q15 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise I p.3: twelve cards, Q13/Q15 held for unspecified phase; production unverified')
if __name__=='__main__':main()
