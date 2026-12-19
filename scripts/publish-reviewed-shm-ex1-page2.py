#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.2 Q1–12, holding phase-convention disputes."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page2-source-review.json';MANIFEST='pdf-shm-ex1-page2-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z01.json'}
CODES={n:f'SH{n:04}' for n in range(1,13)}
FIGURES={}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={6:'The stem asks for the phase at maximum displacement without defining the displacement phase convention or positive versus negative maximum. The printed key π/2 assumes x=A sinφ and the positive turning point; with x=A cosφ it is zero.',
 10:'The stem says only “phase is π/2” without specifying whether SHM displacement is written as A sinφ or A cosφ. The keyed maximum displacement (choice 4) assumes the sine convention; the cosine convention gives zero displacement.'}
CARDS={
1:('An SHM particle has mass m, amplitude a and frequency n. What is its force constant?',
 ['mn²','4mn²a²','ma²','4π²mn²'],4,'k=mω² and ω=2πn, hence k=4π²mn², independent of amplitude.'),
2:('Which equation of motion describes SHM for a particle of mass m subject to restoring force −kx?',
 ['d²x/dt²=−(k/m)x','d²x/dt²=+ω²x','d²x/dt²=−ω²x²','d²x/dt²=−kmx'],1,'Newton’s law m d²x/dt²=−kx gives the first choice.'),
3:('A particle satisfies d²x/dt²+kx=0. What is its period?',
 ['2π/√k','2π/k','2πk','2π√k'],1,'Its angular frequency is √k, so T=2π/√k.'),
4:('Which listed equation does not describe simple harmonic motion?',
 ['y=a sinωt','y=b cosωt','y=a sinωt+b cosωt','y=a tanωt'],4,'A tangent is not a bounded sinusoidal oscillation; the sine/cosine combination at one frequency is SHM.'),
5:('An SHM particle has displacement y=10 sin(20t+π/3) metres. What is its period in seconds?',
 ['10/π','π/10','2π/10','10/(2π)'],2,'Angular frequency is 20 rad/s, hence T=2π/20=π/10 s.'),
7:('An SHM displacement is x=0.34cos(3000t+0.74), with t in seconds. What is the frequency?',
 ['3000','3000/(2π)','0.74/(2π)','3000/π'],2,'The coefficient of t is angular frequency 3000 rad/s; ordinary frequency is ω/(2π).'),
8:('In SHM the acceleration is:',
 ['Always directed toward equilibrium','Always directed toward one end','Continuously changing in direction','Maximum at the mean position'],1,'a=−ω²x points toward equilibrium whenever nonzero; it vanishes at the mean.'),
9:('What distance does an SHM particle travel in one full period?',
 ['Four times its amplitude','Two times its amplitude','One times its amplitude','Eight times its amplitude'],1,'It travels from one turning point to the other and back, a distance 4A.'),
11:('For an SHM particle with y=10sin(20t+π/3) metres, what is the maximum speed?',
 ['100 m/s','150 m/s','200 m/s','400 m/s'],3,'vmax=Aω=10×20=200 m/s.'),
12:('For the preceding displacement y=10sin(20t+π/3), what is the phase constant?',
 ['Zero','45°','60°','30°'],3,'The constant in the sine argument is π/3 rad=60°.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==318 and idx['chapterCounts']['Physics|Oscillations']==42
 assert set(CODES)==set(range(1,13))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Oscillations'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-shm-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.2 EXCEPT Q6/Q10 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED SHM Exercise I p.2: ten cards, Q6/Q10 held for phase ambiguity; production unverified')
if __name__=='__main__':main()
