#!/usr/bin/env python3
"""One-shot Thermal Physics I PDF p.11 Q91–102; hold disputed Q94."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z09.json'
REVIEW='pdf-thermal-physics-ex1-page11-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page11-chapter-manifest.json'
CODES={91:'HT0095',92:'HT0096',93:'HT0099',94:'HT0106',95:'HT0078',96:'HT0079',97:'HT0080',98:'HT0082',99:'HT0097',100:'HT0108',101:'HT0112',102:'HT0115'}
HELD={94:'Printed key selects 9 min from a midpoint-average Newton cooling approximation: k≈(30/5)/(65−20), then t≈30/[k(45−20)]=9 min. But the stated Newton cooling law solved as an exponential gives 10 min exactly: the first 5 min halve T−20 (60→30); the second interval reduces it fourfold (40→10) and needs 10 min. No approximation is specified, and exact 10 min is not among the choices. Hold rather than silently key 9.'}
FIGS={'91.1':('physics-thermal-properties-ex1-q091-opt1.png',(73,135,184,214),'4a700390bfc0a5f6a569e8d7f97c17647cfdc02209477a523cebf4ddf08a9f01'),
'91.2':('physics-thermal-properties-ex1-q091-opt2.png',(184,135,294,214),'5a9417a46fc60a93cf8e7bce32033a0a92ec0e3d01140246040707f7344f55cf'),
'91.3':('physics-thermal-properties-ex1-q091-opt3.png',(73,214,184,294),'952e8acafcf2174974b323cc0e0ee749906de3fed3c0bb07ce7758e4b594c4b4'),
'91.4':('physics-thermal-properties-ex1-q091-opt4.png',(184,214,294,294),'1224120484445ccb4724b64df699580d06cc5fb7b6d2df2c779f96433457da7a'),
'95':('physics-thermal-properties-ex1-q095-diagram.png',(107,652,239,742),'566b6f15939ed072e5f9928da64ade64ee248bd3d2dc553f872e56d1b322b473')}
CARDS={
91:(r'A liquid in a beaker has temperature $\theta$ at time $t$ and $\theta_0$ is temperature of surroundings, then according to Newton\'s law of cooling, correct graph between $\log_e(\theta-\theta_0)$ and $t$ is:',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,'Since θ−θ₀=(θinitial−θ₀)e^(−kt), its natural logarithm is a straight line with negative slope: graph (3).'),
92:(r'A bucket full of hot water cools from 75°C to 70°C in time $T_1$, from 70°C to 65°C in time $T_2$ and from 65°C to 60°C in time $T_3$, then',[r'$T_1=T_2=T_3$',r'$T_1>T_2>T_3$',r'$T_1<T_2<T_3$',r'$T_1>T_2<T_3$'],3,'For the same 5°C drop, cooling slows as the body approaches room temperature; successive intervals increase.'),
93:(r'A body cools from 60°C to 50°C in 10 minutes. If the room temperature is 25°C and assuming Newton\'s cooling law holds good, temperature of the body at the end of next 10 minutes is :',['45°C','42.85°C','40°C','38.5°C'],2,'Excess over room temperature changes 35→25°C in 10 min; next excess is 25×(25/35)=17.857°C, giving 42.857°C.'),
95:(r'The $\nu_m$ – $T$ curve for a perfect black body is – ($\nu_m$ → frequency corresponding to maximum emission of radiation)',['A','B','C','D'],2,'Wien scaling gives ν_peak proportional to absolute T for the frequency spectrum; straight line B runs through the origin.'),
96:('Two stars appear to be red and blue, what is true about them -',['The red star is nearer','The blue star is nearer','The temperature of red star is more','The temperature of blue star is more'],4,'Bluer thermal emission indicates a higher effective surface temperature; color alone does not determine distance.'),
97:(r'The temperature of a furnace is 2324°C and the intensity is maximum in its radiation spectrum nearly at 12000 Å. If the intensity in the spectrum of a star is maximum nearly at 4800 Å, then the surface temperature of star is',['8400°C','7200°C','6219.5°C','5900°C'],3,'Wien displacement: Tstar=(2324+273)×(12000/4800)=6492.5 K≈6219.5°C.'),
98:('The colour of a star is an indication of its -',['Weight','Distance','Temperature','Size'],3,'For thermal star spectra, color tracks approximate surface temperature.'),
99:("The Wein's displacement law express relation between :-",['Wavelength corresponding to maximum energy and temperature.','Radiation energy and wavelength','Temperature and wavelength','Colour of light and temperature'],1,'Wien displacement specifically relates the wavelength of peak blackbody emission and absolute temperature via λmax T=constant.'),
100:(r'If $\lambda_m$ denotes the wavelength at which the radiation emission from a black body at a temperature $T$ K is maximum then :',[r'$\lambda_m\propto T$',r'$\lambda_m\propto T^2$',r'$\lambda_m\propto T^{-1}$',r'$\lambda_m\propto T^{-2}$'],3,'Wien displacement gives λmax T=constant, hence inverse proportionality.'),
101:('On increasing the temperature of a black body, wavelength for maximum emission.',['Shifts towards smaller wavelength','Shifts towards greater wavelength','Does not shift','Depends on the shape of source.'],1,'As T rises, λmax=b/T becomes smaller.'),
102:(r'A black body at 200 K is found to emit maximum energy at a wavelength 14 μm. When its temperature is raised to 1000 K, then wavelength at which maximum energy emitted is:',['14 μm','15 μm','2.8 μm','28 μm'],3,'Wien displacement: λ₂=14 μm×(200/1000)=2.8 μm.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][90:102]==sec['text_layer_key_candidate'][90:102]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==249 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==83
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)|set(HELD)==set(CODES)==set(range(91,103)) and not(set(CARDS)&set(HELD))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for key,(name,box,digest_fig) in FIGS.items():
  raw=doc[10].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  figs=['pdf-figures/'+FIGS['95'][0]] if n==95 else []
  optfigs=[['pdf-figures/'+FIGS[f'91.{i}'][0]] for i in range(1,5)] if n==91 else [[],[],[],[]]
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':11,'lockOrder':True,'img':figs,'optionImages':optfigs,
   'note':f'Exercise 1 · Q{n} · PDF p.11 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':figs,'ordered_option_figures':optfigs,
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.11 EXCEPT HELD Q94; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n],
  'printed_key':g.PRINTED_KEYS[PDF][n-1],'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{key:entry[2] for key,entry in FIGS.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{key:'pdf-figures/'+entry[0] for key,entry in FIGS.items()},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.11: {len(cards)} cards, five figures; Q94 held; production unverified')
if __name__=='__main__':main()
