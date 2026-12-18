#!/usr/bin/env python3
"""Rendered-print transcription of Thermal Exercise II PDF p.32 Q59–68."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page32-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page32-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z07.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z07.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z07.json',
 'Work, Energy and Power':'physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json'}
CODES=dict(zip(range(59,69),'HT0519 HT0520 HT0521 HT0522 HT0523 HT0524 HT0525 HT0526 HT0527 HT0528'.split()))
FIGURES={60:('pdf-figures/physics-thermal-ex2-q60-paths.png',(74,262,207,348),'1daae52b4f7512769ec4e9329bdf15a1f00d8296880e936ef21eb35c25b54dc6')}
HELD={}
CARDS={
59:('When 10 g of water at 0°C and 10⁵ N/m² pressure is converted into ice of volume 11 cm³, the external work done will be:',
 ['0.1 J','0.2 J','1 J','2 J'],1,'Thermal Properties of Matter','Initial 10 g liquid water occupies about 10 cm³. With ΔV=1 cm³=10⁻⁶ m³, work against ambient pressure is PΔV=10⁵×10⁻⁶=0.1 J.'),
60:('An ideal gas undergoes four different processes from the same initial state as shown in the figure. The processes are adiabatic, isothermal, isobaric and isochoric. Which curve among 1, 2, 3 and 4 is adiabatic?',
 ['2','3','4','1'],1,'Thermodynamics','On expansion from the common state, the reversible adiabat is steeper than isotherm 3 and lies beneath it, so curve 2 is adiabatic; curve 1 is isochoric and 4 is isobaric.'),
61:('The energy that will be ideally radiated by a 100 kW transmitter in 1 hour is:',
 ['36 × 10⁴ J','36 × 10⁵ J','1 × 10⁵ J','36 × 10⁷ J'],4,'Work, Energy and Power','E=PΔt=(100000 W)(3600 s)=3.6×10⁸ J=36×10⁷ J; this transmitter-energy question belongs to Work, Energy and Power, not a thermal chapter.'),
62:('The volume occupied by the molecules contained in 4.5 kg water at STP, if the intermolecular forces vanish, is:',
 ['5.6 × 10³ m³','5.6 × 10⁻³ m³','5.6 m³','5.6 × 10⁶ m³'],3,'Kinetic Theory of Gases','4.5 kg H₂O is 4500/18=250 mol; treating the vapor as an ideal gas at STP gives 250×22.4 L=5600 L=5.6 m³.'),
63:('A gas undergoes an isothermal process. The specific heat capacity of the gas in the process is:',
 ['0.5','zero','1','infinity'],4,'Thermodynamics','The conventional isothermal process heat capacity δQ/dT diverges when finite heat flows at dT=0; hence the textbook limiting answer is infinity.'),
64:('The temperature at which the rms speed of atoms in neon gas equals that of hydrogen molecules at 15°C is: (atomic mass of neon = 20.2 u; molecular mass of H₂ = 2 u)',
 ['2.9 K','0.15 × 10³ K','0.29 × 10³ K','2.9 × 10³ K'],4,'Kinetic Theory of Gases','Equal vrms²=3kT/m requires TNe/TH₂=mNe/mH₂=20.2/2=10.1; TNe=10.1×288≈2909 K.'),
65:(r'An ideal gas follows $PV^2=C$ from initial state $(P_1,V_1,T_1)$ to final state $(P_2,V_2,T_2)$, where $C$ is constant. Then:',
 [r'If $P_1>P_2$ then $T_1<T_2$',r'If $V_2>V_1$ then $T_2>T_1$',r'If $V_2>V_1$ then $T_2<T_1$',r'If $P_1>P_2$ then $V_1>V_2$'],3,'Thermodynamics','With PV² fixed and ideal-gas PV∝T, TV=C/(nR), so larger V implies lower T.'),
66:('Three vessels of equal capacity contain gases at the same temperature and pressure. The first has helium, the second fluorine and the third sulfur hexafluoride. Which statement is correct?',
 ['All vessels contain unequal numbers of molecules','The root mean square speed is the same in all three cases','The root mean square speed of helium is the largest','The root mean square speed of sulfur hexafluoride is the largest'],3,'Kinetic Theory of Gases','At common T, vrms=√(3RT/M); helium has the smallest molar mass and therefore the greatest rms speed. Equal PV/T gives equal molecule counts.'),
67:('Two rods made of copper and steel of the same length and cross-sectional area are joined in series. Their thermal conductivities are 385 and 50 J s⁻¹ K⁻¹ m⁻¹. Free ends of copper and steel are held at 100°C and 0°C respectively. The temperature at the junction is nearly:',
 ['12°C','50°C','73°C','88.5°C'],4,'Thermal Properties of Matter','Equal steady heat currents give 385(100−Tj)=50(Tj−0), so Tj=38500/435≈88.5°C.'),
68:('The temperature of a gas is −50°C. To what temperature should the gas be heated so that its rms speed is increased by 3 times?',
 ['3295°C','3097 K','223 K','669°C'],1,'Kinetic Theory of Gases','“Increased by 3 times” here means a gain of three original speeds, final vrms=4vinitial; Tfinal=16×223 K=3568 K=3295°C. A final speed of 3vinitial would not match any printed choice.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==282 and idx['chapterCounts']['Physics|Thermodynamics']==73
 assert set(CODES)==set(range(59,69))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for n,(ref,box,digest_img) in FIGURES.items():
  raw=pdf[31].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/ref).read_bytes()==raw
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,chapter,check) in sorted(CARDS.items()):
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-thermal-physics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[FIGURES[n][0]] if n in FIGURES else [];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':32,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.32 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':32,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.32 Q59–68; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[32],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{str(n):{'pdf_page':32,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Kinetic Theory of Gases',
   'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):v[2] for n,v in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{str(n):v[0] for n,v in FIGURES.items()},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Exercise II p.32: ten cards, Q60 graph, Q61 Work/Energy route; production unverified')
if __name__=='__main__':main()
