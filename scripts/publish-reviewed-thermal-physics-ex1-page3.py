#!/usr/bin/env python3
"""One-shot source-reviewed Thermal Physics Exercise I PDF p.3; hold disputed Q14."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z02.json'
REVIEW='pdf-thermal-physics-ex1-page3-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page3-chapter-manifest.json'
CODES={9:'HT0009',10:'HT0011',11:'HT0012',12:'HT0014',13:'HT0015',14:'HT0016',15:'HT0017',16:'HT0018',17:'HT0019',18:'HT0020'}
FIGS={9:('physics-thermal-properties-ex1-q009-diagram.png',(114,136,225,215),'618f836ac8186bce9d5e45602b77cd128ed4638deaa4674953f692e4da69301f'),
      12:('physics-thermal-properties-ex1-q012-diagram.png',(70,641,294,737),'bb0c667097fdae48c531bd85158b9b049b21016129dc99cd0cff6bb2d3e096db')}
HELD={14:{'pdf_page':3,'publisher_code':'HT0016','printed_key':3,'reason':'A freely expanding rod has thermal longitudinal strain ΔL/L=αΔT=10⁻³, which is choice 1; zero mechanical/elastic strain is choice 3, the printed key. The question does not specify mechanical strain. Hold without silently substituting the printed key or changing its wording.'}}
CARDS={
9:('At STP a rod is hung from a frame as shown in figure, leaving a small gap between the rod and floor. The frame and rod system is heated uniformly upto 350 K. Then',['The rod will never touch the floor in any case',r'If $\alpha_{rod}>\alpha_{frame}$, then rod may touch the floor.',r'If $\alpha_{rod}<\alpha_{frame}$, then rod may touch the floor.','None of the above'],2,'With positive heating, a rod expanding more than the supporting frame can close the gap; "may" preserves the unknown initial gap.'),
10:('The volume of a metal sphere increases by 0.15 % when its temperature is raised by 24°C. The coefficient of linear expansion of metal is :',[r'$2.5\times10^{-5}/°C$',r'$2.0\times10^{-5}/°C$',r'$-1.5\times10^{-5}/°C$',r'$1.2\times10^{-5}/°C$'],2,'Volume coefficient β≈3α; α≈0.0015/(3×24)=2.08×10⁻⁵/°C, approximately choice 2.'),
11:('Suppose there is a hole in a copper plate. On heating the plate, diameter of hole, would :',['always increase','always decrease','always remain the same','none of these'],1,'A hole expands with the surrounding isotropically expanding metal plate.'),
12:(r'The table gives the initial length $\ell_0$, change in temperature $\Delta T$ and change in length $\Delta\ell$ of four rods. Which rod has greatest coefficient of linear expansion',['A₁','A₂','A₃','A₄'],4,'α=Δℓ/(ℓ₀ΔT): A₁=.01, A₂=.02, A₃=.04, A₄=.08 per °C; compare the table in its source image.'),
13:(r'An iron bar (Young’s modulus = $10^{11}\ \mathrm{N/m^2}$, $\alpha=10^{-6}/°C$) 1 m long and $10^{-3}\ \mathrm{m^2}$ in area is heated from 0°C to 100°C without being allowed to bend or expand. Find the compressive force developed inside the bar.',['10,000 N','1000 N','5000 N',r'$10^5$ N'],'1','YAαΔT=10¹¹×10⁻³×10⁻⁶×100=10⁴ N.'),
15:('A body of mass 5 kg falls from a height of 30 metre. If its all mechanical energy is changed into heat, then heat produced will be:',['350 cal','150 cal','60 cal','6 cal'],1,'Using g=9.8 m/s², mgh=1470 J; 1470/4.2=350 cal.'),
16:(r'A bullet moving with velocity $v$ collides against wall. consequently half of its kinetic energy is converted into heat. If the whole heat is acquired by the bullet, the rise in temperature will be:–',[r'$v^2/4S$',r'$4v^2/2S$',r'$v^2/2S$',r'$v^2/S$'],1,'Heat gained is half of (mv²/2)=mv²/4; with specific heat S, mSΔT=mv²/4.'),
17:('The amount of heat required in converting 1 g ice at –10°C into steam at 100°C will be :–',['3030 J','6056 J','721 J','616 J'],1,'Warm ice by 10°C, melt, warm water to 100°C and vaporize; ≈(5+80+100+540) cal×4.18 J/cal≈3030 J.'),
18:('2 kg ice at – 20°C is mixed with 5 kg water at 20°C. Then final amount of water in the mixture would be; Given specific heat of ice = 0.5 cal/g°C, Specific heat of water = 1 cal/g°C, Latent heat of fusion for ice = 80 cal/g.',['6 kg','5 kg','4 kg','2 kg'],1,'Water releases 100 kcal cooling to zero; ice uses 20 kcal warming to zero; remaining 80 kcal melts 1 kg ice. Liquid water is 5+1=6 kg.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][8:18]==sec['text_layer_key_candidate'][8:18]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==242 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==8
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 assert set(CARDS)|set(HELD)==set(range(9,19)) and not(set(CARDS)&set(HELD))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for n,(name,box,digest_fig) in FIGS.items():
  raw=doc[2].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_fig and (R/'images/pdf-figures'/name).read_bytes()==raw
 existing=set();ids=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(x[0]) not in existing for x in CARDS.values())
 assert HELD[14]['printed_key']==g.PRINTED_KEYS[PDF][13]
 cards=[];reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  answer=int(answer);assert answer==g.PRINTED_KEYS[PDF][n-1] and len(options)==len(set(options))==4 and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  fig=['pdf-figures/'+FIGS[n][0]] if n in FIGS else []
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':3,'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.3 EXCEPT HELD Q14; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):reason for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):FIGS[n][2] for n in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':list(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{str(n):'pdf-figures/'+FIGS[n][0] for n in FIGS},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.3: {len(cards)} cards, two diagrams; Q14 held; production unverified')
if __name__=='__main__':main()
