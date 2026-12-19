#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics Exercise I PDF p.17, Q164–177."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z06.json'
REVIEW='pdf-thermal-physics-ex1-page17-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page17-chapter-manifest.json'
CODES={164:'HT0190',165:'HT0191',166:'HT0193',167:'HT0197',168:'HT0198',169:'HT0199',170:'HT0200',171:'HT0204',172:'HT0209',173:'HT0189',174:'HT0205',175:'HT0206',176:'HT0192',177:'HT0196'}
HELD={
166:'The printed key (1), P=2E/3, applies if E denotes translational kinetic energy per volume. The stem calls E the energy density of an ideal gas without specifying translational rather than total internal energy or the gas species. For a diatomic ideal gas with active rotations, P=2E/5 for total energy density. Preserve printed key 1 and HT0193 without publishing.',
174:'The printed key (4) says the specific heat of an ideal gas does not depend on temperature. This requires a calorically perfect fixed-degree-of-freedom approximation, not stated in the stem. Ideal gases with temperature-dependent vibrational/rotational mode occupancy have temperature-dependent heat capacities. Preserve printed key 4 and HT0205 without publishing.',
175:'The printed key (3) says a gas specific heat can take any value between zero and infinity. Process-specific heat capacity δQ/dT may also be negative (and is undefined where dT=0). The stem supplies no process or restriction to positive values. Preserve printed key 3 and HT0206 without publishing.'}
CARDS={
164:(r'The total kinetic energy of 1 mole of $N_2$ at 27°C will be approximately :-',['1500 J','1500 calorie','1500 kilo calorie','1500 erg.'],2,'For ordinary-temperature diatomic N₂ with 5 active degrees, E=(5/2)RT≈6.24 kJ≈1490 cal.'),
165:('Mean kinetic energy (or average energy) per gm. molecule of a monoatomic gas is given by :',[r'$3RT/2$',r'$kT/2$',r'$RT/3$',r'$3kT/2$'],1,'A gram-molecule is one mole; monatomic mean translational energy per mole is 3RT/2.'),
167:(r'If the total number of $H_2$ molecules is double that of the $O_2$ molecules then ratio of total kinetic energies of $H_2$ to that of $O_2$ at 300 K is :',['1 : 1','1 : 2','2 : 1','1 : 16'],3,'At equal temperature, each diatomic molecule has the same mean kinetic energy in the standard molecular model; total energy scales with molecule count.'),
168:('At which of the following temperature any gas has average moleculer kinetic energy double that of at 20°C',['40°C','80°C','313°C','586°C'],3,'20°C=293 K; doubling absolute T gives 586 K=313°C. Source spelling retained.'),
169:('When temperature is increased from 0°C to 273°C, what will be the ratio of final to initial the average kinetic energy of molecules ?',['1','3','4','2'],4,'Mean translational energy ∝ Kelvin temperature; 546/273=2.'),
170:('The kinetic energy associated with per degree of freedom of a molecule is -',[r'$\tfrac12 MC_{rms}^{2}$',r'$kT$',r'$kT/2$',r'$3kT/2$'],3,'Classical equipartition assigns kT/2 mean energy to each quadratic degree of freedom.'),
171:(r'For a diatomic gas, change in internal energy for unit change in temperature at constant pressure and volume is $U_1$ and $U_2$ respectively then $U_1:U_2$ is :',['5 : 3','7 : 5','1 : 1','5 : 7'],3,'U is a state function; for the same gas amount and temperature change, ΔU does not depend on whether pressure or volume was held constant.'),
172:('Oxygen and hydrogen gases are at temperature T. Then average K.E of each molecule of oxygen gas is equal to how many times of average K.E. of each molecule of hydrogen gas :-',['16 times','8 times','Equal','1/16 times'],3,'At equal T, mean translational energy per molecule is 3kT/2 regardless of species.'),
173:(r'Two monoatomic ideal gas at temperature $T_1$ and $T_2$ are mixed. There is no loss of energy. If the mass of molecules of the two gases are $m_1$ and $m_2$ and number of their molecules are $n_1$ and $n_2$ respectively, then temperature of the mixture will be :',[r'$(T_1+T_2)/(n_1+n_2)$',r'$T_1/n_1+T_2/n_2$',r'$(n_2T_1+n_1T_2)/(n_1+n_2)$',r'$(n_1T_1+n_2T_2)/(n_1+n_2)$'],4,'Conservation of 3nkT/2 gives n₁T₁+n₂T₂=(n₁+n₂)Tmix; molecular masses cancel.'),
176:(r"Relation between the ratio of specific heats ($\gamma$) of gas and degree of freedom '$f$' will be",[r'$\gamma=f+2$',r'$1/\gamma=1/f+1/2$',r'$f=2/(\gamma-1)$',r'$f=2(\gamma-1)$'],3,'For a classical ideal gas with f active quadratic degrees, Cv=fR/2 and γ=1+2/f.'),
177:(r'For a gas $R/C_V=0.67$. This gas is made up of molecules which are :',['Diatomic','Mixture of diatomic and polyatomic molecules','Monoatomic','Polyatomic'],3,'Cv≈R/0.67≈3R/2, characteristic of a monatomic ideal gas.')
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==256 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==50
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 assert set(CODES)==set(range(164,178))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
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
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Kinetic Theory of Gases','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':17,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.17 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Kinetic Theory of Gases','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Kinetic Theory of Gases',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED KINETIC THEORY PDF P.17 EXCEPT THREE HELD QUESTIONS; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n],
   'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Kinetic Theory of Gases','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Kinetic Theory of Gases',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Kinetic Theory of Gases']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Kinetic Theory I p.17: {len(cards)} cards; three held; production unverified')
if __name__=='__main__':main()
