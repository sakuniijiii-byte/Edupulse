#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics I PDF p.21, Q208–218; three holds."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z04.json'
REVIEW='pdf-thermal-physics-ex1-page21-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page21-chapter-manifest.json'
CODES={208:'HT0263',209:'HT0252',210:'HT0258',211:'HT0264',212:'HT0236',213:'HT0234',214:'HT0249',215:'HT0250',216:'HT0235',217:'HT0237',218:'HT0239'}
FIGURES={
1:((328,118,405,161),'ee345738c8c40f1f3ce24750ef2e12000768690acbb936a6d6b77e9d34eea456'),
2:((445,118,522,161),'2398b3e89fe7a1df3def20ace92932786e819f345f6769965f64398a268ddddd'),
3:((328,164,405,211),'ad2a44ad55f369b2031c77e74e569915ef390b907e6e81a9c6b16707d5364516'),
4:((445,164,522,211),'38ef08404b82dd1b14b76a43dd222d702bbf453788d7202e5e700ba25f2b73d6')}
HELD={
216:'The printed 1.4×10^5 Pa assumes γ=7/5 for a rigid diatomic gas with two active rotations and no vibrational modes. The stem gives atmospheric pressure but no temperature or mode restriction; adiabatic bulk modulus γP varies with γ. Preserve printed key 4 and HT0235 without silently supplying that approximation.',
217:'The printed choice O₂ then He assumes γ(O₂)=7/5 and γ(He)=5/3, giving the helium curve the greater steepness. No temperature or inactive-vibration condition is supplied; molecular heat capacities and γ of O₂ vary with temperature. Species alone do not universally fix these adiabatic curves. Preserve printed key 2 and HT0237, with the graph in the source PDF, not a live card.',
218:'The printed choice ΔP/P=−γΔV/V follows from differentiating PV^γ=constant and is an infinitesimal or first-order relation. For a finite adiabatic expansion the exact change is P₂/P₁=(V₁/V₂)^γ, not the displayed linear formula. No small-change qualification appears in the stem. Preserve printed key 3 and HT0239 without publishing.'}
CARDS={
208:(r'The volume of a gas expands by $0.25\ \mathrm{m^3}$ at a constant pressure of $10^3\ \mathrm{N/m^2}$. The work done is equal to',['2.5 erg','250 J','250 W','250 N'],2,'W=PΔV=1000×0.25=250 J.'),
209:('The specific heat of a gas at constant pressure is more than that of the same gas at constant volume because :-',['Work is done in the expansion of gas at constant pressure','Work is done in the expansion of the gas at contant volume','The molecular attraction incrcase under constant pressure','The vibration of molecules increases under constant pressure'],1,'At constant P part of the heat input does expansion work; source misspellings in choices retained.'),
210:("If an ideal gas is compressed during isothermal process then :-",['No work is done against gas','heat is rejected by gas',"It's internal energy will increase",'Pressure does not change'],2,'Ideal-gas internal energy depends only on T; during isothermal compression work done on gas is removed as heat.'),
211:('The process in which the heat given to a system is completely transformed into work is for ideal gas :–',['Isobaric process','Isometric process','Isothermal process','Adiabatic process'],3,'In isothermal expansion of ideal gas ΔU=0, so Q=W_by.'),
212:(r'A given quantity of an ideal gas is at pressure $P$ and absolute temperature $T$. The isothermal bulk modulus of the gas is :',[r'$2P/3$',r'$P$',r'$3P/2$',r'$2P$'],2,'PV=constant gives K_T=−V(dP/dV)_T=P.'),
213:(r'Which of the following graphs correctly represents the variation of $\beta=-(dV/dP)/V$ with $P$ for an ideal gas at constant temperature?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],1,'For PV=constant, −(dV/dP)/V=1/P, the decreasing hyperbola shown as printed option (1).'),
214:(r'Pressure-temperature relationship for an ideal gas undergoing adiabatic change is ($\gamma=C_P/C_V$)',[r'$PT^{\gamma}=\mathrm{constant}$',r'$PT^{-1+\gamma}=\mathrm{constant}$',r'$PT^{1-\gamma}=\mathrm{constant}$',r'$P^{1-\gamma}T^{\gamma}=\mathrm{constant}$'],4,'Adiabatic PV^γ=constant combined with ideal-gas law gives T^γP^(1−γ)=constant.'),
215:('The value of internal energy in an adiabatic process :-',['Remains unchanged','Only increases','Only diminishes','May diminish and may also increase'],4,'Adiabatic compression raises U; adiabatic expansion lowers U.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def ref(i):return f'pdf-figures/physics-thermodynamics-ex1-q213-opt{i}.png'
def main():
 source=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(s for s in source['sections'] if s['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==261 and idx['chapterCounts']['Physics|Thermodynamics']==23
 assert set(CODES)==set(range(208,219))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 for i,(box,figdigest) in FIGURES.items():
  raw=doc[20].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==figdigest and (R/'images'/ref(i)).read_bytes()==raw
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
  opts=[[ref(i)] for i in range(1,5)] if n==213 else [[],[],[],[]]
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermodynamics','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':21,'lockOrder':True,'img':[],'optionImages':opts,
   'note':f'Exercise 1 · Q{n} · PDF p.21 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':21,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Thermodynamics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':[],
   'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermodynamics',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMODYNAMICS PDF P.21 EXCEPT THREE HELD QUESTIONS; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[21],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':21,'publisher_code':CODES[n],
   'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Thermodynamics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(i):FIGURES[i][1] for i in FIGURES},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermodynamics',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{str(i):ref(i) for i in FIGURES},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermodynamics']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermodynamics I p.21: eight cards, four ordered graph options, three held; production unverified')
if __name__=='__main__':main()
