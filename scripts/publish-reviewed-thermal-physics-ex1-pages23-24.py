#!/usr/bin/env python3
"""Rendered-print transcription of Thermal Exercise I PDF pp.23–24 (Q228–245)."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z06.json'
REVIEW='pdf-thermal-physics-ex1-pages23-24-source-review.json';MANIFEST='pdf-thermal-physics-ex1-pages23-24-chapter-manifest.json'
CODES=dict(zip(range(228,246),'HT0259 HT0261 HT0265 HT0266 HT0267 HT0269 HT0271 HT0233 HT0245 HT0247 HT0272 HT0309 HT0277 HT0278 HT0279 HT0275 HT0285 HT0292'.split()))
# Independently compared to the rendered source. Coordinates in PDF points; SHA-256 protects the source crops.
FIGURES={
 'q231-paths':(23,(124,526,218,615),'14d97dbc00c4df331703b660ebe818be4257d096ea1288aa18b70410656651e6'),
 'q234-processes':(23,(369,240,481,318),'59ee859f9660e178da50ea263a81fff610ad725304c05d10a64bc786f1d70444'),
 'q238-container':(24,(125,334,215,392),'3c4eac2ee9f20d8b396bbbdd2d8fb80bb76f357fad664bc46760908be415b3f3'),
 'q239-opt1':(24,(88,573,166,655),'9ce42544187f994626497dde49a23a66e293dc6b0e859729fc2aa24aad011ca5'),
 'q239-opt2':(24,(207,573,276,655),'38f1f2625705dcf4261d8e30140ad2735cf2e3c73baf36871f24cf777e045afe'),
 'q239-opt3':(24,(88,656,166,741),'fa333aba5066b5eae46c5fe1bc43ead70afa4be6ca70f189aa3eb8a1a7d89fc2'),
 'q239-opt4':(24,(198,656,276,741),'4d08188abec46d2ad25607d26b6d259c93cf41e23ff011788ca3373d532f8653'),
 'q240-carnot':(24,(371,124,479,226),'6fb707271a4638891f6493a07db7d7d2b7035d5497ea82db84bdae5b550c53f8'),
}
def fig(name):return 'pdf-figures/physics-thermodynamics-ex1-'+name+'.png'
HELD={232:'The stem asks which quantity remains constant in an adiabatic process and keys (3) “total heat content of the system”. Adiabatic means zero heat transfer, δQ=0, not constant internal energy or total heat content; heat is not a state quantity. During compression/expansion the internal energy can change by work. No scientifically valid choice as worded; retain printed key 3 and HT0267 without publishing.'}
# Rendered-source stems and choices; final integer is independently checked against the answer grid on PDF p.25.
CARDS={
228:('Graphs between P–V diagram for isothermal and adiabatic processes are drawn; the relation between their slopes will be:',['Slope of adiabatic curve = γ (slope of isothermal curve)','Slope of isothermal curve = γ (slope of adiabatic curve)','Slope of isothermal curve = slope of adiabatic curve','Slope of adiabatic curve = γ² (slope of isothermal curve)'],1,'At the same P,V, isotherm dP/dV=−P/V and reversible adiabat dP/dV=−γP/V; their signed slopes have ratio γ.'),
229:('One mole ideal gas is compressed adiabatically at 27°C. Its temperature becomes 102°C. The work done in this process will be: (γ = 1.5)',['−625 J','625 J','1245 J','−1245 J'],4,'Work by gas W=−ΔU=−nRΔT/(γ−1)=−(8.3)(75)/0.5≈−1245 J; work on gas would have the opposite sign.'),
230:(r'The volume of a poly-atomic gas ($\gamma=4/3$) is compressed adiabatically to $1/8$ of the original volume. If the original pressure of the gas is $P_0$, the new pressure will be:',['8 P₀','16 P₀','6 P₀','2 P₀'],2,'PV^γ=constant gives P₂/P₀=8^(4/3)=16 for a reversible adiabat.'),
231:('During isothermal, isobaric and adiabatic processes, work done for same change in volume will be maximum for:',['Isothermal','Isobaric','Adiabatic','None of the above'],2,'For the drawn expansion from a common starting point to a common final volume, the horizontal isobar A is above isothermal B and adiabatic C, so its ∫P dV is greatest.'),
233:(r'An ideal gas undergoes an adiabatic change in volume ($V$) with pressure ($P$). Then:',[r'$P^\gamma V$ = constant',r'$P V^\gamma$ = constant',r'$(PV)^\gamma$ = constant',r'$PV$ = constant'],2,'For a reversible ideal-gas adiabatic change, PV^γ is constant; option 1 in print is P^γ V, with the exponent on P rather than V.'),
234:('A gas is expanded from volume V₁ to volume V₂ in three processes, shown in the figure. If Uₐ, Uᵦ, U꜀ and Uᴅ represent the internal energies of the gas in states A, B, C and D respectively, which of the following is not correct?',['Uᵦ − Uₐ > 0','U꜀ − Uₐ = 0','Uᴅ − Uₐ < 0','Uᵦ = U꜀ = Uᴅ'],4,'At V₂, B is hotter than A, C has the same temperature as A (isothermal), D is colder (adiabatic), so their internal energies cannot all be equal.'),
235:('Monoatomic, diatomic and triatomic gases whose initial volume and pressure are same, are compressed till their volume becomes half the initial volume.',['If the compression is adiabatic then monoatomic gas will have maximum final pressure.','If the compression is adiabatic then triatomic gas will have maximum final pressure.','If the compression is adiabatic then their final pressure will be same.','If the compression is isothermal then their final pressure will be different.'],1,'For adiabatic compression P₂=P₁2^γ; monatomic γ=5/3 exceeds the common diatomic/triatomic values. Isothermal final pressure would be the same for all.'),
236:('Equal volumes of a perfect gas are compressed to half of their initial volumes. The first is brought about by isothermal process and the second by adiabatic process then:',['Both temperature and pressure will increase in the isothermal process.','In the isothermal process, the temperature will decrease and pressure will increase.','Both temperature and pressure will increase in adiabatic process.','In the adiabatic process, the temperature will decrease and pressure will increase.'],3,'For adiabatic compression of an ideal gas, T V^(γ−1) and P V^γ are constant, so T and P both increase; isothermal T stays fixed.'),
237:(r'One mole of an ideal gas at temperature $T_1$ expands according to the law $P/V^2=a$ (constant). The work done by the gas till temperature of gas becomes $T_2$ is:',[r'$\frac{1}{2}R(T_2-T_1)$',r'$\frac{1}{3}R(T_2-T_1)$',r'$\frac{1}{4}R(T_2-T_1)$',r'$\frac{1}{5}R(T_2-T_1)$'],2,'P=aV², PV=RT=aV³ and W=∫aV²dV=(a/3)ΔV³=R(T₂−T₁)/3.'),
238:('A closed container is fully insulated from outside. One half of it is filled with an ideal gas X separated by a plate P from the other half Y which contains a vacuum as shown in figure. When P is removed, X moves into Y. Which of the following statements is correct?',['No work is done by X','X decreases in temperature','X increases in internal energy','X doubles in pressure'],1,'Free expansion into vacuum has zero external pressure, W=0; insulation gives Q=0 and for an ideal gas ΔU=0.'),
239:('One mole of an ideal gas goes from an initial state A to final state B via two processes. It firstly undergoes isothermal expansion from volume V to 3V and then its volume is reduced from 3V to V at constant pressure. The correct P–V diagram representing the two processes is:',['Diagram (1)','Diagram (2)','Diagram (3)','Diagram (4)'],2,'Isothermal expansion traces a curved decreasing P from A at V to 3V, then a horizontal leftward isobar to B at V; only ordered diagram (2) shows both.'),
240:('In the given graph the isothermal curves are:',['AB and CD','AB and AD','AD and BC','BC and CD'],1,'In the depicted Carnot cycle, the flatter AB and CD are respectively the hot and cold isothermal paths; BC and DA are steeper adiabats.'),
241:('In the above question, the curve for which the heat is absorbed from the surroundings is:',['AB','BC','CD','DA'],1,'The preceding shared Carnot-cycle graph is retained here: AB is isothermal expansion at the hot reservoir and absorbs heat; BC/DA are adiabatic, CD rejects heat.'),
242:('A carnot engine shows efficiency of 40% on taking energy at 500 K. To increase the efficiency to 50%, at what temperature it should take energy?',['400 K','700 K','600 K','800 K'],3,'η=1−Tc/Th. The unchanged sink is Tc=0.6×500=300 K; Th for η=0.5 is 300/0.5=600 K.'),
243:('A Carnot engine takes 3 × 10⁶ cal of heat from reservoir at 627°C and gives it to a sink at 27°C. Then work done by the engine is',['4.2 × 10⁶ J','8.4 × 10⁶ J','16.8 × 10⁶ J','zero'],2,'Th≈900 K, Tc≈300 K, η=2/3; Qh=3×10⁶ cal≈12.6×10⁶ J, so W≈8.4×10⁶ J.'),
244:('A refrigerator works between temperature −10°C and 27°C, the coefficient of performance is:',['7.1','1','8.1','15.47'],1,'Ideal refrigerator COP=Tc/(Th−Tc)=263/37≈7.1; the printed key assumes reversible Carnot operation.'),
245:(r'The $(W/Q)$ of a carnot-engine is $1/6$; now the temperature of sink is reduced by 62°C, then this ratio becomes twice; therefore the initial temperature of the sink and source are respectively:',['33°C, 67°C','37°C, 99°C','67°C, 33°C','97 K, 37 K'],2,'Tc/Th=5/6 initially and (Tc−62 K)/Th=2/3 afterward. Thus Th=372 K (99°C), Tc=310 K (37°C).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==263 and idx['chapterCounts']['Physics|Thermodynamics']==38
 assert set(CODES)==set(range(228,246))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 for name,(page,box,digest_img) in FIGURES.items():
  raw=doc[page-1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 cards=[];reviews=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  assert len(opts)==len(set(opts))==4 and answer==g.PRINTED_KEYS[PDF][n-1] and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  image_names={231:['q231-paths'],234:['q234-processes'],238:['q238-container'],240:['q240-carnot'],241:['q240-carnot']}.get(n,[])
  imgs=[fig(x) for x in image_names]
  options=[[fig(f'q239-opt{i}')] if n==239 else [] for i in range(1,5)]
  page=23 if n<=236 else 24
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermodynamics','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':page,'lockOrder':True,'img':imgs,'optionImages':options,
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Thermodynamics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':options,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermodynamics',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMODYNAMICS PDF PP.23–24 EXCEPT Q232 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[23,24],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':23,'publisher_code':CODES[n],
   'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Thermodynamics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:v[2] for name,v in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermodynamics',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,
  'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermodynamics']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermodynamics I pp.23–24: 17 cards, eight source crops, Q232 held; production unverified')
if __name__=='__main__':main()
