#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise III p.23 Q10–17; batteries, bulb ratings and three original circuit diagrams."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex3-page23-source-review.json';MANIFEST='pdf-current-electricity-ex3-page23-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex3z02.json'}
CODES=dict(zip(range(10,18),'CE0199 CE0200 CE0202 CE0204 CE0205 CE0208 CE0209 CE0212'.split()))
FIGURES={'q12-three-bulbs':((118,465,257,552),'b1ffd9c6459add5065b5ee3cd7e45458e42cabeb79c571a53d3bf8a304331b29'),
 'q13-meter-branch':((189,677,277,743),'848e5280e5314a795b5b970a7afa6b43edb476cc46a8fbce10c25c276af6a865'),
 'q14-three-cells':((361,114,487,188),'1e5179a724e19e39177b943905dd8c049aa80c801b7b0f9abd363ddfed22078f')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex3-{name}.png'
HELD={}
CARDS={
10:('n identical cells, each emf ε and internal resistance r, form a closed series loop with one cell A reversed. What is the terminal potential difference across each other cell?',
 ['2ε/n','(n−1)ε/n','(n−2)ε/n','2nε/(n−2)'],1,'The loop current is (n−2)ε/(nr). For a nonreversed discharging cell, V=ε−Ir=ε−(n−2)ε/n=2ε/n.'),
11:('In the same n-cell closed series loop with one reversed cell A (each emf ε and resistance r), what is the magnitude of terminal potential difference across A?',
 ['2ε/n','ε(1−1/n)','2ε(1−1/n)','ε(n−2)/n'],3,'The reversed cell is charged by current I=(n−2)ε/(nr), so its terminal voltage is ε+Ir=2ε(1−1/n).'),
12:('A 100 W bulb B₁ and 60 W bulb B₂ are in series across 220 V; another 60 W bulb B₃ is connected in parallel across the same 220 V, as pictured. Which ordering of their actual powers P₁,P₂,P₃ holds?',
 ['P₁>P₂=P₃','P₁>P₂>P₃','P₁<P₂=P₃','P₁<P₂<P₃'],4,'From 220 V ratings, R₁=220²/100<R₂=R₃=220²/60. B₁ and B₂ carry equal series current, so P₁<P₂. B₃ alone has full rated 220 V, so P₃=60 W>P₂.'),
13:('In the pictured circuit, a voltmeter across resistor R reads 20 V while the ammeter before the voltmeter branch reads 4 A. How does R compare with 5 Ω?',
 ['equal to 5 Ω','more than 5 Ω','less than 5 Ω','depends on wire material'],2,'The ammeter measures total current including the nonideal voltmeter’s branch. Resistor current is below 4 A, so R=20/I_R>5 Ω.'),
14:('In the source parallel three-cell circuit, E₁=E₂=E₃=2 V and R₁=R₂=4 Ω. The E₂ cell has polarity opposite to the outer cells. What is current through E₂ between A and B?',
 ['zero','2 A from A to B','2 A from B to A','none of these'],2,'E₂ fixes V_B−V_A=2 V. Each outer branch has 4 V across its 4 Ω resistor and carries 1 A from B to A; by Kirchhoff’s law the central branch carries 2 A from A to B.'),
15:('A cell gives open-circuit terminal voltage 2.2 V and terminal voltage 1.8 V with an external load R=5 Ω. What is its internal resistance?',
 ['10/9 Ω','9/10 Ω','11/9 Ω','5/9 Ω'],1,'ε=2.2 V and I=1.8/5=0.36 A. Internal drop is 0.4 V, so r=0.4/0.36=10/9 Ω.'),
16:('n identical cells, each emf E and internal resistance r, give the same load current through R whether all n cells are connected in series or all in parallel. What is r?',
 ['nR','R','R/n','n²R'],2,'Iseries=nE/(R+nr), Iparallel=E/(R+r/n). Equality for n>1 gives (n−1)R=(n−1)r, so r=R.'),
17:('A voltmeter alone across a cell reads 5 V; an ammeter alone across its terminals reads 10 A. After removing both, what current flows through a 2 Ω load?',
 ['7.5 A','5.0 A','2.5 A','2.0 A'],4,'Treat ideal voltmeter as open and ammeter as short: ε=5 V and short-circuit current ε/r=10 A give r=0.5 Ω. With R=2 Ω, I=5/(2+0.5)=2 A.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==32
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==370 and idx['chapterCounts']['Physics|Current Electricity']==9
 assert set(CODES)==set(range(10,18))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[22].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-current-electricity-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig({12:'q12-three-bulbs',13:'q13-meter-branch',14:'q14-three-cells'}[n])] if n in (12,13,14) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex3','sourcePdf':PDF,'sourcePage':23,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.23 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':23,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE III PDF P.23 Q10–17; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[23],
  'printed_key_pdf_page':26,'questions':review,'held_source_questions':{str(n):{'pdf_page':23,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise III p.23: eight cards, three source schematics; production unverified')
if __name__=='__main__':main()
