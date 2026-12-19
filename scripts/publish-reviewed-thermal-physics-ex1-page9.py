#!/usr/bin/env python3
"""One-shot Thermal Physics I PDF p.9 Q69–80, hold unsupported skin-color claim."""
from pathlib import Path
import hashlib,json,re,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z07.json'
REVIEW='pdf-thermal-physics-ex1-page9-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page9-chapter-manifest.json'
CODES={69:'HT0098',70:'HT0100',71:'HT0105',72:'HT0068',73:'HT0069',74:'HT0070',75:'HT0072',76:'HT0073',77:'HT0076',78:'HT0085',79:'HT0087',80:'HT0090'}
HELD={70:'The printed key asserts that a person with black skin experiences both more heat and more cold than one with white skin. Human thermal comfort is not determined by skin color alone: clothing, physiology, environmental conditions and heat transfer modes are unspecified. Do not publish the unsupported comparative claim as a scientific answer.'}
CARDS={
69:('Four identical calorimeters painted in different colours, are heated to same temperature and then allowed to cool in vacuum. Which will cool fastest ?',['One which is painted bright','One which is painted thick white','One which is painted thick black','One which is painted bright white'],3,'In vacuum radiation dominates; a matte/thick black surface has relatively high emissivity and cools fastest among the printed choices.'),
71:(r'If $e_\lambda$ and $a_\lambda$ be the spectral emissive power and spectral absorptive power respectively of a body and $E_\lambda$ be the spectral emissive power of an ideal black body, then from Kirchhoff\'s laws',[r'$a_\lambda=E_\lambda/e_\lambda$',r'$a_\lambda/e_\lambda=E_\lambda$',r'$e_\lambda/a_\lambda=E_\lambda$',r'$e_\lambda=E_\lambda/a_\lambda$'],3,'Kirchhoff’s law states eλ/aλ=Eλ at a given wavelength and temperature.'),
72:(r'A spherical body of area $A$, and emissivity $e=0.6$ is kept inside a black body. What is the rate at which energy is radiated per second at temperature $T$.',[r'$0.6\,\sigma AT^4$',r'$0.4\,\sigma AT^4$',r'$0.8\,\sigma AT^4$',r'$1.0\,\sigma AT^4$'],1,'The gross radiative emission is eσAT⁴=0.6σAT⁴; ambient absorption is not requested.'),
73:(r'Radius of two spheres of same material are 1 m & 4 m respectively and their temperature are $4\times10^3$ K and $2\times10^3$ K respectively. Then ratio of emitted energy of spheres per sec. will be-',['1:2','2:1','1:1','4:1'],3,'Radiation rate ∝r²T⁴; (1²/4²)×(4/2)⁴=1.'),
74:('Cooling rate of a sphere of 600 K at external environment (200 K) is R. When the temperature of sphere is reduced to 400 K then cooling rate of the sphere becomes :',[r'$\dfrac{3}{16}R$',r'$\dfrac{16}{3}R$',r'$\dfrac{9}{27}R$','None'],1,'Net radiative power ∝T⁴−T_env⁴; (400⁴−200⁴)/(600⁴−200⁴)=3/16.'),
75:("If temperature of ideal black body increased by 10%, then percentage increase in quantity of radiation emitted from it's surface will be :-",['10%','40%','46%','100%'],3,'Blackbody radiation ∝T⁴: (1.1)⁴−1=0.4641≈46%.'),
76:(r'The rectangular surface of area 8cm × 4 cm of a black body at a temperature of 127°C emits energy at the rate of $E$. If the length and breadth of the surface are each reduced to half of the initial value and the temperature is raised to 327°C, the rate of emission of energy will become.',[r'$\dfrac{3}{8}E$',r'$\dfrac{81}{16}E$',r'$\dfrac{9}{16}E$',r'$\dfrac{81}{64}E$'],4,'Area scales to 1/4; absolute temperature rises 400→600 K. Rate ratio=(1/4)(600/400)⁴=81/64.'),
77:('The thermal capacities of two bodies are in the ratio of 1:4. If the rate of loss of heat are equal for the two bodies under identical conditions of surroundings, then the ratio of rate of fall of temperature of the two bodies is :',['1:4','4:1','1:8','8:1'],2,'With equal heat-loss rates P and C₁:C₂=1:4, |dT₁/dt|:|dT₂/dt|=P/C₁:P/C₂=4:1.'),
78:(r'The original temperature of a black body is 727°C. Calculate temperature at which total radiant energy from this black body becomes double ($2^{1/4}=1.19$) :',['971 K','1190 K','2001 K','1458 K'],2,'727°C≈1000 K; doubling T⁴ requires T₂=2^(1/4)T₁=1190 K.'),
79:('Ratio of radius of curvature of cylindrical emitters of same material is 1:4 and their temperature are in ratio 2:1. Then ratio of amount of heat emitted by them is - (For Cylinder length = radius)',['2:1','1:1','4:1','1:4'],2,'Length proportional to radius makes cylinder emitting area ∝r²; (1/4)²×(2/1)⁴=1:1.'),
80:(r'Energy is being emitted from the surface of black body at 127°C at the rate of $1.0\times10^6\ \mathrm{J/s\,m^2}$. The temperature of black body at which the rate of energy is $16.0\times10^6\ \mathrm{J/s\,m^2}$ will be :',['754°C','527°C','254°C','508°C'],2,'16-fold rate requires twice the absolute temperature: 127°C≈400 K →800 K≈527°C.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][68:80]==sec['text_layer_key_candidate'][68:80]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==247 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==62
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(69,81)) and not(set(CARDS)&set(HELD))
 from pymupdf import open as open_pdf
 doc=open_pdf(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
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
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':9,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.9 EXCEPT HELD Q70; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n],
  'printed_key':g.PRINTED_KEYS[PDF][n-1],'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.9: {len(cards)} cards, Q70 held; production unverified')
if __name__=='__main__':main()
