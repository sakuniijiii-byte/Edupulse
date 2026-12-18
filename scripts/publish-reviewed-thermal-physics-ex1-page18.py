#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics I PDF p.18, Q178–190; chapter split at Q185."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
KTG='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z07.json'
THERMO='physics-thermodynamics-allen-pdf-thermal-ex1z01.json'
REVIEW='pdf-thermal-physics-ex1-page18-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page18-chapter-manifest.json'
CODES={178:'HT0194',179:'HT0182',180:'HT0187',181:'HT0188',182:'HT0207',183:'HT0212',184:'HT0303',185:'HT0213',186:'HT0214',187:'HT0215',188:'HT0220',189:'HT0227',190:'HT0228'}
LEAD=r'Five moles of helium are mixed with two moles of hydrogen to form a mixture. Take molar mass of helium $M_1=4\mathrm{g}$ and that of hydrogen $M_2=2\mathrm{g}$. '
CARDS={
178:('On mixing 1 g mole of a monoatomic with 1 g mole of a diatomic gas the specific heat of mixture at constant volume will be :–',[r'$R$',r'$3R/2$',r'$2R$',r'$5R/2$'],3,'Molar Cv of the equal-mole mixture is (3R/2+5R/2)/2=2R.'),
179:(r'For hydrogen gas $c_P-c_V=a$ and for oxygen gas $c_P-c_V=b$ then the relation between $a$ and $b$ is (where $c_P$ & $c_V$ are gram specific heats)',[r'$a=16b$',r'$b=16a$',r'$a=b$','None of these'],1,'Mass-specific Cp−Cv=R/M; (R/2)/(R/32)=16.'),
180:(LEAD+'The equivalent molar mass of the mixture is',[r'$6\mathrm g$',r'$13\mathrm g/7$',r'$18\mathrm g/7$',r'$24\mathrm g/7$'],4,'(5×4+2×2)/(5+2)=24/7 grams per mole of mixture; the printed choices give g.'),
181:(LEAD+r'The equivalent value of $\gamma$ in the above question is',['1.59','1.53','1.56','none'],3,'Cv/R=5×3/2+2×5/2=12.5; Cp/R=12.5+7=19.5; γ=19.5/12.5=1.56.'),
182:(r'22 g of $CO_2$ at 27°C is mixed with 16 g of $O_2$ at 37°C. The temperature of the mixture is :– (At room temperature, degrees of freedom of $CO_2=7$ and degrees of freedom of $O_2=5$)',['31.16°C','27°C','37°C','30°C'],1,'Both amounts are half a mole. Weighted T=(7×300+5×310)/(7+5)=304.17 K≈31.16°C.'),
183:('Two moles of monoatomic gas are mixed with 1 mole of a diatomic gas. Then γ for the mixture is:',['1.4','1.55','1.62','1.67'],2,'Cv=(2×3/2+1×5/2)R=5.5R; Cp=8.5R, γ≈1.545≈1.55.'),
184:(r'If $c_p$ and $c_v$ denote the specific heats (per unit mass) of an ideal gas of molecular weight $M$, then :- where $R$ is the molar gas constant',[r'$c_p-c_v=R$',r'$c_p-c_v=R/M$',r'$c_p-c_v=MR$',r'$c_p-c_v=R/M^2$'],2,'Mayer relation per mole Cp−Cv=R; per unit mass divide by molar mass M.'),
185:('The first law of thermodynamics is based on :–',['Law of conservation of energy','Law of conservation of mechanical energy','Law of conservation of gravitational P.E.','None of the above'],1,'The first law states energy conservation for heat, work and internal energy.'),
186:('In a process, 500 calories of heat is given to a system and at the same time 100 joules of work is done on the system. The increase in the internal energy of the system is :-',['40 calories','1993 joules','2193 joules','82 calories'],3,'ΔU=Q+W_on≈500×4.186 J+100 J=2193 J.'),
187:('In a thermodynamic process pressure of a fixed mass of a gas is changed in such a manner that the gas releases 20 joules of heat and 8 joules of work was done on the gas. If the initial internal energy of the gas was 30 joules, then the final internal energy will be:-',['2 J','42 J','18 J','58 J'],3,'ΔU=−20 J+8 J=−12 J; Ufinal=18 J.'),
188:('1 kg of a gas does 20 kJ of work and receives 16 kJ of heat when it is expanded between two states. A second kind of expansion can be found between the same initial and final state which requires a heat input of 9 kJ. The work done by the gas in the second expansion is :',['32 kJ','5 kJ','–4 kJ','13 kJ'],4,'First path ΔU=16−20=−4 kJ; second path W_by=9−(−4)=13 kJ.'),
189:('If the heat of 110 J is added to a gaseous system and change in internal energy is 40 J, then the amount of external work done is :',['180 J','70 J','110 J','30 J'],2,'Using Q=ΔU+W_by, W_by=110−40=70 J.'),
190:(r'If amount of heat supplied is $Q$, work done is $W$ and change in internal energy is $mC_V\,dT$, then relation among them is. ($C_V$ = gram specific heat)',[r'$mC_V\,dT=Q+W$',r'$Q=W+mC_V\,dT$',r'$Q+mC_V\,dT=W$','None of these.'],2,'For work done by the gas, Q=ΔU+W=mCv dT+W.')
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==257 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==61 and idx['chapterCounts']['Physics|Thermodynamics']==0
 assert all(not (D/f).exists() for f in (KTG,THERMO,REVIEW,MANIFEST)) and not(set((KTG,THERMO))&set(idx['files']))
 assert set(CODES)==set(CARDS)==set(range(178,191))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 groups={'Kinetic Theory of Gases':[],'Thermodynamics':[]};reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  assert len(options)==len(set(options))==4 and answer==g.PRINTED_KEYS[PDF][n-1] and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  chapter='Kinetic Theory of Gases' if n<=184 else 'Thermodynamics'
  groups[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':18,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.18 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 assert [len(groups[x]) for x in groups]==[7,6]
 banks={}
 for chapter,file in [('Kinetic Theory of Gases',KTG),('Thermodynamics',THERMO)]:
  banks[file]={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,'subject':'Physics','sourcePdf':PDF,'questions':groups[chapter]}
 audit={'status':'LOCALLY PUBLISHED KINETIC THEORY AND THERMODYNAMICS PDF P.18; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[18],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{},'transcription_digest':sha(json.dumps(groups,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapters':{'Physics|Kinetic Theory of Gases':7,'Physics|Thermodynamics':6},
  'bank_files':[KTG,THERMO],'new_questions':13,'new_ordered_choices':52,'held_questions':[],
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[KTG,THERMO]);idx['chapterCounts']['Physics|Kinetic Theory of Gases']+=7;idx['chapterCounts']['Physics|Thermodynamics']+=6
 for f,obj in (*banks.items(),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal I p.18: seven Kinetic Theory, six Thermodynamics; production unverified')
if __name__=='__main__':main()
