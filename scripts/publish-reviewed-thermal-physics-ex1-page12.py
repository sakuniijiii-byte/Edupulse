#!/usr/bin/env python3
"""One-shot PDF p.12 Q103–113; split blackbody/gas-law chapters; hold Q111."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
THERM='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z10.json'
KINETIC='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z01.json'
REVIEW='pdf-thermal-physics-ex1-page12-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page12-chapter-manifest.json'
CODES={103:'HT0104',104:'HT0102',105:'HT0093',106:'HT0092',107:'HT0122',108:'HT0123',109:'HT0125',110:'HT0126',111:'HT0128',112:'HT0129',113:'HT0132'}
HELD={111:'The printed key doubles pressure when N doubles in a box. Volume is fixed by the box, but gas temperature is not specified. From PV=NkT, P doubles only if T stays fixed; a change in temperature changes the result. Hold the missing-temperature assumption rather than silently supplying it.'}
FIGS={
'104.1':('physics-thermal-properties-ex1-q104-opt1.png',(71,235,183,301),'4e0a3fae5912c783d9314bbe239d33f65b2c4f5b6373f750c4d012cf6467c5e0'),
'104.2':('physics-thermal-properties-ex1-q104-opt2.png',(183,235,296,301),'0a5106c5cc03005ec7ee5a5d7a2821b271f074d9f68a65854962d213af4b2a04'),
'104.3':('physics-thermal-properties-ex1-q104-opt3.png',(71,302,183,377),'9100b767383a47f6b4cc3b1617f85963a2b56d337805c2d13784acf665f756b0'),
'104.4':('physics-thermal-properties-ex1-q104-opt4.png',(183,302,296,377),'86efecbb09d611e9a928c40d04e490d8bbbfdb994db797fa2913710acce840d9'),
'113':('physics-kinetic-theory-ex1-q113-diagram.png',(391,619,486,664),'7645b69c1172be7b4f82fc00e5cfe18bd7eed5cbad83bf1ea87e14eb67cde7b4'),
'113.1':('physics-kinetic-theory-ex1-q113-opt1.png',(345,666,412,710),'21bae5b28251137381548b1821cd2cfd3a5844d9bc4144f732e76c19cd9097c2'),
'113.2':('physics-kinetic-theory-ex1-q113-opt2.png',(432,666,493,710),'696321546828c4d398cdfe7c3ec3f277ae8d87e5acb72ceff002eef9f27f02e7'),
'113.3':('physics-kinetic-theory-ex1-q113-opt3.png',(345,713,412,756),'0f454b534539d45c285b555584dfd1b537b3d11a761f10248d91d1c586778ed7'),
'113.4':('physics-kinetic-theory-ex1-q113-opt4.png',(432,713,493,756),'8b43fb6bc59d5f56d0d688b3c9dbdd8adcca65fd06ad42dbe2bcc12c0d17bc4a')}
CARDS={
103:(r'If $E$ is the total energy emitted by a body at a temperature $T$ K and $E_{\lambda\max}$ is the maximum spectral energy emitted by it at the same temperature, then-',[r'$E\propto T^4;\ E_{\lambda\max}\propto T^5$',r'$E\propto T^4;\ E_{\lambda\max}\propto T^{-5}$',r'$E\propto T^4;\ E_{\lambda\max}\propto T^4$',r'$E\propto T^5;\ E_{\lambda\max}\propto T^4$'],1,'Stefan–Boltzmann gives total E∝T⁴; the wavelength spectral maximum scales as T⁵ under Planck spectral distribution.'),
104:(r'Shown below are the black body radiation curves at temperatures $T_1$ and $T_2$ ($T_2>T_1$). Which of the following plots is correct :-',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],1,'A higher-temperature wavelength spectrum peaks at a smaller wavelength and has higher intensity throughout: ordered printed graph (1).'),
105:(r'Star $S_1$ emits maximum radiation of wavelength 420 nm and the star $S_2$ emits maximum radiation of wavelength 560 nm, what is the ratio of the temperature of $S_1$ and $S_2$ :',[r'$4/3$',r'$(4/3)^{1/4}$',r'$3/4$',r'$(3/4)^{1/2}$'],1,'Wien displacement gives T₁/T₂=λ₂/λ₁=560/420=4/3.'),
106:(r'Two spherical bodies A (radius 6 cm) and B (radius 18 cm) are at temperature $T_1$ and $T_2$ respectively. The maximum intensity in the emission spectrum of A is at 500 nm and in that of B is at 1500 nm. Considering them to be black bodies, what will be the ratio of the rate of total energy radiated by A to that of B ?',['9','6','12','3'],1,'Wien gives TA/TB=1500/500=3; Stefan gives PA/PB=(6/18)²×3⁴=9.'),
107:(r'Find the approximate number of molecules contained in a vessel of volume 7 litres at 0°C at $1.38\times10^5$ pascals',[r'$2.56\times10^{23}$',r'$3\times10^{23}$',r'$6\times10^{23}$',r'$4.8\times10^{23}$'],1,'N=PV/(kBT)=1.38×10⁵×0.007/(1.38×10⁻²³×273)≈2.56×10²³.'),
108:('A real gas behaves like an ideal gas if its',['pressure and temperature are both high','pressure and temperature are both low','pressure is high and temperature is low','pressure is low and temperature is high'],4,'At low pressure and high temperature, intermolecular interactions and finite molecular volume have less influence.'),
109:(r'Two gases of equal molar amount are in thermal equilibrium. If $P_a$, $P_b$ and $V_a$, $V_b$ are their respective pressures and volumes, then which relation is true:–',[r'$P_a\ne P_b,\ V_a=V_b$',r'$V_a=V_b,\ V_a\ne V_b$',r'$P_a/V_b=P_b/V_b$',r'$P_aV_a=P_bV_b$'],4,'Equal n and common equilibrium T give PaVa=PbVb=nRT. Preserve the contradictory printed option 2 and repeated Vb in option 3.'),
110:(r'Equal volume of $H_2$, $O_2$ and He gases are at same temperature and pressure. Which of these will have large number of molecules :-',[r'$H_2$',r'$O_2$','He','All the gases will have same number of molecules'],4,'Avogadro’s law: equal P, V and T imply equal particle counts regardless of gas species.'),
112:(r'An ideal gas mixture filled inside a balloon expands according to the relation $PV^{2/3}=\text{constant}$. The temperature inside the balloon is',['increasing','decreasing','constant','can’t be said'],1,'For fixed amount ideal gas, T∝PV∝V^(1/3) during expansion, hence rises.'),
113:('A cyclic process ABCA is shown in P–T diagram. When presented on P–V, it would',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,'AB is isobaric, BC is isothermal (curved down-right in P–V), CA is isochoric (vertical up); ordered graph (3) preserves the path and arrows.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][102:113]==sec['text_layer_key_candidate'][102:113]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==250 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==94 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==0
 assert all(not (D/f).exists() for f in (THERM,KINETIC,REVIEW,MANIFEST)) and THERM not in idx['files'] and KINETIC not in idx['files']
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert set(CARDS)|set(HELD)==set(CODES)==set(range(103,114)) and not(set(CARDS)&set(HELD))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for key,(name,box,digest_fig) in FIGS.items():
  raw=doc[11].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_fig and (R/'images/pdf-figures'/name).read_bytes()==raw
 existing=set();ids=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(x[0]) not in existing for x in CARDS.values())
 cards={THERM:[],KINETIC:[]};reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  assert answer==g.PRINTED_KEYS[PDF][n-1] and len(options)==len(set(options))==4 and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  chapter='Thermal Properties of Matter' if n<=106 else 'Kinetic Theory of Gases';bank=THERM if n<=106 else KINETIC
  figs=['pdf-figures/'+FIGS['113'][0]] if n==113 else []
  optfigs=[['pdf-figures/'+FIGS[f'{n}.{i}'][0]] for i in range(1,5)] if n in (104,113) else [[],[],[],[]]
  card={'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':12,'lockOrder':True,'img':figs,'optionImages':optfigs,
   'note':f'Exercise 1 · Q{n} · PDF p.12 · {CODES[n]}','pdfReviewComplete':False}
  cards[bank].append(card)
  reviews.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':chapter,'bank_file':bank,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':figs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 assert len(cards[THERM])==4 and len(cards[KINETIC])==6
 banks={f:{'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':('Thermal Properties of Matter' if f==THERM else 'Kinetic Theory of Gases'),
  'subject':'Physics','sourcePdf':PDF,'questions':qs} for f,qs in cards.items()}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.12 IN TWO CHAPTERS EXCEPT HELD Q111; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
  'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Kinetic Theory of Gases','reason':reason} for n,reason in HELD.items()},
  'transcription_digest_by_bank':{f:sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()) for f,qs in cards.items()},
  'figure_sha256':{key:entry[2] for key,entry in FIGS.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[THERM,KINETIC],
  'chapter_counts':{'Physics|Thermal Properties of Matter':4,'Physics|Kinetic Theory of Gases':6},
  'new_questions':10,'new_ordered_choices':40,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{key:'pdf-figures/'+entry[0] for key,entry in FIGS.items()},'production_verified':False}
 idx['files']=sorted(idx['files']+[THERM,KINETIC]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=4;idx['chapterCounts']['Physics|Kinetic Theory of Gases']=6
 for f,obj in (*banks.items(),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED PDF p.12: 4 Thermal Properties + 6 Kinetic Theory cards, 9 graphs; Q111 held; production unverified')
if __name__=='__main__':main()
