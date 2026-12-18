#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise II p.19 Q30–36; reviewed network and internal resistance."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page19-source-review.json';MANIFEST='pdf-current-electricity-ex2-page19-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z05.json'}
CODES=dict(zip(range(30,37),'CE0265 CE0266 CE0267 CE0268 CE0269 CE0270 CE0271'.split()))
FIGURES={'q30-circular-network':((93,107,244,304),'55c94fab66c7edae291a7332e0ae7925fd59dd7cd57edc1691a7a54346b9a13c'),
'q35-wheatstone-bridge':((350,270,489,397),'289c0d435a806352984f61ee2fae5032ad38fdc65f674ee0d29ca3cb2f0a30eb'),
'q36-series-parallel-network':((320,569,544,702),'9b8954e77f2b9b8bdb0274c93ec26a080d8cd837b90f88e32901a4c2a3c54bed')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={}
CARDS={
30:('What does the ideal ammeter read for the pictured 21 V resistor network? The diagram shows 3 Ω and 6 Ω on the left, 9 Ω and 18 Ω across the top, 12 Ω and 6 Ω on the right, 4 Ω and 12 Ω across the bottom, and a diagonal 10 Ω resistor.',
 ['5 A','8 A','9 A','10 A'],4,'Reduce the left, top, right, bottom parallels to 2, 6, 4, 3 Ω. Between upper-left and lower-right nodes, 10 Ω is parallel to the top-plus-right 6+4=10 Ω, giving 5 Ω. From lower-left to lower-right, the 3 Ω bottom is parallel to 2+5=7 Ω, giving 21/10 Ω. I=21/(21/10)=10 A.'),
31:("Kirchhoff’s voltage law is based on conservation of what?",
 ['charge','energy','momentum','current'],2,'The sum of potential rises and drops around a closed loop is zero by conservation of energy.'),
32:('A 100 Ω resistor and a 200 Ω resistor are connected in parallel. In equal time, what is the ratio of thermal energy developed in the 100 Ω resistor to that in the 200 Ω resistor?',
 ['2 : 1','1 : 4','4 : 1','1 : 2'],1,'Parallel resistors share voltage; heat V²t/R. Ratio H100:H200=(1/100):(1/200)=2:1.'),
33:('With rising temperature, how does electrical resistance generally change for metallic conductors and semiconductors?',
 ['decreases for both conductors and semiconductors','increases for conductors but decreases for semiconductors','decreases for conductors but increases for semiconductors','increases for both conductors and semiconductors'],2,'Metal phonon scattering increases resistivity with temperature; in an intrinsic semiconductor the rapidly growing carrier population usually lowers resistance.'),
34:('A 10 m copper wire of radius 10⁻²/√π m has resistance 10 Ω. What is its current density under an electric field of 10 V/m?',
 ['10⁶ A/m²','10⁻⁵ A/m²','10⁵ A/m²','10⁴ A/m²'],3,'The area πr²=10⁻⁴ m². Resistivity ρ=RA/L=(10×10⁻⁴)/10=10⁻⁴ Ω·m. Thus J=E/ρ=10⁵ A/m².'),
35:('In the pictured Wheatstone bridge for measuring X using a variable Y, what should be true of ratio-arm resistances P and Q for a precise measurement?',
 ['P and Q should be approximately equal and small','P and Q should be very large and unequal','P and Q do not play any significant role','P and Q should approximately equal 2X'],1,'The ratio arms should be close in value for a near-unity balance P/Q=X/Y; choose relatively low ratio-arm resistances to avoid weak bridge current and an insensitive null indication.'),
36:('For the pictured resistor network across a 10 V battery with internal resistance 1 Ω, what is the equivalent resistance of the entire circuit including the internal resistance?',
 ['14/3 Ω','12/7 Ω','14/7 Ω','17/3 Ω'],4,'Each 2 Ω∥4 Ω pair is 4/3 Ω. The two pairs and intervening 2 Ω give external resistance 4/3+2+4/3=14/3 Ω. Add the depicted 1 Ω battery internal resistance for 17/3 Ω total.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==378 and idx['chapterCounts']['Physics|Current Electricity']==58
 assert set(CODES)==set(range(30,37))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[18].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({30:'q30-circular-network',35:'q35-wheatstone-bridge',36:'q36-series-parallel-network'}[n])] if n in (30,35,36) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':19,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.19 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':19,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.19 Q30–36; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[19],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':19,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.19: seven cards, three source circuits; production unverified')
if __name__=='__main__':main()
