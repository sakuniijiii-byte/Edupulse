#!/usr/bin/env python3
"""Review rendered SHM Exercise II p.12 Q8–16, preserving source circular phase figure."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex2-page12-source-review.json';MANIFEST='pdf-shm-ex2-page12-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex2z02.json'}
CODES=dict(zip(range(8,17),'SH0140 SH0171 SH0172 SH0173 SH0174 SH0175 SH0176 SH0177 SH0178'.split()))
FIGURES={'q11-circle':((118,530,232,621),'a299223c416212bd911ca31f07d1e1f767a7cafb46b3d4d654b8b853b5e14ffa')}
def fig(name):return f'pdf-figures/physics-shm-ex2-{name}.png'
HELD={}
CARDS={
8:('A pendulum bob has SHM acceleration magnitude 20 m/s² at a displacement 5 m from the mean. What is its period?',
 ['2π s','π s','2 s','1 s'],2,'ω²=a/x=20/5=4 s⁻², so T=2π/ω=π s.'),
9:('An oscillator has y=A₀+A sinωt+B cosωt. What is its oscillation amplitude?',
 ['A₀+√(A²+B²)','√(A²+B²)','√(A₀²+(A+B)²)','A+B'],2,'The constant A₀ shifts the mean. Combining equal-frequency sin and cos terms gives amplitude √(A²+B²).'),
10:('What is the average velocity of an SHM particle over one complete vibration?',
 ['Aω/2','Aω','Aω²/2','Zero'],4,'It returns to its initial position after a period; net displacement and hence average velocity are zero.'),
11:('A radius vector of length 3 m starts at the top of a circle, revolving with period 4 s as shown. What is its y-projection as a function of t?',
 ['y=−3cos(2πt) m','y=4sin(πt/2) m','y=3cos(3πt/2) m','y=3cos(πt/2) m'],4,'At t=0 projection is +3 m. Angular speed is 2π/T=π/2 rad/s, so y=3cos(πt/2) m.'),
12:('What distance does an SHM particle of amplitude A travel in one full period?',
 ['Zero','A','2A','4A'],4,'In one cycle it moves between both turning points and back, travelling total distance 4A.'),
13:('On Earth a falling mass takes t=2T, where T is the time period of a pendulum. On a planet with half Earth’s mass and the same radius, what is the relation between new fall time t′ and pendulum period T′?',
 ['t′=√2 T′','t′>2T′','t′<2T′','t′=2T′'],4,'Both free-fall time for fixed height and pendulum period for fixed length scale as 1/√g, so their ratio remains t′/T′=2.'),
14:('What is the phase difference between displacement and acceleration in SHM?',
 ['Zero','π rad','3π/2 rad','π/2 rad'],2,'Restoring acceleration is a=−ω²x, in antiphase with displacement.'),
15:('Which function represents periodic motion?',
 ['e^(ωt)','logₑ(ωt)','sinωt+cosωt','e^(−ωt)'],3,'The sum of equal-frequency sine and cosine is periodic; the other listed functions are nonperiodic.'),
16:('An SHM body oscillates at frequency n. At what frequency does its potential energy oscillate?',
 ['n','2n','3n','4n'],2,'Potential energy ∝x²∝cos²(2πnt+φ), which has twice the displacement frequency.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==316 and idx['chapterCounts']['Physics|Oscillations']==25
 assert set(CODES)==set(range(8,17))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[11].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-shm-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q11-circle')] if n==11 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex2','sourcePdf':PDF,'sourcePage':12,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE II PDF P.12 Q8–16; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise II p.12: nine cards and source circular projection; production unverified')
if __name__=='__main__':main()
