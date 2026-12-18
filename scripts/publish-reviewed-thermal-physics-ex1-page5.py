#!/usr/bin/env python3
"""One-shot Thermal Physics Exercise I PDF p.5, including four GRAPH CHOICES."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z04.json'
REVIEW='pdf-thermal-physics-ex1-page5-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page5-chapter-manifest.json'
CODES={29:'HT0032',30:'HT0033',31:'HT0034',32:'HT0036',33:'HT0311',34:'HT0038',35:'HT0039',36:'HT0040'}
FIGS={'29':('physics-thermal-properties-ex1-q029-diagram.png',(68,147,293,379),'f57f792e3381fbf499661e00ac3092c89e4a97a31c99b23dc4f5dcffa325fbf6'),
'33.1':('physics-thermal-properties-ex1-q033-opt1.png',(319,147,433,219),'76cd2eda7b4b19c87a02fd1a8b750c5ba7a394a4c3fbb3770c5ddadf4736a65c'),
'33.2':('physics-thermal-properties-ex1-q033-opt2.png',(433,147,537,219),'c99b30ae6eca2c79c4817f70ecc6ef4f314a62a9854277794a5fc50cd7c95648'),
'33.3':('physics-thermal-properties-ex1-q033-opt3.png',(319,219,433,290),'2f4889535412c83d0d4a6db36e0c5d2b356b99b906e7029aaed5938d924d734b'),
'33.4':('physics-thermal-properties-ex1-q033-opt4.png',(433,219,537,290),'bc5197acf4513d7de236e884e9e46165518ca83ee5333ddd3efb4a89c7ff5b9a')}
CARDS={
29:(r'Figure shows the temperature variation when heat is added continuously to a specimen of ice (10 g) at –40 °C at constant rate. (Specific heat of ice = 0.53 cal/g °C and $L_{ice}=80\ \mathrm{cal/g}$, $L_{water}=540\ \mathrm{cal/g}$.) Match Column-I with Column-II in the figure.',[r'A→S; B→P; C→Q; D→T',r'A→P; B→S; C→Q; D→R',r'A→P; B→S; C→R; D→Q',r'A→S; B→P; C→Q; D→R'],4,'Q₁=10×0.53×40=212 (S), Q₂=10×80=800 (P), Q₃=10×1×100=1000 (Q), Q₄=10×540=5400 (R).'),
30:('The thermal capacity of any body is',['a measure of its capacity to absorb heat','a measure of its capacity to provide heat','the quantity of heat required to raise its temperature by a unit degree','the quantity of heat required to raise the temperature of a unit mass of the body by a unit degree'],3,'Heat capacity is ΔQ/ΔT for the entire body, not specific heat per unit mass.'),
31:('2 litre water at 27°C is heated by a 1 kW heater in an open container. On an average heat is lost to surroundings at the rate 160 J/s. The time required for the temperature to reach 77°C is',['8 min 20 sec','10 min','7 min','14 min'],1,'Net 1000−160=840 J/s. Heating 2 kg water by 50°C requires 420000 J; time=500 s = 8 min 20 sec.'),
32:('A 2100 W continuous flow geyser (instant geyser) has water inlet temperature = 10°C while the water flows out at the rate of 20 g/s. The outlet temperature of water must be about',['20°C','30°C','35°C','40°C'],3,'ΔT=P/(ṁc)=2100/(0.020×4200)=25°C, so outlet is 35°C.'),
33:('Liquid oxygen at 50 K is heated to 300 K at constant pressure of 1 atm. The rate of heating is constant. Which one of the following graphs represents the variation of temperature with time?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,'The constant-pressure warming curve includes plateaus at melting and boiling before the gas reaches 300 K; only graph (3) has both plateaus.'),
34:('The ratio of coefficient of thermal conductivity of two different materials is 5:3. If the thermal resistance of rods of same area of these material is same, then what is ratio of length of these rods-',['3:5','5:3','25:9','9:25'],2,'Thermal resistance R=L/(kA); for fixed R and A, L₁/L₂=k₁/k₂=5/3.'),
35:(r'Rate of heat flow through a cylindrical rod is $Q_1$. Temperatures of ends of rod are $T_1$ and $T_2$. If all the linear dimensions of the rod become double and temperature difference remains same, its rate of heat flow is $Q_2$, then :-',[r'$Q_1=2Q_2$',r'$Q_2=2Q_1$',r'$Q_2=4Q_1$',r'$Q_1=4Q_2$'],2,'Conductive rate kAΔT/L: doubling the radius gives 4A and doubling length gives 2L, so rate doubles.'),
36:('A heat flux of 4000 J/s is to be passed through a copper rod of length 10 cm and area of cross section 100 cm². The thermal conductivity of copper is 400 W/m°C. The two ends of this rod must be kept at a temperature difference of',['1°C','10°C','100°C','1000°C'],3,'ΔT=QL/(kA)=4000×0.10/(400×0.010)=100°C.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][28:36]==sec['text_layer_key_candidate'][28:36]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==244 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==27
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)==set(CODES)==set(range(29,37))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for ref,(name,box,digest_fig) in FIGS.items():
  raw=doc[4].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  figures=['pdf-figures/'+FIGS[str(n)][0]] if str(n) in FIGS else []
  option_figures=[['pdf-figures/'+FIGS[f'33.{i}'][0]] for i in range(1,5)] if n==33 else [[],[],[],[]]
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':5,'lockOrder':True,'img':figures,'optionImages':option_figures,
   'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':figures,'ordered_option_figures':option_figures,
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.5; FOUR GRAPH CHOICES PRESERVED; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5],'printed_key_pdf_page':25,
  'questions':reviews,'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{ref:entry[2] for ref,entry in FIGS.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'source_review_file':'data/'+REVIEW,
  'figure_files':{ref:'pdf-figures/'+entry[0] for ref,entry in FIGS.items()},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.5: {len(cards)} cards, one graph/table, four graphic options; production unverified')
if __name__=='__main__':main()
