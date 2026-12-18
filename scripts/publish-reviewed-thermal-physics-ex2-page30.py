#!/usr/bin/env python3
"""Rendered-print transcription of Thermal Exercise II PDF p.30 Q38–49."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page30-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page30-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z05.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z05.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z05.json'}
CODES=dict(zip(range(38,50),'HT0497 HT0498 HT0499 HT0500 HT0502 HT0503 HT0504 HT0505 HT0506 HT0507 HT0508 HT0509'.split()))
FIGURES={}
HELD={48:'The source specifies an ideal gas freely expanding into an evacuated equal-volume vessel with the entire system insulated. It is adiabatic (Q=0), as keyed (3), but also isothermal in the ordinary temperature-constant sense: no external work and Q=0 give ΔU=0 and ΔT=0 for an ideal gas. Both choices (2) and (3) are defensible unless “isothermal” is restricted to a reversible heat-exchange process, which is not stated. Preserve printed key 3 and HT0508 without publishing.'}
CARDS={
38:('Increase in temperature of a gas filled in a container would lead to:',
 ['increase in its mass','increase in its kinetic energy','decrease in its pressure','decrease in intermolecular distance'],2,'Kinetic Theory of Gases','Mean molecular translational kinetic energy is (3/2)kT, so it rises with temperature.'),
39:('A copper rod of 88 cm and an aluminum rod of unknown length have their increase in length independent of increase in temperature. The length of aluminum rod is: (αCu = 1.7 × 10⁻⁵ K⁻¹ and αAl = 2.2 × 10⁻⁵ K⁻¹)',
 ['6.8 cm','113.9 cm','88 cm','68 cm'],4,'Thermal Properties of Matter','For equal thermal elongations per kelvin, αCu LCu=αAl LAl; LAl=(1.7/2.2)×88=68 cm.'),
40:('The unit of thermal conductivity is:',
 ['J m K⁻¹','J m⁻¹ K⁻¹','W m K⁻¹','W m⁻¹ K⁻¹'],4,'Thermal Properties of Matter','From rate of heat flow P=k A ΔT/L, k has SI unit W m⁻¹ K⁻¹.'),
41:('An object kept in a large room at air temperature 25°C takes 12 minutes to cool from 80°C to 70°C. The time taken to cool the same object from 70°C to 60°C would be nearly:',
 ['10 min','12 min','20 min','15 min'],4,'Thermal Properties of Matter','With Newton cooling, t₂/t₁=ln[(70−25)/(60−25)]/ln[(80−25)/(70−25)]≈1.25, hence about 15 minutes.'),
42:(r'The values of $\gamma=C_P/C_V$ for hydrogen, helium and another ideal diatomic gas X (whose molecules are not rigid but have an additional vibrational mode) respectively are:',
 [r'$7/5,\ 5/3,\ 9/7$',r'$5/3,\ 7/5,\ 9/7$',r'$5/3,\ 7/5,\ 7/5$',r'$7/5,\ 5/3,\ 7/5$'],1,'Kinetic Theory of Gases','Ordinary rigid diatomic H₂ has f=5 and γ=7/5; monatomic He f=3 gives 5/3; one extra vibrational mode adds two quadratic degrees, f=7 gives 9/7.'),
43:('1 g of water of volume 1 cm³ at 100°C is converted to steam at the same temperature under normal atmospheric pressure (≈1 × 10⁵ Pa). The volume of steam is 1671 cm³. If latent heat of vaporisation is 2256 J/g, the change in internal energy is:',
 ['2423 J','2089 J','167 J','2256 J'],2,'Thermodynamics','Q=2256 J, atmospheric expansion work≈10⁵×(1670×10⁻⁶)=167 J, so ΔU=Q−W=2089 J.'),
44:(r'The average thermal energy for a mono-atomic gas is: ($k_B$ is Boltzmann constant and $T$ absolute temperature)',
 [r'$7k_BT/2$',r'$k_BT/2$',r'$3k_BT/2$',r'$5k_BT/2$'],3,'Kinetic Theory of Gases','Each atom has three translational degrees of freedom, giving mean energy (3/2)kBT.'),
45:(r'The mean free path for a gas with molecular diameter $d$ and number density $n$ can be expressed as:',
 [r'$1/(\sqrt{2}n^2\pi^2d^2)$',r'$1/(\sqrt{2}n\pi d)$',r'$1/(\sqrt{2}n\pi d^2)$',r'$1/(\sqrt{2}n^2\pi d^2)$'],3,'Kinetic Theory of Gases','Hard-sphere kinetic theory gives λ=1/(√2 n σ), collision cross section σ=πd², so λ=1/(√2 nπd²).'),
46:('The quantities of heat required to raise the temperature of two solid copper spheres of radii r₁ and r₂ (r₁ = 1.5 r₂) through 1 K are in the ratio:',
 [r'$5/3$',r'$27/8$',r'$9/4$',r'$3/2$'],2,'Thermal Properties of Matter','For the same material and ΔT, Q∝mass∝volume∝r³; Q₁/Q₂=(3/2)³=27/8.'),
47:('A cylinder contains hydrogen gas at pressure 249 kPa and temperature 27°C. Its density is: (R = 8.3 J mol⁻¹ K⁻¹)',
 ['0.02 kg/m³','0.5 kg/m³','0.2 kg/m³','0.1 kg/m³'],3,'Kinetic Theory of Gases','ρ=PM/(RT)=(249000×0.002)/(8.3×300)=0.2 kg/m³.'),
49:('The efficiency of a Carnot engine depends upon:',
 ['the temperature of the sink only','the temperatures of the source and sink','the volume of the cylinder of the engine','the temperature of the source only'],2,'Thermodynamics','Reversible Carnot efficiency η=1−Tc/Th depends on both reservoir temperatures.')
}
HELD[40]='The printed stem is already an exact canonical Practice question in physics-units-and-measurements-allen-ex3.json (um-allen-ex3-008). Preserve Exercise II key 4 and HT0499 in the hold ledger rather than publishing a duplicate under Thermal Properties.'
HELD[39]='The printed wording says the copper and aluminum rods “have their increase in length independent of increase in temperature”, although for both positive coefficients ΔL=αLΔT varies with ΔT. It never explicitly states that the two rods have equal increases in length (the condition needed to infer 68 cm). Retain key 4 and HT0498 without publishing an inferred premise.'
CARDS.pop(39)
CARDS.pop(40)
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==276 and idx['chapterCounts']['Physics|Thermodynamics']==69
 assert set(CODES)==set(range(38,50))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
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
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':30,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.30 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':30,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.30 Q38–49 EXCEPT Q39/Q40/Q48 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[30],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{str(n):{'pdf_page':30,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':('Thermal Properties of Matter' if n in (39,40) else 'Thermodynamics'),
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
 print('LOCALLY PUBLISHED Thermal Exercise II p.30: nine cards, Q39/Q40/Q48 held; production unverified')
if __name__=='__main__':main()
