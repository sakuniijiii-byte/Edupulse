#!/usr/bin/env python3
"""Source-review Exercise II PDF p.27 Q10–19, holding Q13/Q14's unstated/contradictory models."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page27-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page27-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z02.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z02.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z02.json'}
CODES=dict(zip(range(10,20),'HT0342 HT0343 HT0344 HT0345 HT0346 HT0347 HT0348 HT0354 HT0355 HT0356'.split()))
FIG='pdf-figures/physics-thermal-ex2-q10-paths.png';BOX=(96,103,242,243);FIG_SHA='47afe88722bf261172911fd9fc4cbef655ccc9f1a5a7d0d36f97b9af912255c0'
HELD={
13:'The printed choice (2) 8.0 J K⁻¹ mol⁻¹ uses γ=v²M/(RT)≈1.6 and Cp=γ Cv with Cv=5.0. But for an ideal gas Cp−Cv=R=8.3 J K⁻¹ mol⁻¹, giving Cp=13.3, not 8.0; Cv=5 itself is below the monatomic ideal-gas value 3R/2. The stated ideal-gas/sound-speed model is incompatible with the given molar heat capacity. Preserve key 2 and HT0345, do not publish.',
14:'The printed 31°C choice follows from the Carnot refrigerator formula COP=Tc/(Th−Tc) with Tc=253 K and COP=5. The question says only “a refrigerator”, not an ideal/reversible Carnot refrigerator; the actual COP does not uniquely determine the surroundings temperature from Tc. Preserve key 2 and HT0346 without publishing.'}
CARDS={
10:('Figure below shows two paths that may be taken by a gas to go from a state A to a state C. In process AB, 400 J of heat is added to the system and in process BC, 100 J of heat is added to the system. The heat absorbed by the system in the process AC will be:',
 ['500 J','460 J','300 J','380 J'],2,'Thermodynamics','For A→B→C, Q=500 J and WBC=(6×10⁴ Pa)(2×10⁻³ m³)=120 J, so ΔUAC=380 J. Along straight AC, WAC=(2+6)×10⁴/2 × 2×10⁻³=80 J; QAC=380+80=460 J.'),
11:('The two ends of a metal rod are maintained at temperatures 100°C and 110°C. The rate of heat flow in the rod is found to be 4.0 J/s. If the ends are maintained at temperatures 200°C and 210°C, the rate of heat flow will be:',
 ['16.8 J/s','8.0 J/s','4.0 J/s','44.0 J/s'],3,'Thermal Properties of Matter','For the same rod and thermal conductivity, the steady conduction rate is proportional to end-to-end ΔT, 10 K in both cases.'),
12:('Two vessels separately contain two ideal gases A and B at the same temperature, the pressure of A being twice that of B. Under such conditions, the density of A is found to be 1.5 times the density of B. The ratio of molecular weight of A and B is:',
 [r'$1/2$',r'$2/3$',r'$3/4$','2'],3,'Kinetic Theory of Gases','Density ρ=PM/(RT). Thus M_A/M_B=(ρ_A/ρ_B)(P_B/P_A)=1.5/2=3/4.'),
15:('An ideal gas is compressed to half its initial volume by means of several processes. Which of the process results in the maximum work done on the gas?',
 ['Isothermal','Adiabatic','Isobaric','Isochoric'],2,'Thermodynamics','For paths from a common initial state to half the original V, adiabatic compression reaches greater pressure than the isotherm at every intermediate V, hence requires the most ∫P|dV|. Isochoric compression to half the volume is impossible.'),
16:('The value of coefficient of volume expansion of glycerin is 5 × 10⁻⁴ K⁻¹. The fractional change in the density of glycerin for a rise of 40°C in its temperature is:',
 ['0.010','0.015','0.020','0.025'],3,'Thermal Properties of Matter','Volume grows by βΔT=0.020. Density decreases by fraction βΔT/(1+βΔT)≈0.0196, whose magnitude rounds to 0.020 as printed; the sign is a decrease.'),
17:("A black body is at a temperature of 5760 K. The energy of radiation emitted by the body at wavelength 250 nm is U₁, at wavelength 500 nm is U₂ and at wavelength 1000 nm is U₃. Wien's constant b = 2.88 × 10⁶ nm K. Which of the following is correct?",
 ['U₁ = 0','U₃ = 0','U₁ > U₂','U₂ > U₁'],4,'Thermal Properties of Matter','Wien λpeak=b/T=500 nm; spectral emission there exceeds emission at 250 nm, while neither is zero.'),
18:('Coefficients of linear expansion of brass and steel rods are α₁ and α₂. Lengths of brass and steel rods are ℓ₁ and ℓ₂ respectively. If (ℓ₂ − ℓ₁) is maintained same at all temperatures, which relation holds?',
 ['α₁ℓ₂ = α₂ℓ₁','α₁ℓ₂² = α₂ℓ₁²','α₁²ℓ₂ = α₂²ℓ₁','α₁ℓ₁ = α₂ℓ₂'],4,'Thermal Properties of Matter','A temperature-independent length difference requires equal changes in the lengths: α₁ℓ₁ΔT=α₂ℓ₂ΔT.'),
19:(r'The molecules of a given mass of gas have r.m.s. velocity of 200 m/s at 27°C and $1.0\times10^5$ N/m² pressure. When temperature and pressure are respectively 127°C and $0.05\times10^5$ N/m², the r.m.s. velocity in m/s is:',
 [r'$100\sqrt{2}$',r'$400/\sqrt{3}$',r'$100\sqrt{2}/3$',r'$100/3$'],2,'Kinetic Theory of Gases','For the same gas, vrms∝√T independent of P; v₂=200√(400/300)=400/√3 m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==267 and idx['chapterCounts']['Physics|Thermodynamics']==59
 assert set(CODES)==set(range(10,20))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 raw=pdf[26].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*BOX),alpha=False).tobytes('png')
 assert sha(raw)==FIG_SHA and (R/'images'/FIG).read_bytes()==raw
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
  imgs=[FIG] if n==10 else [];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':27,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.27 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':27,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.27 EXCEPT TWO HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[27],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{str(n):{'pdf_page':27,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':('Kinetic Theory of Gases' if n==13 else 'Thermodynamics'),
   'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{'10':FIG_SHA},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{'10':FIG},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Exercise II p.27: eight cards, Q10 paths, Q13/Q14 held; production unverified')
if __name__=='__main__':main()
