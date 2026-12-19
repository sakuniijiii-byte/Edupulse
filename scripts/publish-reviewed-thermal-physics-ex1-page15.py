#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics Exercise I PDF p.15, Q138–151."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z04.json'
REVIEW='pdf-thermal-physics-ex1-page15-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page15-chapter-manifest.json'
CODES={138:'HT0163',139:'HT0165',140:'HT0166',141:'HT0167',142:'HT0168',143:'HT0169',144:'HT0170',145:'HT0171',146:'HT0172',147:'HT0173',148:'HT0174',149:'HT0175',150:'HT0176',151:'HT0177'}
HELD={141:'The printed key claims the Moon has no atmosphere because gas molecules have an rms speed greater than lunar escape speed. This condition is not true for all gases at ordinary lunar temperatures (e.g. N₂ rms speed at 300 K is roughly 517 m/s, below 2.38 km/s lunar escape speed). Escape involves a speed distribution and processes including sputtering; the Moon has a tenuous exosphere. The unconditional explanation is scientifically unreliable. Preserve printed key 1 and HT0167 without publishing.'}
CARDS={
138:(r'The rms velocity of $H_2$ is $2\times10^3\ \mathrm{m/s}$. What will be the rms velocity of $O_2$ molecules at the same temperature :-',[r'$10^3\ \mathrm{m/s}$','500 m/s',r'$0.5\times10^4\ \mathrm{m/s}$',r'$3\times10^3\ \mathrm{m/s}$'],2,'At fixed T, v_rms ∝ 1/√M; 2000×√(2/32)=500 m/s.'),
139:('The temperature at which root mean square velocity of molecules of helium is equal to root mean square velocity of hydrogen at N.T.P is-',['273°C','273 K','546°C','844 K'],1,'THe/MHe=TH₂/MH₂, so THe=273×(4/2)=546 K≈273°C.'),
140:('If the pressure of a gas is doubled at constant temperature, then the mean square velocity will become :-',['No change','double','Four times','None of the above'],1,'Mean square speed 3kT/m depends on gas species and temperature, not pressure.'),
142:('The speeds of 5 molecules of a gas (in arbitary units) are as follows 2,3,4,5,6. The root mean square speed for these moecules is -',['2.91','3.52','4.00','4.24'],4,'√[(2²+3²+4²+5²+6²)/5]=√18≈4.24; original source spellings retained.'),
143:('The root mean square speed of the molecules of a gas is :',['Independent of its pressure but directly proportional to its Kelvin temperature','Directly proportional to the square roots of both its pressure and its Kelvin temperature','Independent of its pressure but directly proportional to the square root of its Kelvin temperature','Directly proportional to both its pressure and its Kelvin temperature'],3,'For one gas species v_rms=√(3RT/M), so proportional to √T and independent of P at fixed T.'),
144:(r'At 0°C temperature root mean square speed of which of the following gases will be maximum:-',[r'$H_2$',r'$N_2$',r'$O_2$',r'$SO_2$'],1,'At the same T, H₂ has the smallest molar mass and the greatest rms speed.'),
145:(r'The root mean square speed of hydrogen molecules of an ideal hydrogen gas kept in a gas chamber is 3180 m/s. The pressure of the hydrogen gas is :- (Density of hydrogen gas = $8.99\times10^{-2}\ \mathrm{kg/m^3}$, 1 atmosphere = $1.01\times10^5\ \mathrm{N/m^2}$)',['1.0 atmosphere','1.5 atomsphere','2.0 atmosphere','3.0 atomsphere'],4,'P=ρ v_rms²/3=0.0899×3180²/3≈3.03×10⁵ Pa≈3.0 atmosphere.'),
146:('If the rms velocity of molecules of a gas in a container is doubled then the pressure will:-',['Become four times','Also get doubled','Be same','Become one half'],1,'For the same gas in the same rigid container, P=(1/3)ρ v_rms², so it quadruples.'),
147:(r'The root mean square velocity of a gas molecule of mass $m$ at a given temperature is proportional to –',[r'$m^0$',r'$m$',r'$\sqrt m$',r'$1/\sqrt m$'],4,'v_rms=√(3kT/m)∝m^(−1/2) at fixed T.'),
148:(r"$v_{rms}$, $v_{av}$ and $v_{mp}$ are root mean square, average and most probable speeds of molecules of a gas obeying Maxwell's velocity distribution. Which of the following statements is correct",[r'$v_{rms}<v_{av}<v_{mp}$',r'$v_{rms}>v_{av}>v_{mp}$',r'$v_{mp}<v_{rms}<v_{av}$',r'$v_{mp}>v_{rms}>v_{av}$'],2,'Maxwell speed ordering: v_mp=√(2kT/m)<v_av=√(8kT/(πm))<v_rms=√(3kT/m).'),
149:('If the r.m.s. velocity of hydrogen becomes equal to the escape velocity from the earth surface, then the temperature of hydrogen gas would be-',['1060 K','5030 K','8270 K',r'$10^4\ \mathrm K$'],4,'Using H₂ mass 3.34×10⁻²⁷ kg and v_escape≈11.2 km/s, T=mv²/(3k)≈1.0×10⁴ K.'),
150:(r'The pressure exerted by a gas is $P_0$. If the mass of molecules becomes half and their velocities become double, then pressure will become',[r'$P_0/2$',r'$P_0$',r'$2P_0$',r'$4P_0$'],3,'For fixed number density, kinetic-theory pressure ∝m⟨v²⟩: (1/2)×4=2.'),
151:(r'The root mean square (rms) speed of oxygen molecules $O_2$ at a certain temperature $T$ (absolute) is $v$. If the temperature is doubled and oxygen gas dissociates into atomic oxygen. The rms speed :',[r'becomes $v/\sqrt{2}$','remains v',r'becomes $\sqrt{2}v$','becomes 2v'],4,'T doubles while molecular mass halves, so rms speed doubles.')
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==254 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==29
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 assert set(CODES)==set(range(138,152))==set(CARDS)|set(HELD) and not (set(CARDS)&set(HELD))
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
   'sourcePage':15,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.15 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Kinetic Theory of Gases','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Kinetic Theory of Gases',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED KINETIC THEORY PDF P.15 EXCEPT HELD Q141; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Kinetic Theory of Gases','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Kinetic Theory of Gases',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Kinetic Theory of Gases']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Kinetic Theory I p.15: {len(cards)} cards; Q141 held; production unverified')
if __name__=='__main__':main()
