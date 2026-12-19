#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics I PDF p.22, Q219–227; hold Q221/Q224."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z05.json'
REVIEW='pdf-thermal-physics-ex1-page22-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page22-chapter-manifest.json'
CODES={219:'HT0240',220:'HT0241',221:'HT0243',222:'HT0244',223:'HT0253',224:'HT0254',225:'HT0255',226:'HT0256',227:'HT0257'}
FIGURE=((86,536,290,615),'4ce7619a273c3d89021b1132bb835bb9a8cd04d14d81cf3f33a2f2b8baacc564')
HELD={
221:'The printed graph shows both candidate P–V paths turning upward as volume increases. For a stable gas, isothermal and ordinary adiabatic expansion curves through the shown state both have pressure decreasing as volume increases (positive compressibility); labeling either U-shaped path adiabatic is not justified by the stated conditions. The printed key selects B, but the graph/description conflict. Preserve key 2 and HT0243 without publishing.',
224:'The printed −33°C follows by applying the reversible ideal-gas adiabatic relation from 2 atm to 1 atm with γ=1.5. A suddenly bursting tyre is uncontrolled, irreversible open-system discharge; its gas does not undergo a specified quasi-static reversible expansion with a single final equilibrium temperature. Without an explicit approximation/process model the final temperature cannot be determined this way. Preserve printed key 1 and HT0254 without publishing.'}
CARDS={
219:(r'An ideal gas at 27°C is compressed adiabatically to $8/27$ of its original volume. If $\gamma=5/3$, then the rise in temperature is:-',['450 K','375 K','675 K','405 K'],2,'For a reversible adiabat TV^(γ−1)=constant: T₂=300×(27/8)^(2/3)=675 K; rise=375 K.'),
220:(r'For monoatomic gas the relation between pressure of a gas and temperature $T$ is given by $P\propto T^C$. Then value of $C$ will be : (For adiabatic process)',[r'$5/3$',r'$2/5$',r'$3/5$',r'$5/2$'],4,'For a monatomic ideal gas γ=5/3, and P∝T^(γ/(γ−1))=T^(5/2).'),
222:('In the following figures, four curves A, B, C, D are shown the curves are :–',['Isothermal for A and B while adiabatic for C and D','Isothermal for A and C while adiabatic for B and D','Isothermal for A and D','Adiabatic for A and C while isothermal for B and D'],2,'From a common initial state, an adiabatic expansion is steeper and lies below an isotherm: dashed A/solid C are isothermal, solid B/dashed D adiabatic.'),
223:("When a gas is adiabatically compressed then it's temperature increase because :–",['Work done is zero','Internal energy is increased','Heat is supplied to it','No change in pressure'],2,'Work done on a gas with Q=0 raises internal energy and temperature.'),
225:('Specific heat of a gas undergoing adiabatic change is :',['Zero','Infinite','Positive','Negative'],1,'Along an adiabatic process δQ=0; process heat capacity δQ/dT is zero when dT is nonzero.'),
226:(r'A quantity of air ($\gamma=1.4$) at 27°C is compressed suddenly, the temperature of the air system will :',['Fall','Rise','Remain unchanged','First rise and then fall'],2,'Rapid compression with negligible heat exchange increases internal energy and temperature.'),
227:('A gas speciman in one vessel is expanded isothermally to double its volume and a simillar specimen in the second vessel is expanded adiabatically the same extent, then :',['In the second vessel, both pressure and work done are more','In the second vessel, pressure in more, but the work done is less.','In the first vessel, both pressure & work done are more.','In the first vessel, pressure is more, but work done is less'],3,'For matched starting state and V doubling, the isotherm lies above the adiabat, so final P and ∫P dV are both greater in the first vessel; source spellings retained.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
FIG='pdf-figures/physics-thermodynamics-ex1-q222-curves.png'
def main():
 source=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(s for s in source['sections'] if s['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==262 and idx['chapterCounts']['Physics|Thermodynamics']==31
 assert set(CODES)==set(range(219,228))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 box,figdigest=FIGURE;raw=doc[21].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
 assert sha(raw)==figdigest and (R/'images'/FIG).read_bytes()==raw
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
  figs=[FIG] if n==222 else []
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermodynamics','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':22,'lockOrder':True,'img':figs,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.22 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':22,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Thermodynamics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':figs,
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermodynamics',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMODYNAMICS PDF P.22 EXCEPT TWO HELD QUESTIONS; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[22],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':22,'publisher_code':CODES[n],
   'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Thermodynamics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{'222':figdigest},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermodynamics',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{'222':FIG},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermodynamics']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermodynamics I p.22: seven cards, Q222 curves, Q221/Q224 held; production unverified')
if __name__=='__main__':main()
