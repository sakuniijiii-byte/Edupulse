#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise II p.20 Q37–43; reviewed infinite ladder and cell polarities."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page20-source-review.json';MANIFEST='pdf-current-electricity-ex2-page20-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z06.json'}
CODES=dict(zip(range(37,44),'CE0272 CE0274 CE0275 CE0276 CE0277 CE0279 CE0280'.split()))
FIGURES={'q37-ohmic-graphs':((77,128,282,278),'e41a2db9a3cf43702a07e25f880d234ea283c69f5568ad170ee29892e64fa7cd'),
'q38-meter-bridge':((64,385,267,506),'1d810c674e4dab95f66e25390c2131e84fe4609214c12fa7f8aba75b971aeac0'),
'q40-infinite-ladder':((300,95,549,190),'afeb79554207bb07b1fed06c79793a4d8f94e0daeb49b9a4cd17f80564751e38'),
'q42-opposing-emfs':((325,361,527,472),'289d35e4dbc12577d12445342f63b0aaba8b246145a72963f721a7aa12724e5a'),
'q43-null-galvanometer':((319,613,518,719),'4e7d4eaf16b18964605e68b134552a2f0a50e0face40560b0258a596a097e69e')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={}
CARDS={
37:('Which pictured I-versus-V plot represents current flowing through a conductor obeying Ohm’s law?',
 ['graph (1): falling line','graph (2): horizontal line','graph (3): vertical line','graph (4): rising straight line through origin'],4,'At fixed temperature, I=V/R, hence a positive-slope line through the origin: graph (4).'),
38:('In the pictured metre bridge, the null point for left gap X and right gap Y is initially 30 cm from A. Adding 16 Ω in parallel with Y moves the null point to 50 cm. Find Y.',
 ['40/3 Ω','64/3 Ω','48/3 Ω','112/3 Ω'],2,'First X/Y=30/70=3/7. With the new 50 cm balance, X=Y∥16=16Y/(Y+16). Thus 3Y/7=16Y/(Y+16), giving Y=64/3 Ω.'),
39:('A cell of emf 4 V and internal resistance 0.5 Ω is connected to an external resistance of 7.5 Ω. What is its terminal potential difference?',
 ['3.75 V','4.25 V','4 V','0.375 V'],1,'Current is 4/(7.5+0.5)=0.5 A; terminal voltage is IR=0.5×7.5=3.75 V.'),
40:('Find the resistance between the two left terminals of the pictured infinite two-rail ladder. Every horizontal and vertical resistor is 1 Ω.',
 ['2 Ω','(1+√2) Ω','(1+√3) Ω','(1+√5) Ω'],3,'Let x be resistance between the rails beginning at a vertical 1 Ω rung. Its continuation is 2+x (one 1 Ω in each rail), so x=1∥(2+x)=(2+x)/(3+x). Solve x²+2x−2=0: x=√3−1. Include the first two 1 Ω rail resistors: R=2+x=1+√3 Ω.'),
41:('What is the reciprocal of electrical resistance?',
 ['reactance','mobility','conductivity','conductance'],4,'Conductance G=1/R; conductivity is the reciprocal of resistivity, not of resistance.'),
42:('In the pictured single loop, 2 Ω, 1 Ω and 7 Ω are in series. The 10 V cell is positive toward point E and the 5 V cell is positive toward E. What is the current magnitude and its direction through E?',
 ['0.5 A from A to B through E','5/9 A from A to B through E','1.5 A from B to A through E','0.2 A from B to A through E'],1,'The opposed cells give 10−5=5 V driving clockwise A→B along the upper branch. Total R=2+1+7=10 Ω, so I=0.5 A from A to B through E.'),
43:('In the pictured 10 V and 2 V circuit, an ideal galvanometer G connects the central node to the top of the 2 V cell. If G shows no deflection, what is R below the central node?',
 ['50 Ω','100 Ω','400 Ω','200 Ω'],2,'With no galvanometer current the central node must be 2 V above the common bottom node. The 10 V source divides across 400 Ω and R, so 10R/(400+R)=2; R=100 Ω.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==379 and idx['chapterCounts']['Physics|Current Electricity']==65
 assert set(CODES)==set(range(37,44))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[19].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig({37:'q37-ohmic-graphs',38:'q38-meter-bridge',40:'q40-infinite-ladder',42:'q42-opposing-emfs',43:'q43-null-galvanometer'}[n])] if n in (37,38,40,42,43) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':20,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.20 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':20,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.20 Q37–43; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[20],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':20,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.20: seven cards, five source diagrams; production unverified')
if __name__=='__main__':main()
