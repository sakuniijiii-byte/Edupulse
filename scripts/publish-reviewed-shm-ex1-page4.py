#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.4 Q27–36, preserving four ordered a–x choices and source velocity graph."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page4-source-review.json';MANIFEST='pdf-shm-ex1-page4-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z03.json'}
CODES=dict(zip(range(27,37),'SH0027 SH0028 SH0029 SH0030 SH0031 SH0032 SH0034 SH0035 SH0036 SH0037'.split()))
FIGURES={
 'q29-opt1':((76,399,168,467),'cddaaa2d733be07c8ae26fc8388e8acf2fd11c067618a7917172751b2d8a2e99'),
 'q29-opt2':((188,399,277,467),'d6b7c2c689853ca4350c7c5d7811ad642b47652e7c5edeada7fd350649c9fffc'),
 'q29-opt3':((76,468,168,528),'95efbf0973e01e9fd22a7e21ab928fddf4f3a43e6ed8abdd04887b130457da61'),
 'q29-opt4':((188,468,277,528),'fc4a3c1d300e2775565ef8578efb5842296761f1a18635db4c1e0f9c1d448465'),
 'q32-velocity':((343,117,535,208),'6dd7be3d4e3f9fa46c45e167361f4e5b47890729e3612cfee688ae28eaf25185')}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={}
CARDS={
27:('An SHM particle oscillates along a line 4 cm long with speed 12 cm/s at the mean. What is its frequency in hertz?',
 ['2π/3','3/(2π)','π/3','3/π'],4,'The 4 cm line is peak-to-peak: A=2 cm. Thus ω=vmax/A=12/2=6 rad/s and f=ω/(2π)=3/π Hz.'),
28:('Which statement is incorrect about an object executing SHM?',
 ['Acceleration magnitude is greatest at the extremes','The net work over a full oscillation is zero','Energy alternates between kinetic and potential forms','Velocity at the mean position is zero'],4,'Speed is maximum, not zero, at the mean position.'),
29:('Which of the four source acceleration–displacement graphs describes SHM?',
 ['Source graph (1): straight line with negative slope','Source graph (2): straight line with positive slope','Source graph (3): upward curve','Source graph (4): upper semicircle'],1,'For SHM, acceleration is proportional to negative displacement: a=−ω²x, a straight line through the origin with negative slope.'),
30:('An SHM oscillator has period 0.05 s and amplitude 40 cm. What is its maximum speed?',
 ['16π m/s','2π m/s','3.1 m/s','4π m/s'],1,'vmax=2πA/T=2π(0.4)/0.05=16π m/s.'),
31:('A 5 g body in SHM has amplitude 10 cm and maximum speed 100 cm/s. How far from the mean is its speed 50 cm/s?',
 ['5 cm','5√2 cm','5√3 cm','10√2 cm'],3,'v/vmax=1/2=√(1−x²/A²), giving |x|=A√3/2=5√3 cm.'),
32:('From the source velocity–time graph of a harmonic oscillator, what is its frequency?',
 ['25 Hz','50 Hz','12.25 Hz','33.3 Hz'],1,'The graph repeats its positive maximum at 0.04 s, so T=0.04 s and f=25 Hz.'),
33:('If the amplitude of a given SHM oscillator doubles while its angular frequency stays fixed, which quantity doubles?',
 ['Frequency','Time period','Energy','Maximum velocity'],4,'vmax=ωA doubles. Energy scales as A², while frequency and period stay fixed.'),
34:('Which statement about speed v and acceleration a in SHM is true?',
 ['Acceleration can be zero for any speed','Acceleration is zero whenever speed is zero','Acceleration is zero when speed is maximum','Acceleration is maximum when speed is maximum'],3,'At equilibrium, speed is maximum and restoring acceleration is zero.'),
35:('Which statement is not correct for ideal SHM?',
 ['Total mechanical energy stays constant','The restoring force points toward a fixed equilibrium','The restoring force is greatest in magnitude at the extremes','Acceleration is greatest in magnitude at equilibrium'],4,'At equilibrium x=0, acceleration is zero; its magnitude is largest at turning points.'),
36:('Where is SHM speed greatest?',
 ['At an extreme position','At half the amplitude','At the central position','At displacement A/√2'],3,'All oscillation energy is kinetic at the central equilibrium position, so speed is largest there.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==320 and idx['chapterCounts']['Physics|Oscillations']==64
 assert set(CODES)==set(range(27,37))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q32-velocity')] if n==32 else []
  optfigs=[[fig(f'q29-opt{i}')] for i in range(1,5)] if n==29 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':4,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.4 Q27–36; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED SHM Exercise I p.4: ten cards, four ordered acceleration choices and source velocity graph; production unverified')
if __name__=='__main__':main()
