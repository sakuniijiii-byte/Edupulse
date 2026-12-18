#!/usr/bin/env python3
"""Review rendered SHM Exercise III pp.16–17 Q10–19, preserving O–P diagram and final printed grid."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex3-pages16-17-source-review.json';MANIFEST='pdf-shm-ex3-pages16-17-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex3z02.json'}
CODES=dict(zip(range(10,20),'SH0153 SH0154 SH0155 SH0118 SH0120 SH0121 SH0122 SH0123 SH0125 SH0126'.split()))
FIGURES={'q11-mean-point':((128,225,220,249),'927ae20084581fb4920df3caf0d7bc9b6479580f1fb0f5226003dc5e70a82df8')}
def fig(name):return f'pdf-figures/physics-shm-ex3-{name}.png'
HELD={}
CARDS={
10:('A pendulum has period T₁. Its suspension moves upward as y=Kt² with K=1 m/s². If its new period is T₂, find T₁²/T₂² for g=10 m/s².',
 ['6/5','5/6','1','4/5'],1,'The suspension accelerates upward at 2K=2 m/s²; effective gravity is 12, so T₁²/T₂²=(g+2K)/g=6/5.'),
11:('An SHM particle passes mean point O and reaches point P where its kinetic energy is half the peak value. How long does O→P take for period T?',
 ['T/2','T/4','T/(2√2)','T/8'],4,'K/Kmax=1−(x/A)²=1/2 at x=A/√2. Starting at O, x=A sinωt gives ωt=π/4, hence t=T/8.'),
12:('A 400 N/m spring oscillator has at one instant displacement x=0.100 m, velocity v=−15.0 m/s and acceleration a=−90 m/s². What are amplitude and mass?',
 ['0.2 m, 0.84 kg','0.3 m, 0.76 kg','0.4 m, 0.54 kg','0.5 m, 0.44 kg'],4,'ω²=−a/x=900 s⁻² and m=k/ω²=400/900≈0.44 kg. A²=x²+(v/ω)²=.01+.25=.26 m², so A≈0.5 m.'),
13:('The kinetic energy of an SHM particle is K=K₀cos²(ωt). What are maximum potential energy and total energy, respectively?',
 ['K₀ and K₀','0 and 2K₀','K₀/2 and K₀','K₀ and 2K₀'],1,'K ranges from 0 to K₀. With the usual zero potential at mean, the conserved total and maximum potential energies both equal K₀.'),
14:('Two SHMs of equal amplitude have angular frequencies 100 and 1000 rad/s. What is their maximum acceleration ratio in that order?',
 ['1:10³','1:10⁴','1:10','1:10²'],4,'amax=ω²A, so (100/1000)²=1/100.'),
15:('An SHM particle has x=a sin(ωt+π/6) and period T. What smallest positive elapsed time makes its velocity half its maximum?',
 ['T/3','T/12','T/8','T/6'],2,'v/vmax=cos(ωt+π/6). The next phase with cos=1/2 is π/3, a change π/6, corresponding to T/12.'),
16:('A simple pendulum has small-amplitude displacement a and period T. What is its speed at x=a/2?',
 ['πa√3/T','πa√3/(2T)','πa/T','3π²a/T'],1,'v=ω√(a²−x²)=(2π/T)(a√3/2)=πa√3/T.'),
17:('Which acceleration law describes SHM when k, k₀, k₁ and a are positive?',
 ['Acceleration=kx','Acceleration=−k₀x+k₁x²','Acceleration=−k(x+a)','Acceleration=k(x+a)'],3,'a=−k(x+a) is restoring relative to equilibrium x=−a, giving a linear harmonic equation.'),
18:('Which of the following represent SHM: (A) y=sinωt−cosωt; (B) y=sin³ωt; (C) y=5cos(3π/4−3ωt); (D) y=1+ωt+ω²t²?',
 ['Only A','Only D does not represent SHM','Only A and C','Only A and B'],3,'A combines equal-frequency sinusoids into one; C is one sinusoid. B contains ω and 3ω harmonics; D is a polynomial.'),
19:('Two equal-amplitude, equal-frequency SHM particles pass each other at displacement A/2 while moving in opposite directions. What is their phase difference?',
 ['π/6','0','2π/3','π'],3,'At x=A/2 the two phases can be π/6 and 5π/6, yielding opposite velocities and separation 2π/3.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==19
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==314 and idx['chapterCounts']['Physics|Oscillations']==8
 assert set(CODES)==set(range(10,20))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[15].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-shm-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig('q11-mean-point')] if n==11 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex3','sourcePdf':PDF,'sourcePage':16 if n<=18 else 17,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.{16 if n<=18 else 17} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16 if n<=18 else 17,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE III PDF PP.16–17 Q10–19; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16,17],
  'printed_key_pdf_page':17,'questions':review,'held_source_questions':{str(n):{'pdf_page':16 if n<=18 else 17,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise III pp.16–17: ten cards; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
