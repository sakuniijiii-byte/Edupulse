#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise III p.15 Q1–10; retain wave snapshot and independently check beats."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex3-page15-source-review.json';MANIFEST='pdf-wave-motion-ex3-page15-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex3z01.json'}
CODES=dict(zip(range(1,11),'WM0178 WM0179 WM0180 WM0181 WM0183 WM0184 WM0185 WM0186 WM0188 WM0189'.split()))
FIGURES={'q2-snapshot':((109,308,231,372),'cf8e0133ff549aa3f1a4877ac35fa34aff4b9a5472085f693d9a24fe231dd2b7')}
def fig(name):return f'pdf-figures/physics-wave-motion-ex3-{name}.png'
HELD={}
CARDS={
1:('Two steel wires A and B have equal-frequency transverse waves. A has twice B’s diameter and half B’s tension. What is wave speed in A divided by speed in B?',
 ['1:√2','1:2','3:2√2','1:2√2'],4,'Linear density for same steel scales with diameter squared, so μA=4μB. vA/vB=√[(TA/TB)(μB/μA)]=1/(2√2).'),
2:('A transverse sinusoidal wave travels in +x at 10 cm/s, with wavelength 0.5 m and amplitude 10 cm. In the source snapshot point P is on the descending slope at displacement +5 cm. What is its instantaneous particle velocity?',
 ['+(√3π/50) î m/s','−(√3π/50) ĵ m/s','+(√3π/50) ĵ m/s','−(√3π/50) î m/s'],3,'A wave travelling +x has ∂y/∂t=−v∂y/∂x. The snapshot slope at P is negative, so P moves upward. Magnitude ω√(A²−y²)=(2π×0.1/0.5)√(0.1²−0.05²)=√3π/50 m/s.'),
3:('Sound power rises from 20 mW to 400 mW. What is the increase in decibels?',
 ['13 dB','10 dB','20 dB','800 dB'],1,'Level change=10 log₁₀(400/20)=10 log₁₀(20)≈13 dB.'),
4:('A 256 Hz tuning fork beats 4/s with fork B. After applying wax to B the beats rise to 6/s. What original frequency can B have?',
 ['252 Hz','260 Hz','Both 252 Hz and 260 Hz','264 Hz'],3,'B can initially be 252 or 260 Hz. Wax lowers its frequency; in either case it can reach 250 Hz, producing 6 beats/s with 256 Hz.'),
5:('There are 56 tuning forks in an arithmetic frequency sequence differing by 4 Hz. The last has three times the frequency of the first. What is the first frequency?',
 ['110 Hz','60 Hz','56 Hz','65 Hz'],1,'There are 55 four-hertz steps: 3f=f+220, giving f=110 Hz.'),
6:('Two sonometer wires have tensions 8:1, lengths 36:35, diameters 4:1 and material densities 1:2. If the higher frequency is 360 Hz, what beat rate do they make?',
 ['8 Hz','5 Hz','10 Hz','6 Hz'],3,'Their linear density ratio is (1/2)×4²=8, cancelling the tension ratio. Frequencies vary as inverse lengths: fA/fB=35/36. Higher 360 Hz implies lower 350 Hz; beats=10/s.'),
7:('A 170 Hz sound source near a wall creates standing-wave intensity minima as a person walks toward the wall. With sound speed 340 m/s, what separates adjacent minima?',
 ['0.5 m','1.5 m','1 m','2 m'],3,'Wavelength is 340/170=2 m. Successive stationary-wave minima are half a wavelength apart, 1 m.'),
8:('An open pipe is closed at one end. The second overtone of the closed pipe is 100 Hz above the first overtone of the original open pipe. What was its open-pipe fundamental?',
 ['100 Hz','300 Hz','150 Hz','200 Hz'],4,'Closed-pipe second overtone=5fo/2; original open first overtone=2fo. Their difference fo/2=100 Hz, giving fo=200 Hz.'),
9:('A swimmer’s sound makes 5 beats/s with the fundamental of a 20 cm closed air pipe. Sound speeds are 1500 m/s in water and 360 m/s in air. What wavelength can the swimmer’s sound have in water?',
 ['3.3 m or 3.37 m','4.4 m or 4.47 m','2.5 m or 2.7 m','1 m or 1.7 m'],1,'Pipe fundamental=360/(4×0.2)=450 Hz. Sound can be 445 or 455 Hz; corresponding water wavelengths are 1500/f≈3.37 or 3.30 m.'),
10:('A 120 cm tube is filled from the bottom with water and driven by a 330 Hz fork (sound speed 330 m/s). What minimum water-column height gives air-column resonance?',
 ['45 cm','60 cm','25 cm','20 cm'],1,'Air wavelength is 1 m; resonant closed-air lengths below 1.2 m are 0.25 and 0.75 m. Least water height is 1.2−0.75=0.45 m.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==28
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==326 and idx['chapterCounts']['Physics|Waves']==0
 assert set(CODES)==set(range(1,11))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[14].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Waves'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-motion-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig('q2-snapshot')] if n==2 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex3','sourcePdf':PDF,'sourcePage':15,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.15 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE III PDF P.15 Q1–10; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],
  'printed_key_pdf_page':17,'questions':review,'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-wave-motion','sourceLabel':'ALLEN PDF · Wave Motion (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Motion Exercise III p.15: ten cards, source wave snapshot; production unverified')
if __name__=='__main__':main()
