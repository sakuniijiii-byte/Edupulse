#!/usr/bin/env python3
"""One-shot gas laws PDF p.13 Q114–125; hold fixed-volume assumption Q125."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z02.json'
REVIEW='pdf-thermal-physics-ex1-page13-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page13-chapter-manifest.json'
CODES={n:f'HT{n+21:04}' for n in range(114,126)}
HELD={125:'The printed key infers 7.5 kg removed by treating the cylinder volume as fixed, since at constant temperature P is proportional to mass only for fixed V. The question gives temperature as constant but does not say the cylinder is rigid or its volume unchanged; a piston-cylinder can change volume. Hold the missing-volume assumption instead of silently selecting a mass loss.'}
FIGS={i:(f'physics-kinetic-theory-ex1-q123-opt{i}.png',box,digest) for i,box,digest in [
(1,(322,322,431,391),'14f7eb08a99d2f8098f879060c193d03252ce4d78802b5c8450feb4a31ff0bd9'),
(2,(431,322,541,391),'a5287169fada3ec92b0a96c692275d37e935787edffeb20138fee59377a47c64'),
(3,(322,392,431,460),'ccb77bd6ce07f3235cae2ee77ae65f8201db6d278b99a010a3ebd063150d27e7'),
(4,(431,392,541,460),'b1676c76f9dda922ffe857782462db4cab7b5578d14dfa650db375718ae14483')]}
CARDS={
114:(r'During an experiment an ideal gas obeys an addition equation of state $P^2V=\text{constant}$. The initial temperature and volume of gas are $T$ and $V$ respectively. When it expands to volume $2V$, then its temperature will be :',[r'$T$',r'$\sqrt{2}\,T$',r'$2T$',r'$2\sqrt{2}\,T$'],2,'P²V constant gives P∝V^(−1/2); ideal-gas T∝PV∝√V, hence Tfinal=√2 T.'),
115:('250 litre of an ideal gas is heated at constant pressure from 27°C such that its volume becomes 500 litres. The final temperature is :',['54°C','300°C','327°C','600°C'],3,'Charles law: 300 K×(500/250)=600 K=327°C.'),
116:('A balloon contains 500 m³ of helium at 27°C and 1 atmosphere pressure. The volume of the helium at –3°C temperature and 0.5 atmosphere pressure will be-',['500 m³','700 m³','900 m³','1000 m³'],3,'V₂=V₁(T₂/T₁)(P₁/P₂)=500×(270/300)×2=900 m³.'),
117:('A vessel has 6g of oxygen at pressure P and temperature 400 K. A small hole is made in it so that oxygen leaks out. How much oxygen leaks out if the final pressure is P/2 and temperature is 300 K ?',['3g','2g','4g','5g'],2,'At fixed vessel volume, mass ∝P/T. Final/initial=(1/2)×(400/300)=2/3; final 4 g, lost 2 g.'),
118:('Relation PV = RT is given for following condition for real gas -',['High temperature and high density','Low temperature and low density','High temperature and low density','Low temperature and high density'],3,'Real gas approaches the ideal-gas relation at high T and low density; the printed PV=RT uses one mole.'),
119:('A container of 5 litre has a gas at pressure of 0.8 m column of Hg. This is joined to an evacuated container of 3 litre capacity. The resulting pressure will be :- (At constant temp)',[r'$4/3$','0.5 m','2.0 m',r'$3/4$ m'],2,'Isothermal expansion into combined 8 L: P₂=P₁V₁/(V₁+V₂)=0.8×5/8=0.5 m Hg.'),
120:(r'At a given temperature, the pressure of an ideal gas of density $\rho$ is proportional to -',[r'$1/\rho^2$',r'$1/\rho$',r'$\rho^2$',r'$\rho$'],4,'For a fixed gas species at given temperature, P=(RT/M)ρ.'),
121:(r'$O_2$ gas is filled in a cylinder. When pressure is increased 2 times, temperature becomes four times. then how much times their density will become :',['2','4',r'$1/4$',r'$1/2$'],4,'For fixed gas species ρ∝P/T, so density ratio=(2)/(4)=1/2.'),
122:('On increasing the temperature of a gas filled in a closed container by 1°C its pressure increases by 0.4%, then initial temperature of the gas is-',['25°C','250°C','250 K','2500°C'],3,'At fixed volume, ΔP/P=ΔT/T: 0.004=1 K/T, so T=250 K.'),
123:(r'The variation of $PV$ graph with $V$ of a fixed mass of a ideal gas at constant temperature is graphically represented as shown in figure :',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],4,'For fixed n and T, PV=nRT is independent of V; the horizontal line is printed graph (4).'),
124:(r'The number of oxygen molecules in a cylinder of volume $1\ \mathrm{m^3}$ at a temperature of 27°C and pressure 13.8 Pa is : (Boltzmaan\'s constant $k=1.38\times10^{-23}\ \mathrm{J K^{-1}}$)',[r'$6.23\times10^{26}$',r'$0.33\times10^{28}$',r'$3.3\times10^{21}$','None of these'],3,'N=PV/(kBT)=13.8/(1.38×10⁻²³×300)≈3.33×10²¹.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][113:125]==sec['text_layer_key_candidate'][113:125]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==252 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==6
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)|set(HELD)==set(CODES)==set(range(114,126)) and not(set(CARDS)&set(HELD))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for i,(name,box,digest_fig) in FIGS.items():
  raw=doc[12].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_fig and (R/'images/pdf-figures'/name).read_bytes()==raw
 existing=set();ids=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(x[0]) not in existing for x in CARDS.values())
 cards=[];reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  assert answer==g.PRINTED_KEYS[PDF][n-1] and len(options)==len(set(options))==4 and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  opts=[['pdf-figures/'+FIGS[i][0]] for i in range(1,5)] if n==123 else [[],[],[],[]]
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Kinetic Theory of Gases','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':13,'lockOrder':True,'img':[],'optionImages':opts,
   'note':f'Exercise 1 · Q{n} · PDF p.13 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Kinetic Theory of Gases','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':[],'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Kinetic Theory of Gases','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED KINETIC THEORY PDF P.13 EXCEPT HELD Q125; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n],
  'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Kinetic Theory of Gases','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(i):FIGS[i][2] for i in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Kinetic Theory of Gases','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{str(i):'pdf-figures/'+FIGS[i][0] for i in FIGS},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Kinetic Theory of Gases']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Kinetic Theory I p.13: {len(cards)} cards, four graph options, Q125 held; production unverified')
if __name__=='__main__':main()
