#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise III Exercise II p.15 Q1–8; meter bridge, shunted ammeter and voltmeters."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page15-source-review.json';MANIFEST='pdf-current-electricity-ex2-page15-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z01.json'}
CODES=dict(zip(range(1,9),'CE0155 CE0156 CE0158 CE0160 CE0161 CE0162 CE0164 CE0168'.split()))
FIGURES={'q2-meter-bridge':((127,324,211,406),'dd4f012a829e28e315f06bef6156a9467dea33208efbc780d7dc6fcb24837d8d'),
 'q7-voltmeter-network':((340,503,514,557),'c3df0048597c0d61b173bce3fcc534b1fb692eb60ae2e6dbab95317cada78a2d'),
 'q8-directed-cell':((340,671,519,705),'f7ec863b81efb461a80cbb8e21d55de128736150f1d5b80d2039cece37fc721e')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={}
CARDS={
1:('Two cities are 150 km apart. Copper transmission wires have 8 V potential drop per km and average resistance 0.5 Ω per km. What is total power lost in the wires?',
 ['19.2 W','19.2 kW','19.2 J','12.2 kW'],2,'Current I=8/0.5=16 A. Across 150 km, R=0.5×150=75 Ω, so Ploss=I²R=256×75=19,200 W=19.2 kW.'),
2:('A meter bridge balances with 5 Ω and R in its two arms at left wire length ℓ₁. When R is shunted by an equal resistance, the new balance length is 1.6ℓ₁. What is R?',
 ['10 Ω','15 Ω','20 Ω','25 Ω'],2,'Let x=ℓ₁/100. Original balance gives 5/R=x/(1−x). With R/2 on the right, 10/R=1.6x/(1−1.6x). Dividing gives x=1/4 and R=15 Ω.'),
3:('Only 0.2% of the main current in an ammeter passes through its galvanometer of resistance G; the rest takes a shunt. What is the ammeter resistance?',
 ['G/499','499G/500','G/500','500G/499'],3,'Galvanometer and shunt are parallel. Their shared voltage equals IgG=(0.002 I)G, so total ammeter resistance is V/I=0.002G=G/500.'),
4:('Two metal wires of identical dimensions but conductivities σ₁ and σ₂ are connected in series. What is the effective conductivity for their combined length?',
 ['σ₁σ₂/(σ₁+σ₂)','2σ₁σ₂/(σ₁+σ₂)','(σ₁+σ₂)/(2σ₁σ₂)','(σ₁+σ₂)/(σ₁σ₂)'],2,'For equal length L and area A, total R=(L/A)(1/σ₁+1/σ₂). With combined length 2L, σeff=2/(1/σ₁+1/σ₂).'),
5:('A 30 V battery, a 40.8 Ω resistor and an ammeter are in series. The ammeter has a 480 Ω coil shunted by 20 Ω. What total current does it read?',
 ['1 A','0.5 A','0.25 A','2 A'],2,'Ammeter resistance is 480∥20=19.2 Ω. Total series resistance is 40.8+19.2=60 Ω, giving I=30/60=0.5 A.'),
6:('For a metallic conductor of nonuniform cross-section held at a constant potential difference, which quantity is constant along it in steady state?',
 ['current','drift velocity','electric field','current density'],1,'Continuity of charge gives the same current through all cross-sections, though current density, drift speed and field can vary with area.'),
7:('In the pictured series-parallel network, voltmeter A has resistance R, B has 1.5R and C has 3R. Under voltage between X and Y, how do their readings VA, VB and VC compare?',
 ['VA≠VB=VC','VA=VB≠VC','VA≠VB≠VC','VA=VB=VC'],4,'B∥C has resistance (1.5R)(3R)/(4.5R)=R and is in series with A of resistance R. Thus both sections receive equal potential; B and C share their parallel-section voltage.'),
8:('In the pictured circuit, 2 A flows from A to B through a 2 Ω resistor, a 3 V cell with positive terminal to the left, then a 1 Ω resistor. What is VA−VB?',
 ['+6 V','+9 V','−3 V','+3 V'],2,'From A to B the resistor drops are 2A×(2+1)Ω=6 V, and the cell is crossed from + to − for a 3 V drop; total VA−VB=9 V.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==374 and idx['chapterCounts']['Physics|Current Electricity']==30
 assert set(CODES)==set(range(1,9))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[14].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({2:'q2-meter-bridge',7:'q7-voltmeter-network',8:'q8-directed-cell'}[n])] if n in (2,7,8) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':15,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.15 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.15 Q1–8; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.15: eight cards, three source circuits; production unverified')
if __name__=='__main__':main()
