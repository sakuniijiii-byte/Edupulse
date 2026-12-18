#!/usr/bin/env python3
"""One-shot Thermal Physics I PDF p.10 Q81–90 with four ordered cooling curves."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z08.json'
REVIEW='pdf-thermal-physics-ex1-page10-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page10-chapter-manifest.json'
CODES={81:'HT0103',82:'HT0111',83:'HT0113',84:'HT0114',85:'HT0117',86:'HT0118',87:'HT0077',88:'HT0075',89:'HT0084',90:'HT0094'}
FIGS={1:('physics-thermal-properties-ex1-q090-opt1.png',(320,588,428,668),'bb0148b20685c572e60fa81ecc6fc4357a851b0890e38954d58890d3eb2d9ed8'),
2:('physics-thermal-properties-ex1-q090-opt2.png',(427,588,535,668),'f6446fb65e306d799526a42cfa88a777ce87c804f78cff73fa23310e1cb94998'),
3:('physics-thermal-properties-ex1-q090-opt3.png',(320,670,428,747),'e234797ff757b561b4cb5ca19867f6190168a80d1790ce73dcaa031067c916da'),
4:('physics-thermal-properties-ex1-q090-opt4.png',(427,670,535,747),'1941521aea634f8901823e182727fe296ce6cbfad2d8d260e1c3538bfbcdd6a9')}
CARDS={
81:('The radii of two spheres made of same metal are r and 2r. These are heated to the same temperature and placed in the same surrounding. The ratio of rates of decrease of their temperature will be',['1 : 1','4 : 1','1 : 4','2 : 1'],4,'For the same material, radiative net power scales as area ∝r² while heat capacity scales as volume ∝r³; |dT/dt|∝1/r, giving 2:1.'),
82:('Two spheres P and Q of same colour having radii 8 cm and 2 cm are maintained at temperatures 127°C and 527°C respectively. The ratio of energy radiated by P and Q is –',['0.054','0.0034','1','2'],3,'For the same emissivity, P/Q=(8/2)²[(127+273)/(527+273)]⁴=16(1/2)⁴=1.'),
83:('A solid cube and sphere are made of same substance and both have same surface area. If the temperature of both bodies 120° C and placed in same surrounding then :',['Both will loss of Heat by same rate','Rate of loss of Heat of cube will be more than that of the sphere','Rate of loss of Heat of the sphere will be more than that of the cube','Rate of loss of Heat will be more for that whose mass is more'],1,'For equal exposed area, material emissivity, body temperature and surroundings, instantaneous net radiative heat-loss rate is equal regardless of shape or mass.'),
84:('Two spheres of radii in the ratio 1 : 2 and densities in the ratio 2 : 1 and of same specific heat, are heated to same temperature and left in the same surrounding. Their rate of falling temperature will be in the ratio :',['2 : 1','1 : 1','1 : 2','1 : 4'],2,'At common temperature, |dT/dt| scales as area/(ρ volume c)∝1/(ρr); ρ₁r₁=2 and ρ₂r₂=2, giving 1:1.'),
85:(r'The temperature of a perfect black body is 727°C and its area is 0.1 m². If stefan\'s constant is $5.67\times10^{-8}\ \mathrm{watt/m^2\,K^4}$, then heat radiated by it in 1 minute is :',['8100 cal','81000 cal','810 cal','81 cal'],2,'At T=1000 K, E=σAT⁴t=5.67×10⁻⁸×0.1×10¹²×60=340200 J≈81000 cal.'),
86:(r'A black body radiates energy at the rate of $E$ watt/m² at a high temperature $T$ K. When the temperature is reduced to $T/2$ K, the radiant energy will be',[r'$E/16$',r'$E/4$',r'$4E$',r'$16E$'],1,'Blackbody radiance ∝T⁴, so halving absolute T divides the rate by 16.'),
87:("Newton's law of cooling is used in laboratory for the determination of the",['Specific heat of the gases','The latent heat of gases','Specific heat of liquids','Latent heat of liquids'],3,'Comparing cooling rates of equal-calorimeter samples permits determination of the specific heat capacity of a liquid.'),
88:('If a liquid takes 30 s in cooling from 95°C to 90°C and 70 s in cooling from 55°C to 50°C then temperature of room is -',['16.5°C','22.5°C','28.5°C','32.5°C'],2,'Using interval means 92.5°C and 52.5°C, 5/30 : 5/70 = (92.5−Troom):(52.5−Troom), yielding Troom=22.5°C.'),
89:("According to Newton's law of cooling, the rate of cooling of a body is proportional to :-",['Temperature of the body','Temperature of the surrounding','Fourth power of the temperature of body','Difference of the temperature of the body and the surrounding.'],4,'For small temperature differences, rate of temperature fall is proportional to Tbody−Tsurroundings.'),
90:(r'If a piece of metal is heated to temperature $\theta$ and then allowed to cool in a room which is at temperature $\theta_0$, the graph between the temperature $T$ of the metal and time $t$ will be closest to',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],2,'Newton cooling T(t)=θ₀+(θ−θ₀)e^(−kt) approaches θ₀ asymptotically; source graph (2) is the only such curve.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][80:90]==sec['text_layer_key_candidate'][80:90]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==248 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==73
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)==set(CODES)==set(range(81,91))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for i,(name,box,digest_fig) in FIGS.items():
  raw=doc[9].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  opts=[['pdf-figures/'+FIGS[i][0]] for i in range(1,5)] if n==90 else [[],[],[],[]]
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':10,'lockOrder':True,'img':[],'optionImages':opts,
   'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':[],'ordered_option_figures':opts,
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.10 WITH FOUR ORDERED CURVES; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':25,
  'questions':reviews,'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(i):FIGS[i][2] for i in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'source_review_file':'data/'+REVIEW,
  'figure_files':{str(i):'pdf-figures/'+FIGS[i][0] for i in FIGS},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.10: {len(cards)} cards, four ordered graph options; production unverified')
if __name__=='__main__':main()
