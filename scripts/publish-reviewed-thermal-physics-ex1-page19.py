#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics I PDF p.19, Q191–199, with five PV diagrams."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z02.json'
REVIEW='pdf-thermal-physics-ex1-page19-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page19-chapter-manifest.json'
CODES={191:'HT0225',192:'HT0224',193:'HT0313',194:'HT0232',195:'HT0251',196:'HT0221',197:'HT0222',198:'HT0223',199:'HT0229'}
FIGURES={
193:((126,327,212,401),'7f7332395ea10706659a2c7c6dfaca89ea09a8e9f0a81987dbf5824e23e34662'),
196:((372,159,480,250),'6b631d4e7bd6afad335f93ee60c367cc85ea0886ef9760648a70aad14323656f'),
197:((352,310,437,378),'02b01dda0b373ed8b2ec878f0d4bd9f26b3dcebc5160b68e08e9a51c12cefa50'),
198:((371,499,475,580),'9c59cde08606c11559705e5de94b708936350987fb81b9732fe966725e95eab1'),
199:((372,648,476,734),'0bc336c2db9e0c7b476bcca1344e81d0ae6500f49b87a7635d50fe6af230b4c9')}
CARDS={
191:('When a system changes from one to another state the value of work done :-',['Depends on the force acting on the system','Depends on the nature of material present in a system','Does not depend on the path','Depends on the path'],4,'Thermodynamic work is a path function; equal endpoints can have different work.'),
192:(r'For a gas $C_V=4.96\ \mathrm{cal/(mole\,K)}$, the increase in internal energy of 2 mole gas in heating from 340 K to 342 K will be :-',['27.80 cal','19.84 cal','13.90 cal','9.92 cal'],2,'ΔU=nCvΔT=2×4.96×2=19.84 cal.'),
193:(r'An ideal gas goes from state A to state B via three different processes as indicated in the P-V diagram. If $Q_1,Q_2,Q_3$ indicate the heat absorbed by the gas along the three processes and $\Delta U_1,\Delta U_2,\Delta U_3$ indicate the change in internal energy along the three processes respectively, then :-',[r'$Q_1=Q_2=Q_3$ and $\Delta U_1>\Delta U_2>\Delta U_3$',r'$Q_3>Q_2>Q_1$ and $\Delta U_1>\Delta U_2>\Delta U_3$',r'$Q_1>Q_2>Q_3$ and $\Delta U_1=\Delta U_2=\Delta U_3$',r'$Q_3>Q_2>Q_1$ and $\Delta U_1=\Delta U_2=\Delta U_3$'],3,'ΔU is the same for the three paths; the path at higher P has greater ∫P dV, hence Q₁>Q₂>Q₃.'),
194:('The temperature of 5 moles of a gas which was held at constant volume was changed from 100°C to 120°C. The change in internal energy was found to be 80 joules. The total heat capacity of the gas at constant volume will be equal to:-',['8 J/K','0.8 J/K','4.0 J/K','0.4 J/K'],3,'The question asks for total capacity ΔU/ΔT=80/20=4 J/K, not per-mole capacity.'),
195:(r'One mole of an ideal monoatomic gas is heated at a constant pressure of one atmosphere from 0°C to 100°C. Then the change in the internal energy is ($R=25/3\ \mathrm{J/(mole\,K)}$)',[r'$20.80\times10^2\ \mathrm J$',r'$12.5\times10^2\ \mathrm J$',r'$832\times10^2\ \mathrm J$',r'$6.25\times10^2\ \mathrm J$'],2,'ΔU=(3/2)nRΔT=(3/2)×25/3×100=1250 J.'),
196:('As shown in the figure the amount of heat absorbed along the path ABC is 90 J and the amount of work done by the system is 30 J. If the amount of work done along the path ADC is 20 J then amount of heat absorbed will be :-',['80 J','90 J','110 J','120 J'],1,'ΔU(A→C)=90−30=60 J; Q_ADC=60+20=80 J.'),
197:(r'In a cyclic process shown on the P–V diagram, the magnitude of the work done is :',[r'$\pi((P_2-P_1)/2)^2$',r'$\pi((V_2-V_1)/2)^2$',r'$(\pi/4)(P_2-P_1)(V_2-V_1)$',r'$\pi(P_2V_2-P_1V_1)$'],3,'The area enclosed by the PV ellipse (drawn as a circle on differently scaled axes) is πΔPΔV/4.'),
198:('The work by an ideal monoatomic gas along the cyclic path LMNOL is',['PV','2PV','3 PV','4 PV'],1,'Clockwise rectangular cycle has positive W=ΔPΔV=(3P−2P)(2V−V)=PV.'),
199:(r'The work done by a gas taken through the closed process ABCA is',[r'$6P_0V_0$',r'$4P_0V_0$',r'$P_0V_0$','zero'],1,'A→B→C→A encloses a triangle: W=(1/2)(5P₀−P₀)(5V₀−2V₀)=6P₀V₀; orientation is clockwise.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(s for s in source['sections'] if s['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==259 and idx['chapterCounts']['Physics|Thermodynamics']==6
 assert set(CODES)==set(CARDS)==set(range(191,200)) and not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 for n,(box,figdigest) in FIGURES.items():
  raw=doc[18].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==figdigest and (R/f'images/pdf-figures/physics-thermodynamics-ex1-q{n}-pv.png').read_bytes()==raw
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 cards=[];reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  assert len(options)==len(set(options))==4 and answer==g.PRINTED_KEYS[PDF][n-1] and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  figs=[f'pdf-figures/physics-thermodynamics-ex1-q{n}-pv.png'] if n in FIGURES else []
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermodynamics','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':19,'lockOrder':True,'img':figs,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.19 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':19,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Thermodynamics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':figs,
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermodynamics',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMODYNAMICS PDF P.19; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[19],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):d for n,(_,d) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermodynamics',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':[],'source_review_file':'data/'+REVIEW,
  'figure_files':{str(n):f'pdf-figures/physics-thermodynamics-ex1-q{n}-pv.png' for n in FIGURES},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermodynamics']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermodynamics I p.19: nine cards, five PV source figures; production unverified')
if __name__=='__main__':main()
