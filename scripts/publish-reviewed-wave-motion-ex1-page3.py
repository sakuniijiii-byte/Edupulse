#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise II p.3 Q12–21; hold unspecified dispersion curve."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page3-source-review.json';MANIFEST='pdf-wave-motion-ex1-page3-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z02.json'}
CODES=dict(zip(range(12,22),'WM0012 WM0014 WM0015 WM0016 WM0017 WM0018 WM0019 WM0020 WM0021 WM0022'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={17:'The four printed ω-versus-wave-number graphs include the keyed straight line (2), but the stem does not specify a nondispersive medium or a constant wave velocity. Dispersive waves can have nonlinear ω(k); no universal angular-frequency/wave-number graph is determined by the unqualified question.'}
CARDS={
12:('For y=4+2sin(6t−3x), what is the amplitude of the oscillatory wave?',
 ['6 units','4 units','2 units','1/2 unit speed'],3,'The constant 4 shifts equilibrium; the sine coefficient 2 is the amplitude.'),
13:('What is transported along the propagation direction of a longitudinal wave in a material medium?',
 ['Energy, momentum and mass','Energy only','Energy and mass','Energy and linear momentum'],4,'An ordinary traveling wave transports energy and momentum without net transport of medium mass.'),
14:('What are waves called when medium particles vibrate perpendicular to the direction of propagation?',
 ['Transverse','Propagated','Longitudinal','Stationary'],1,'Perpendicular particle motion defines a transverse wave.'),
15:('If y₁=a sinωt and y₂=a cosωt, what is the phase of the first wave relative to the second?',
 ['Leads by π','Lags by π','Leads by π/2','Lags by π/2'],4,'cosωt=sin(ωt+π/2); the first wave lags the second by π/2.'),
16:('Consecutive wave crests on a string are 5 m apart. If two full waves pass a point per second, what is wave speed?',
 ['2.5 m/s','5 m/s','10 m/s','15 m/s'],3,'Wavelength is 5 m and frequency 2 Hz, so v=fλ=10 m/s.'),
18:('What kinds of motion are present in surface waves made by a motorboat on water?',
 ['Transverse only','Longitudinal only','Both longitudinal and transverse','Stationary'],3,'Water surface particles have both horizontal and vertical displacement components.'),
19:('A string wave has speed 10 m/s and frequency 100 Hz. What phase difference in radians separates points 2.5 cm apart?',
 ['π/2','π/8','3π/2','2π'],1,'λ=v/f=0.10 m and phase difference=2π(0.025/0.10)=π/2.'),
20:('A 0.1 kg, 2.5 m uniform rope hangs from a ceiling. What are transverse-wave speeds at its top and 0.5 m above its lower end, respectively (g≈10 m/s²)?',
 ['5 m/s and 2.24 m/s','10 m/s and 3.23 m/s','7.5 m/s and 1.2 m/s','2.25 m/s and 5 m/s'],1,'μ=0.1/2.5=0.04 kg/m. Top tension=1 N gives v=5 m/s; lower tension=(0.04×0.5×10)=0.2 N gives v=√5≈2.24 m/s.'),
21:('A wave on a string of linear density 0.04 kg/m has period 0.04 s and wavelength 0.50 m. What is string tension?',
 ['6.25 N','4.0 N','12.5 N','0.5 N'],1,'Wave speed λ/T=0.5/0.04=12.5 m/s. Tension μv²=0.04×12.5²=6.25 N.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==331 and idx['chapterCounts']['Physics|Waves']==59
 assert set(CODES)==set(range(12,22))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Waves'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-motion-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':3,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.3 Q12–21 EXCEPT Q17 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-wave-motion','sourceLabel':'ALLEN PDF · Wave Motion (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.3: nine cards, Q17 held for unspecified dispersion; production unverified')
if __name__=='__main__':main()
