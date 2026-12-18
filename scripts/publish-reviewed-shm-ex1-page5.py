#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.5 Q37–51; retain source six-graph legend and independently check energy curves."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page5-source-review.json';MANIFEST='pdf-shm-ex1-page5-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z04.json'}
CODES=dict(zip(range(37,52),'SH0038 SH0040 SH0041 SH0042 SH0043 SH0044 SH0045 SH0046 SH0047 SH0048 SH0049 SH0050 SH0051 SH0052 SH0053'.split()))
FIGURES={'q45-51-graph-legend':((338,234,532,330),'7bb57a7495928ef9e61bcae51475ae93ca11e9ec85c20c9f9da249bececa1db8')}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={}
CARDS={
37:('For x=5cos(2πt+π), at t=1.5 s what are displacement, speed and acceleration, respectively?',
 ['0, −10π, +20π²','5, 0, −20π²','2.5, +20π, 0','−5, +5π, −10π²'],2,'At t=1.5, phase=4π. Thus x=5, v=−10πsin4π=0 and a=−(2π)²x=−20π².'),
38:('What is the maximum speed for y=3sin(100t+π/6)?',
 ['300','3π/6','100','π/6'],1,'Maximum speed is amplitude times angular frequency: 3×100=300.'),
39:('An SHM particle has amplitude 7 mm and maximum speed 4.4 m/s. What is its approximate period?',
 ['100 s','0.01 s','10 s','0.1 s'],2,'T=2πA/vmax=2π(0.007)/4.4≈0.01 s.'),
40:('What is the average velocity of an SHM particle over one complete period?',
 ['Zero','Aω/2','Aω/(2π)','2Aω/π'],1,'The displacement over a complete cycle is zero, hence average velocity is zero.'),
41:('For an SHM particle with amplitude A and period T, how long does it take to travel from an extreme to displacement A/2?',
 ['T/6','T/12','T/3','T/4'],1,'From the positive extreme x=Acosωt, first reach x=A/2 at phase π/3, giving time T/6.'),
42:('What is the net work done on a simple pendulum in one complete oscillation?',
 ['(1/2)kx²','(1/2)kA²','kA²','Zero'],4,'After a complete cycle kinetic energy returns to its initial value; net work is zero.'),
43:('Which SHM quantity has a constant ratio with acceleration?',
 ['Time','Displacement','Velocity','Mass'],2,'Acceleration is directly proportional to negative displacement, a=−ω²x; the ratio is constant.'),
44:('An oscillator has displacement y=2cos(πt+π/6). What is its period?',
 ['2 s','4 s','1 s','0.5 s'],1,'The angular frequency is π rad/s; T=2π/π=2 s.'),
45:('For displacement x=a sinωt, which labelled source graph shows displacement versus time?',
 ['A','B','C','D'],1,'Graph A starts at zero with positive slope, matching sine displacement.'),
46:('For the preceding displacement x=a sinωt, which labelled source graph shows velocity versus time?',
 ['A','B','C','D'],2,'Velocity aωcosωt is positive and maximal at t=0; this is graph B.'),
47:('For displacement x=a sinωt, which labelled source graph shows kinetic energy versus time?',
 ['A','B','E','F'],4,'Kinetic energy is proportional to cos²ωt: nonnegative, at a maximum at t=0. Source graph F matches.'),
48:('For displacement x=a sinωt, which labelled source graph shows potential energy versus time?',
 ['A','B','E','F'],3,'Potential energy is proportional to sin²ωt: nonnegative and zero at t=0. Source graph E matches.'),
49:('For displacement x=a sinωt, which labelled source graph shows acceleration versus time?',
 ['A','B','C','D'],3,'Acceleration −aω²sinωt starts at zero and initially decreases, matching graph C.'),
50:('For displacement x=a cosωt, which labelled source graph shows displacement versus time?',
 ['A','B','C','D'],2,'Graph B begins at a positive maximum, as cosωt does.'),
51:('For displacement x=a cosωt, which labelled source graph shows velocity versus time?',
 ['A','B','C','D'],3,'Velocity −aωsinωt starts at zero and initially becomes negative, matching C.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==321 and idx['chapterCounts']['Physics|Oscillations']==74
 assert set(CODES)==set(range(37,52))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[4].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q45-51-graph-legend')] if n>=45 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':5,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.5 Q37–51; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED SHM Exercise I p.5: fifteen cards, source six-graph legend; production unverified')
if __name__=='__main__':main()
