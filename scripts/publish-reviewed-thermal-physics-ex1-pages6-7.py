#!/usr/bin/env python3
"""One-shot Thermal Physics Exercise I PDF pp.6–7 Q37–57, source-checked conduction."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z05.json'
REVIEW='pdf-thermal-physics-ex1-pages6-7-source-review.json';MANIFEST='pdf-thermal-physics-ex1-pages6-7-chapter-manifest.json'
CODES={37:'HT0041',38:'HT0043',39:'HT0044',40:'HT0046',41:'HT0047',42:'HT0048',43:'HT0049',44:'HT0050',45:'HT0051',46:'HT0052',47:'HT0053',48:'HT0054',49:'HT0055',50:'HT0056',51:'HT0057',52:'HT0058',53:'HT0059',54:'HT0060',55:'HT0061',56:'HT0063',57:'HT0064'}
HELD={
 41:'The printed key chooses the rod with largest r²/L, but the question does not say the rods have the same material (thermal conductivity). With different k, geometry alone does not determine the greatest heat rate.',
 42:'The printed key chooses convection as requiring gravity, which applies to buoyancy-driven natural convection. Forced convection also exists without gravity; the question does not specify natural convection.',
 43:'The printed key chooses convection, but the question refers to the layers of atmosphere without specifying which layer or heating mechanism. Radiation heats the stratosphere through UV absorption; a single mechanism is not universal.',
 48:'Steady state only requires temperature at each point to be constant in time. Temperatures may be spatially uniform (equilibrium) or nonuniform (steady flow); printed choice 4 asserts they must differ.'}
FIGS={37:('physics-thermal-properties-ex1-q037-diagram.png',(88,158,255,218),'49953a786a14dee0a64585228504ad2236e75ff459aaba678f24de0897c8ba54'),
38:('physics-thermal-properties-ex1-q038-diagram.png',(104,351,241,433),'fc66621d95a069049da50052ad526f98735579817382c12553a399bb6e5fb6a8'),
39:('physics-thermal-properties-ex1-q039-diagram.png',(126,569,216,623),'5b30f78e8a029cfcfe08e576912c133172404fb07782fd992cb4dc35f4b4fee6')}
CARDS={
37:('The coefficient of thermal conductivity of copper is nine times that of steel. In the composite cylindrical bar shown in the figure what will be the temperature at the junction of copper and steel ?',['75°C','67°C','33°C','25°C'],1,'For equal cross sections, thermal resistances are proportional to L/k; RCu:RS=18/9:6/1=1:3. Temperature drops 25°C across copper and 75°C across steel, junction 75°C.'),
38:(r'The figure shows the face and interface temperature of a composite slab containing of four layers of two materials having identical thickness. Under steady state condition, find the value of temperature $\theta$.',['5°C','10°C','–15°C','15°C'],1,'Equal heat flow: 20→10°C drop 10°C across k, so drop across adjacent 2k is 5°C; θ=5°C; next k drops 10°C to −5°C.'),
39:('Three rods made of the same material and having the same cross-section have been joined as shown in the figure. Each rod is of the same length. The left and right ends are kept at 0°C and 90°C respectively. The temperature of the junction of the three rods will be :-',['45°C','60°C','30°C','20°C'],2,'At the junction the equal-conductance branches carry no net heat: (0−T)+(90−T)+(90−T)=0, so T=60°C.'),
40:('The coefficient of thermal conductivity depends upon-',['Temperature difference of two ends','Area of the plate','Thickness of the plate','Material of the plate'],4,'Thermal conductivity is a material property in the listed idealized choices, not the sample geometry or applied gradient.'),
41:('Which of the following cylindrical rods will conduct most heat, when their ends are maintained at the same steady temperature',['Length 1 m; radius 1 cm','Length 2 m; radius 1 cm','Length 2 m; radius 2 cm','Length 1 m; radius 2 cm'],4,'For rods of the same material and ΔT, rate is proportional to r²/L; option 4 maximizes that ratio.'),
42:('Gravitational force is required for –',['Stirring of liquid','Convection','Conduction','Radiation'],2,'Buoyancy-driven natural convection requires gravity; neither conduction nor radiation does.'),
43:('The layers of atmosphere are heated through -',['Convection','Conduction','Radiation','2 and 3 both'],1,'As intended by the printed key, warm air rises and cooler air sinks, transferring heat by convection.'),
44:('The lengths and radii of two rods made of same material are in the ratios 1 : 2 and 2 : 3 respectively. If the temperature difference between the ends for the two rods be the same then in the steady state. The amount of heat flowing per second through them will be in the ratio of',['1 : 3','4 : 3','8 : 9','3 : 2'],3,'Q∝r²/L; Q₁:Q₂=(2²/1):(3²/2)=8:9.'),
45:(r'Two metal rods, 1 & 2 of same length have same temperature difference between their ends, their thermal conductivities are $K_1$ & $K_2$ and cross sectional areas $A_1$ & $A_2$ respectively. What is required condition for same rate of heat conduction in them.',[r'$K_1=K_2$',r'$K_1 A_1=K_2 A_2$',r'$\dfrac{K_1}{A_1}=\dfrac{K_2}{A_2}$',r'$\dfrac{K_1}{\ell_1^2}=\dfrac{K_2}{\ell_2^2}$'],2,'For equal length and temperature difference, equal kA is necessary and sufficient.'),
46:('The temperature of hot and cold end of a 20 cm long rod in thermal steady state are at 100°C and 20°C respectively. Temperature at the centre of the rod is',['50°C','60°C','40°C','30°C'],2,'The linear steady temperature profile has midpoint (100+20)/2=60°C.'),
47:(r'Consider a compound slab consisting of two different materials in series having equal thicknesses and thermal conductivities $K$ and $2K$, respectively. The equivalent thermal conductivity of the slab is',[r'$3K$',r'$\dfrac{4}{3}K$',r'$\dfrac{2}{3}K$',r'$\sqrt{2}K$'],2,'Equal-thickness layers in series give k_eff=2/(1/K+1/(2K))=4K/3.'),
48:('Under steady state, the temperature of a body',['Increases with time','Decreases with time','Does not change with time and is same at all the points of the body','Does not change with time but is different at different points of the body'],4,'Steady-state temperature is time-independent locally but can vary with position.'),
49:('The area of the glass of a window of a room is 10m² and thickness 2 mm. The outer and inner temperature are 40°C and 20°C respectively. Thermal conductivity of glass in MKS system is 0.2 then heat flowing in the room per second will be -',['3 × 10⁴ joules','2 × 10⁴ joules','30 joules','45 joules'],2,'Conductive rate kAΔT/L=0.2×10×20/0.002=2×10⁴ J/s.'),
50:('If the coefficient of conductivity of aluminium is 0.5 cal/cm-sec-°C, then in order to conduct heat of 10 cal/sec-cm² in the steady state, the temperature gradient in aluminium must be',['5°C/cm','10°C/cm','20°C/cm','10.5°C/cm'],3,'Heat flux is k|dT/dx|; gradient 10/0.5=20°C/cm.'),
51:('The dimensional formula for thermal resistance is',[r'$M^{-1}L^{-2}T^{3}\Theta$',r'$M^{-1}L^{-2}T^{-3}\Theta$',r'$ML^{2}T^{-2}\Theta$',r'$ML^{2}T^{2}\Theta^{-1}$'],1,'Thermal resistance ΔT/(heat per second) has dimensions Θ T³/(M L²).'),
52:('The material used in the manufacture of cooker must have (K-coefficient of thermal conductivity, S - specific heat of material used) :',['high K and low S','low K and low S','high K and high S','low K and high S'],1,'A cooker should conduct heat well while requiring little heat to warm the vessel itself: high conductivity, low specific heat.'),
53:('The cause of air currents from ocean to ground is example of',['The specific heat of water is more than that of sand','Convection','Radiation','Diffraction'],2,'Moving air in a sea breeze transfers heat by bulk motion (convection).'),
54:('On a cold morning, a person will feel metal surface colder to touch than a wooden surface because',['Metal has high specific heat','Metal has high thermal conductivity','Metal has low specific heat','Metal has low thermal conductivity'],2,'Metal removes heat from the hand faster than wood owing to high thermal conductivity.'),
55:('The ratio of the diameters of two metallic rods of the same material is 2 : 1 and their lengths are in the ratio 1 : 4. If the temperature difference between them are equal, the rate of flow of heat in them will be in the ratio of -',['2 : 1','4 : 1','8 : 1','16 : 1'],4,'Conduction scales as diameter²/length; (2²/1):(1²/4)=16:1.'),
56:('Mud houses are cooler in summer and warmer in winter because',['Mud is super conductor of heat','Mud is good conductor of heat','Mud is bad conductor of heat','None of these'],3,'Mud is a poor heat conductor, reducing heat exchange with outdoor temperatures.'),
57:(r'Two walls of thicknesses $d_1$ and $d_2$ and thermal conductivity $K_1$ and $K_2$ are in contact. In steady state, if the temperatures at the outer surface are $T_1$ and $T_2$, the temperature at the common wall is-',[r'$\dfrac{K_1T_1d_2+K_2T_2d_1}{K_1d_2+K_2d_1}$',r'$\dfrac{K_1T_1+K_2T_2}{d_1+d_2}$',r'$\left(\dfrac{K_1d_1+K_2d_2}{T_1+T_2}\right)T_1T_2$',r'$\dfrac{K_1d_1T_1+K_2d_2T_2}{K_1d_1+K_2d_2}$'],1,'At the interface (T₁−T)/[d₁/K₁]=(T−T₂)/[d₂/K₂]. Solving gives choice 1 with the cross-multiplied thicknesses.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][36:57]==sec['text_layer_key_candidate'][36:57]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==245 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==35
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)==set(CODES)==set(range(37,58))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for n,(name,box,digest_fig) in FIGS.items():
  raw=doc[5].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  if n in HELD:continue
  fig=['pdf-figures/'+FIGS[n][0]] if n in FIGS else []
  page=6 if n<=46 else 7
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':page,'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF PP.6–7; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[6,7],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':6 if n<=46 else 7,'publisher_code':CODES[n],
  'printed_key':g.PRINTED_KEYS[PDF][n-1],'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):FIGS[n][2] for n in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{str(n):'pdf-figures/'+FIGS[n][0] for n in FIGS},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I pp.6–7: {len(cards)} cards, three figures; production unverified')
if __name__=='__main__':main()
