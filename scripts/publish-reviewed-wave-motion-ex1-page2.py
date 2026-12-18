#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise II p.2 Q1–11; source-read wave concepts and propagation equations."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page2-source-review.json';MANIFEST='pdf-wave-motion-ex1-page2-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z01.json'}
CODES={n:f'WM{n:04}' for n in range(1,12)}
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
1:('Which kinds of particle motion can occur in water surface waves?',
 ['Transverse only','Longitudinal only','Both transverse and longitudinal components','Neither transverse nor longitudinal'],3,'Surface water particles can have both vertical and horizontal components, so the motion combines transverse and longitudinal features.'),
2:('Why can ordinary sound waves in air not be polarized?',
 ['Sound speed is small','Sound needs a material medium','They are longitudinal','Sound speed depends on temperature'],3,'Polarization selects an orientation of transverse oscillation; longitudinal sound in air cannot be polarized this way.'),
3:('Thunder is heard 5.5 s after lightning. Ignoring light travel time, how far away is it at sound speed 330 m/s?',
 ['3560 m','300 m','1780 m','1815 m'],4,'Distance≈vt=330×5.5=1815 m.'),
4:('In general, transverse waves can propagate in which of these kinds of media?',
 ['Only solids','Both solids and gases','Neither solids nor gases','Only gases'],2,'The unqualified question includes transverse electromagnetic waves, which travel through gases as well as solids. For transverse *elastic* waves specifically, see the next question.'),
5:('Which medium supports a transverse elastic (mechanical shear) wave?',
 ['Both solid and gas','Solid but not gas','Neither solid nor gas','None'],2,'A bulk gas has no static shear modulus, while a solid can support transverse elastic shear waves.'),
6:('A 500 Hz wave travels 600 m between X and Y in 2 s. How many wavelengths fit in XY?',
 ['1000','300','180','2000'],1,'Speed=600/2=300 m/s, wavelength=300/500=0.6 m, count=600/0.6=1000.'),
7:('At one place sound speed for a 300 Hz wave is V. What is speed for a 150 Hz sound wave there?',
 ['V','V/2','2V','4V'],1,'In the same nondispersive air, propagation speed depends on the medium, not the source frequency.'),
8:('For Y=4sin[(π/2)(8t−x/8)] with x,y in centimetres, what is the wave speed and propagation direction?',
 ['64 cm/s toward −x','32 cm/s toward −x','32 cm/s toward +x','64 cm/s toward +x'],4,'The argument is 4πt−πx/16. Constant phase has x increasing at ω/k=64 cm/s.'),
9:('For Y=4sin[π(t/5−x/9)+π/6], with x,y in cm, which statement is true?',
 ['Wavelength is 18 cm','Amplitude is 0.04 cm','Speed is 50 cm/s','Frequency is 20 Hz'],1,'Wave number k=π/9 cm⁻¹; wavelength 2π/k=18 cm.'),
10:('A wave y=0.25cos(2πt−2πx) changes to twice its amplitude and half its frequency and moves in the opposite direction at the same speed. Which equation fits?',
 ['y=0.5cos(πt−πx)','y=0.5cos(2πt+2πx)','y=0.25cos(πt+2πx)','y=0.5cos(πt+πx)'],4,'Amplitude becomes 0.5; frequency halving makes ω=π and at unchanged speed k=π. The sign switches to +kx for −x travel.'),
11:('A wave has y=3cos(x/4−10t−π/2). What is the maximum velocity magnitude of a medium particle?',
 ['30','3π/2','3/4','40'],1,'Particle velocity is ∂y/∂t; its maximum magnitude is Aω=3×10=30.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==330 and idx['chapterCounts']['Physics|Waves']==48
 assert set(CODES)==set(range(1,12))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.2 Q1–11; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.2: eleven source-reviewed cards; production unverified')
if __name__=='__main__':main()
