#!/usr/bin/env python3
"""One-shot source-reviewed Thermal Physics Exercise I PDF p.4, ten cells and graphs."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z03.json'
REVIEW='pdf-thermal-physics-ex1-page4-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page4-chapter-manifest.json'
CODES={19:'HT0021',20:'HT0022',21:'HT0023',22:'HT0025',23:'HT0026',24:'HT0027',25:'HT0028',26:'HT0029',27:'HT0030',28:'HT0031'}
FIGS={25:('physics-thermal-properties-ex1-q025-diagram.png',(386,73,483,145),'fe5e68a82f1dd0ea33c41f89b9acda10b7dbae3245ce17c87ab1df4b2c4a8739'),
      26:('physics-thermal-properties-ex1-q026-diagram.png',(350,324,502,449),'90f673d53cd04914474477e7dfdf1b9221b4f03df3ab6d34cbb2465ea84aacb4')}
CARDS={
19:('Two identical masses of 5 kg each fall on a wheel from a height of 10m. The wheel disturbs a mass of 2kg water, the rise in temperature of water will be :',['2.6°C','1.2°C','0.32°C','0.12°C'],4,'Two falling masses deliver 2×5×9.8×10=980 J; ΔT=980/(2×4200)=0.117°C≈0.12°C.'),
20:('A block of mass 2.5 kg is heated to temperature of 500°C and placed on a large ice block. What is the maximum amount of ice that can melt (approx.): [Specific heat for the body = 0.1 cal/g°C.]',['1 kg','1.5 kg','2 kg','2.5 kg'],2,'Cooling to 0°C yields 2500×0.1×500=125000 cal; divide by about 80 cal/g to get 1.56 kg, approximately 1.5 kg.'),
21:('1 kg of ice at – 10°C is mixed with 4.4 kg of water at 30°C. The final temperature of mixture is : (specific heat of ice = 2100 J/kg-k)',['2.3°C','4.4°C','5.3°C','8.7°C'],4,'Water cooling to 0°C releases 4.4×4200×30=554400 J; ice warming to 0°C and melting uses 21000+336000 J. Remainder 197400/(5.4×4200)=8.7°C.'),
22:('The latent heat for vapourisation for 1 g water is 536 cal. Its value in Joule/kg will be :-',[r'$2.25\times10^6$',r'$2.25\times10^3$','2.25','None of these'],1,'536 cal/g × 4.2 J/cal × 1000 g/kg = 2.25×10⁶ J/kg.'),
23:('If 10 g ice at 0°C is mixed with 10 g water at 20°C, the final temperature will be :-',['50°C','10°C','0°C','15°C'],3,'The water can release 200 cal cooling to zero; melting all the ice needs ≈800 cal. Ice remains, so final temperature is zero.'),
24:('420 joule of energy supplied to 10 g of water will raise its temperature by nearly :-',['1°C','4.2°C','10°C','42°C'],3,'ΔT=420 J/(10 g×4.2 J g⁻¹ °C⁻¹)=10°C.'),
25:('A solid material is supplied with heat at a constant rate. The temperature of material is changing with heat input as shown in the figure. What does slope DE represent.',['latent heat of liquid','latent heat of vapour','heat capacity of vapour','inverse of heat capacity of vapour'],4,'Slope DE is ΔT/ΔQ with temperature on the vertical axis and heat input horizontally: reciprocal of vapour heat capacity.'),
26:('The graph shown in the figure represent change in the temperature of 5 kg of a substance as it absorbs heat at a constant rate of 42 kJ min⁻¹. The latent heat of vapourazation of the substance is :',[r'$630\ \mathrm{kJ\,kg^{-1}}$',r'$126\ \mathrm{kJ\,kg^{-1}}$',r'$84\ \mathrm{kJ\,kg^{-1}}$',r'$12.6\ \mathrm{kJ\,kg^{-1}}$'],3,'Vapourization plateau at 125°C lasts from 20 to 30 min; L=(42 kJ/min×10 min)/5 kg=84 kJ/kg.'),
27:(r'A block of ice with mass $m$ falls into a lake. After impact, a mass of ice $m/5$ melts. Both the block of ice and the lake have a temperature of 0°C. If $L$ represents the heat of fusion, the minimum distance the ice fell before striking the surface is',[r'$L/(5g)$',r'$5L/g$',r'$gL/(5m)$',r'$mL/(5g)$'],1,'Set gravitational energy mgh equal to heat of fusion (m/5)L; h=L/(5g).'),
28:('10 g of ice at 0°C is kept in a calorimeter of water equivalent 10 g. How much heat should be supplied to the apparatus to evaporate the water thus formed? (Neglect loss of heat)',['6200 cal','7200 cal','13600 cal','8200 cal'],4,'Melt ice: 800 cal; warm 10 g water and calorimeter equivalent 10 g to 100°C: 2000 cal; vaporize 10 g: 5400 cal. Total ≈8200 cal.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][18:28]==sec['text_layer_key_candidate'][18:28]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==243 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==17
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)==set(CODES)==set(range(19,29))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for n,(name,box,digest_fig) in FIGS.items():
  raw=doc[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  fig=['pdf-figures/'+FIGS[n][0]] if n in FIGS else []
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':4,'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.4; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],'printed_key_pdf_page':25,
  'questions':reviews,'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):FIGS[n][2] for n in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'source_review_file':'data/'+REVIEW,
  'figure_files':{str(n):'pdf-figures/'+FIGS[n][0] for n in FIGS},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.4: {len(cards)} cards, two graphs; production unverified')
if __name__=='__main__':main()
