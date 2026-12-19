#!/usr/bin/env python3
"""One-shot rendered-print review: Thermal Exercise I p.14, Q126–137."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z03.json'
REVIEW='pdf-thermal-physics-ex1-page14-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page14-chapter-manifest.json'
CODES={**{n:f'HT{n+21:04}' for n in range(126,132)},132:'HT0154',133:'HT0157',134:'HT0158',135:'HT0160',136:'HT0161',137:'HT0162'}
FIG='pdf-figures/physics-kinetic-theory-ex1-q132-pv.png';FIG_DIGEST='af167115a5a1c63c78ba6141bb5e4b79c738f4e40210062e959b258e5d774e7e';BOX=(390,89,480,151)
CARDS={
126:('Hydrogen and helium gases of volume V at same temperature T and same pressure P are mixed to have same volume V. The resulting pressure of the mixture will be :',[r'$P/2$',r'$P$',r'$2P$','Depending on the relative mass of the gases'],3,'Each starting V contains PV/kT particles; the combined 2PV/kT in final V gives 2P.'),
127:('The equation of state for 5g of oxygen at a pressure P and temperature T occupying a volume V, will be :– (where R is the gas constant)',[r'$PV=5RT$',r'$PV=(5/2)RT$',r'$PV=(5/16)RT$',r'$PV=(5/32)RT$'],4,'O₂ molar mass 32 g/mol; n=5/32 mol.'),
128:('In kinetic theory of gases, it is assumed that molecules :-',['Have same mass but can have different volume','Have same volume but masses can be different','Have both mass and volume different','Have same mass but negligible volume'],4,'An ideal gas of one species has equal molecular masses and negligible molecular volume.'),
129:(r"The volume of an ideal gas is $V$ at pressure $P$ and temperature $T$. The mass of each molecule of the gas in $m$. The density of gas will be :- ($K$ is Boltzmann's constant)",[r'$mKT$',r'$Pm/KT$',r'$P/KTV$',r'$P/KT$'],2,'N/V=P/(kBT), so mass density is mP/(kBT).'),
130:('The thermodynamic variables of a jar filled with gas A are P, V and T and another jar B filled with another gas are 2P, V/4 and 2T, where the symbols have their usual meaning. The ratio of the number of molecules of jar A to those of jar B is :',['4 : 1','2 : 1','1 : 2','1 : 1'],1,'NA=PV/kT and NB=(2P)(V/4)/(k2T)=PV/(4kT).'),
131:('At N.T.P. volume of a gas is changed to one fourth volume, at constant temperature then the new pressure will be :',['2 atm.',r'$2^{5/3}$ atm.','4 atm.','1 atm.'],3,'At constant T, P₂/P₁=V₁/V₂=4; at NTP P₁=1 atm.'),
132:('Find the correct relation in given P-V diagram :',[r'$T_1=T_2$',r'$T_1>T_2$',r'$T_1<T_2$',r'$T_1\lesssim T_2$'],3,'At the same V the higher isotherm has higher P and thus higher T: T₂>T₁.'),
133:('The root mean square velocity of the molecules of an ideal gas is :-',[r'$\sqrt{RT/M_w}$',r'$\sqrt{3RT/M_w}$',r'$\sqrt{3RTM_w}$',r'$\sqrt{RT/(3M_w)}$'],2,'v_rms=√(3RT/Mw) when Mw is in consistent molar-mass units.'),
134:('At constant pressure hydrogen is having temperature of 327°C. Till what temperature it is to be cooled so that the rms velocity of its molecules becomes half of the earlier value :-',['–123°C','123°C','–100°C','0°C'],1,'v_rms∝√T: 600 K/4=150 K≈−123°C.'),
135:(r'Two containers of same volume are filled with atomic Hydrogen and Helium respectively at 1 and 2 atm pressure. If the temperature of both specimen are same then average speed $\langle C_H\rangle$ for hydrogen atoms will be -',[r'$\langle C_H\rangle=\sqrt{2}\langle C_{He}\rangle$',r'$\langle C_H\rangle=\langle C_{He}\rangle$',r'$\langle C_H\rangle=2\langle C_{He}\rangle$',r'$\langle C_H\rangle=\langle C_{He}\rangle/2$'],3,'At equal T, mean speed∝1/√m; helium atoms have mass about four times atomic H.'),
136:('The r.m.s. speed of a gas molecule is 300 m/s. Calculate the r.m.s. speed if the molecular weight is doubled while the temperature is halved-',['300 m/s','150 m/s','600 m/s','75 m/s'],2,'Speed ratio √[(T/2)/(2M)÷(T/M)]=1/2.'),
137:('The root mean square velocity of hydrogen molecules at 300 K is 1930 m/s. Then the r.m.s. velocity of oxygen molecules at 1200 K will be :',['482.5 m/s','965.0 m/s','1930 m/s','3860 m/s'],2,'vO₂/vH₂=√[(1200/300)×(2/32)]=1/2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF);digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 gspec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(gspec);gspec.loader.exec_module(g)
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==len(sec['text_layer_key_candidate'])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==253 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==17
 assert set(CODES)==set(CARDS)==set(range(126,138)) and all(not(D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 png=doc[13].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*BOX),alpha=False).tobytes('png');assert sha(png)==FIG_DIGEST and (R/'images'/FIG).read_bytes()==png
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
  figs=[FIG] if n==132 else []
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Kinetic Theory of Gases','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':14,'lockOrder':True,'img':figs,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.14 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Kinetic Theory of Gases','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':figs,'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Kinetic Theory of Gases','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED KINETIC THEORY PDF P.14; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{'132':FIG_DIGEST},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Kinetic Theory of Gases','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':[],'source_review_file':'data/'+REVIEW,
  'figure_files':{'132':FIG},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Kinetic Theory of Gases']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Kinetic Theory I p.14: {len(cards)} cards, Q132 figure; production unverified')
if __name__=='__main__':main()
