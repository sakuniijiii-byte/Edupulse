#!/usr/bin/env python3
"""Review rendered SHM Exercise I pp.9–10 Q89–101; hold unspecified Earth-scale pendulum geometry."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-pages9-10-source-review.json';MANIFEST='pdf-shm-ex1-pages9-10-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z08.json'}
CODES=dict(zip(range(89,102),'SH0096 SH0097 SH0098 SH0099 SH0100 SH0101 SH0103 SH0104 SH0105 SH0106 SH0107 SH0108 SH0109'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={
96:'For a pendulum length equal to Earth’s radius, the stem does not locate the pivot or bob relative to Earth or define how variable gravity and Earth curvature are treated. The fixed-g small-angle formula T=2π√(R/g) gives about 84.6 min (choice 1), while printed key (2) gives 59.8 min via an unstated Earth-scale geometry formula with effective g doubled. Neither follows uniquely.',
97:'“Maximum period” of an arbitrarily long pendulum is undefined without locating pivot and bob and specifying Earth gravity variation/allowed geometry. Under fixed g, T=2π√(L/g) grows without bound (choice 1); printed key (4), 1½ hours, assumes a different unstated Earth-scale geometry.'}
CARDS={
89:('For a small-amplitude simple pendulum of unchanged length, if its amplitude doubles, how does its maximum speed change?',
 ['Halves','Doubles','Quadruples','Becomes one quarter'],2,'For small-angle pendulum SHM at fixed length, vmax=ωA. Double amplitude doubles maximum speed.'),
90:('A simple pendulum has length 39.2/π² m. With g=9.8 m/s², what is its period?',
 ['4 s','8 s','2 s','3 s'],1,'T=2π√(L/g)=2π√(4/π²)=4 s.'),
91:('If a simple pendulum length becomes four times its original value, what is its new period?',
 ['Twice the original','Unchanged','Half the original','√2 times the original'],1,'For fixed g, T∝√L, so fourfold length doubles period.'),
92:('How long does a seconds pendulum take to move from one extreme to the other?',
 ['1 s','2 s','1/2 s','4 s'],1,'A seconds pendulum has full period 2 s. Consecutive extremes are half a period apart: 1 s.'),
93:('What is the approximate length of a seconds pendulum on Earth?',
 ['1 m','1 cm','2 m','2 cm'],1,'For T=2 s, L=g(T/2π)²≈9.8/π²≈0.993 m.'),
94:('What is the period of a simple pendulum inside an artificial satellite in orbit, despite Earth’s gravity at that height being g/4?',
 ['2π√(2L/g)','2π√(L/(2g))','Zero','Infinity'],4,'In free fall the satellite and bob share Earth’s acceleration; effective gravity is zero, so no finite restoring pendulum oscillation occurs.'),
95:('Why does a real oscillating pendulum eventually stop?',
 ['Energy becomes kinetic','Energy becomes potential','Mechanical energy dissipates as heat','Energy is destroyed'],3,'Air resistance and friction dissipate oscillatory mechanical energy into thermal energy.'),
98:('What work does the string tension perform over one complete oscillation of an ideal pendulum?',
 ['Equal to total pendulum energy','Equal to kinetic energy','Equal to potential energy','Zero'],4,'String tension is radial while the pendulum displacement is tangential; their dot product vanishes at each instant.'),
99:('A lift rises with acceleration g/3. A pendulum has stationary-lift period T. What is its period in the accelerating lift?',
 ['T/2','√3 T/2','√3 T/4','T/4'],2,'Effective g is g+g/3=4g/3; Tnew/T=√(g/(4g/3))=√3/2.'),
100:('A child standing up on a swing from a seated position changes its period how?',
 ['Increases','Decreases','Remains the same','Depends on child length as listed'],2,'Standing raises the center of mass and shortens effective pendulum length, reducing the period.'),
101:('A simple pendulum has period T in a vehicle. What is its period when the vehicle moves at constant velocity?',
 ['Less than T','Equal to T','More than T','Cannot predict'],2,'Constant velocity adds no acceleration; effective gravity and pendulum length remain unchanged.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==325 and idx['chapterCounts']['Physics|Oscillations']==126
 assert set(CODES)==set(range(89,102))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[7].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':9 if n<=100 else 10,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.{9 if n<=100 else 10} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9 if n<=100 else 10,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF PP.9–10 Q89–101 EXCEPT Q96/Q97 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9,10],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':9 if n<=100 else 10,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED SHM Exercise I pp.9–10: eleven cards, Q96/Q97 held for Earth-scale geometry; Exercise I reviewed; production unverified')
if __name__=='__main__':main()
