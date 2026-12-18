#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise III pp.16–17 Q11–28; hold double-key Q12 and contradictory earthquake distance."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex3-pages16-17-source-review.json';MANIFEST='pdf-wave-motion-ex3-pages16-17-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex3z02.json'}
CODES=dict(zip(range(11,29),'WM0190 WM0192 WM0193 WM0194 WM0204 WM0206 WM0208 WM0210 WM0133 WM0138 WM0140 WM0141 WM0142 WM0143 WM0145 WM0148 WM0149 WM0150'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex3-{name}.png'
HELD={
12:'The printed grid gives both choices (2,3). Six loops along 150 cm mean node spacing 150/6=25 cm (choice 3), but the stated 400 g/150 cm and 150 N give v=√(T/μ)≈23.7 m/s and f=v/(2×25 cm)≈47.4 Hz, not choice 2 (1.5 kHz). A multiple-answer key with a scientifically false entry is not released.',
}
CARDS={
11:('Between two cliffs a man hears echoes 2 s and 3 s after the sound. If sound speed is 330 m/s, how far apart are the cliffs?',
 ['1650 m','990 m','825 m','660 m'],3,'Distances to the cliffs are 330×2/2=330 m and 330×3/2=495 m, totaling 825 m.'),
13:('The incident wave y=0.02sin[8π(t−x/20)] reflects at x=0 from a rarer medium. Its reflected amplitude is 75% of the incident amplitude. Which equation is the reflected wave?',
 ['y=0.02sin[8π(t−x/20)]','y=0.02sin[8π(t+x/20)]','y=+0.015sin[8π(t+x/20)]','y=−0.015sin[8π(t+x/20)]'],3,'Reflection from a lower-impedance/rarer medium has no phase inversion. The wave travels in −x and amplitude becomes 0.75×0.02=0.015.'),
14:('A sonometer wire with tension supplied by a 9 kg mass has five standing-wave antinodes at fixed length and driving frequency. What is √M if the suspended mass M instead yields three antinodes?',
 ['5','10','25','None'],1,'At fixed frequency, wave speed is proportional to 1/n, so tension ∝1/n². M/9=(5/3)²; M=25 kg and √M=5.'),
15:('A tuning fork makes four beats with a sonometer wire at both 95 cm and 100 cm length. What is the fork frequency?',
 ['152 Hz','156 Hz','160 Hz','164 Hz'],2,'Wire frequency scales inversely with length. The frequencies straddle fork frequency by ±4 Hz, so f95−f100=8 Hz and f95/f100=100/95. Thus f100=152, f95=160 and fork=156 Hz.'),
16:('A tuning fork makes four beats with a sonometer wire at 50 cm and again when its length is shortened by 1 cm. What is the fork frequency?',
 ['396 Hz','400 Hz','404 Hz','384 Hz'],1,'The wire frequencies differ by 8 Hz around the fork. Since f49/f50=50/49, f50=392, f49=400 and fork=396 Hz.'),
17:('A resonance tube has first and second resonances at 16 cm and 49 cm. If sound speed is 330 m/s, what is fork frequency?',
 ['500 Hz','300 Hz','330 Hz','165 Hz'],1,'Consecutive closed-tube resonances differ by λ/2=33 cm, giving λ=66 cm and f=330/0.66=500 Hz.'),
19:('Which statement about light and sound waves in air is correct?',
 ['Both are transverse','Sound is longitudinal while light is transverse','Both are longitudinal','Both can travel in a vacuum'],2,'Sound propagates through air as a longitudinal pressure wave; light is a transverse electromagnetic wave.'),
20:('A transverse wave has amplitude 2 cm, travels in +x at 128 m/s and spans five wavelengths in 4 m of string. Which is its equation in SI units?',
 ['y=0.02sin(7.85x−1005t)','y=0.02sin(7.85x+1005t)','y=0.02sin(15.7x−2010t)','y=0.02sin(15.7x+2010t)'],1,'λ=4/5=0.8 m, k=2π/λ≈7.85 rad/m, ω=kv≈1005 rad/s. A +x wave uses kx−ωt.'),
21:('A 512 Hz fork beats four times per second with a piano string. Slightly increasing the string tension reduces the beat rate to two. What was its initial frequency?',
 ['508 Hz','510 Hz','514 Hz','516 Hz'],1,'It initially lay below 512 Hz, at 508 Hz; raising tension raises frequency toward 510 Hz, reducing beats from 4 to 2.'),
22:('What is the phase difference between y₁=a sin(ωt+kx+0.57) and y₂=a cos(ωt+kx)?',
 ['1.0 rad','1.25 rad','1.57 rad','0.57 rad'],1,'cosθ=sin(θ+π/2). Phase difference π/2−0.57≈1.00 rad.'),
23:('Sound travels at 350 m/s in warm air and 3500 m/s in brass. On entering brass from air, how does its wavelength change?',
 ['Decreases tenfold','Increases twentyfold','Increases tenfold','Decreases twentyfold'],3,'Frequency remains unchanged at the boundary and wavelength λ=v/f increases by the tenfold speed ratio.'),
24:('Two identical tensioned wires both have fundamental frequency 600 Hz. Approximately what fractional tension increase in one creates six beats per second?',
 ['0.01','0.02','0.03','0.04'],2,'Frequency rises to 606 Hz, so Tnew/T=(606/600)²≈1.0201: a 0.02 increase.'),
25:('Nearby progressive sound waves are y₁=4sin(600πt), y₂=5sin(608πt). What beat rate and maximum-to-minimum intensity ratio are heard?',
 ['8 beats/s, 81:1','4 beats/s, 81:1','4 beats/s, 25:16','8 beats/s, 25:16'],2,'Frequencies are 300 and 304 Hz, producing four beats/s. Intensities scale as squared sum/difference of amplitudes: 9²/1²=81.'),
26:('Which equation describes a wave of displacement amplitude 1 m, wavelength 2π m and frequency 1/π Hz traveling in +x?',
 ['y=sin(2πx+2πt)','y=sin(x−2t)','y=sin(2πx−2πt)','y=sin(10πx−20πt)'],2,'k=2π/λ=1 rad/m and ω=2πf=2 rad/s; +x propagation uses sin(kx−ωt).'),
27:('An unknown fork makes four beats/s with 250 Hz. Its second harmonic makes five beats/s with 513 Hz. What is its frequency?',
 ['260 Hz','254 Hz','246 Hz','240 Hz'],2,'Candidate frequencies are 246 or 254 Hz. Their second harmonics are 492 and 508 Hz; only 508 beats at five with 513, so f=254 Hz.'),
18:('An earthquake P wave travels at 8.0 km/s and S wave at 4.5 km/s. P arrives 4.0 minutes before S. Roughly how far away is the epicenter?',
 ['25 km','250 km','2500 km','5000 km'],3,'The delay is 240 s. Distance d=240/(1/4.5−1/8)≈2469 km, approximately 2500 km.'),
28:('Which statement is NOT true for an open–open pipe?',
 ['Pressure variation is maximum at both open ends','Each open end is a displacement antinode','Odd harmonics can be produced','All integer harmonics can be produced'],1,'Open ends are pressure nodes and displacement antinodes; an open–open pipe supports all integer harmonics.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==28
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==327 and idx['chapterCounts']['Physics|Waves']==10
 assert set(CODES)==set(range(11,29))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Waves'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-motion-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex3','sourcePdf':PDF,'sourcePage':16 if n<=20 else 17,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.{16 if n<=20 else 17} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16 if n<=20 else 17,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE III PDF PP.16–17 Q11–28 EXCEPT Q12 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16,17],
  'printed_key_pdf_page':17,'questions':review,'held_source_questions':{str(n):{'pdf_page':16 if n<=20 else 17,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Wave Motion Exercise III pp.16–17: seventeen cards, double-key Q12 held; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
