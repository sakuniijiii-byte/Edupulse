#!/usr/bin/env python3
"""Rendered-print transcription of Thermal Exercise II PDF p.29 Q28–37."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page29-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page29-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z04.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z04.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z04.json'}
CODES=dict(zip(range(28,38),'HT0370 HT0371 HT0372 HT0373 HT0378 HT0379 HT0380 HT0381 HT0382 HT0496'.split()))
FIGURES={28:('pdf-figures/physics-thermal-ex2-q28-processes.png',(99,100,238,199),'0d06605a48162d2e2efd1f2c78750cacac14dfd00b101998ccf663467b0556ef'),
 34:('pdf-figures/physics-thermal-ex2-q34-vt.png',(370,287,472,369),'0b0ef766ead1697c4cc69233a4eae2a1ce928bd7283eb18a2be48b839ec2e093')}
HELD={
30:'The printed question repeats Exercise II Q8: the same Carnot efficiency 1/10, 10 J of refrigerator work and 90 J cold-reservoir answer, merely reordered among alternatives. Preserve key 1 and HT0372 without publishing a duplicate card.',
36:'The keyed 8.360 × 10⁴ K assumes Earth escape speed 11.2 km/s in v_rms=√(3kT/m), but the question supplies only molecular mass and Boltzmann constant, not Earth mass/radius, escape speed or an explicit standard value. Strictly, the rms threshold cannot be numerically determined from the stated data; any Maxwell gas has a nonzero escaping high-speed tail. Preserve printed key 2 and HT0382 without publishing.'}
CARDS={
28:('Thermodynamic processes are indicated in the following P–V diagram. Match Column 1: P. Process I; Q. Process II; R. Process III; S. Process IV with Column 2: a. Adiabatic; b. Isobaric; c. Isochoric; d. Isothermal.',
 ['P → c, Q → a, R → d, S → b','P → c, Q → d, R → b, S → a','P → d, Q → b, R → a, S → c','P → a, Q → c, R → d, S → b'],1,'Thermodynamics','In the pictured P–V plane, I is vertical (isochoric), IV horizontal (isobaric); II is the steeper adiabat and III follows an isotherm.'),
29:('A spherical black body with radius 12 cm radiates power 450 W at 500 K. If its radius were halved and temperature doubled, power radiated in watt would be:',
 ['450','1000','1800','225'],3,'Thermal Properties of Matter','Stefan–Boltzmann P∝r²T⁴. A radius factor 1/2 and temperature factor 2 multiply P by (1/4)×16=4, giving 1800 W.'),
31:('A gas mixture consists of 2 moles of O₂ and 4 moles of Ar at temperature T. Neglecting all vibrational modes, the total internal energy of the system is:',
 ['15 RT','9 RT','11 RT','4 RT'],3,'Kinetic Theory of Gases','The two diatomic O₂ moles contribute 2×(5/2)RT=5RT; four monatomic Ar moles contribute 4×(3/2)RT=6RT; total 11RT.'),
32:('A sample of 0.1 g of water at 100°C and normal pressure (1.013 × 10⁵ N m⁻²) requires 54 cal of heat energy to convert to steam at 100°C. If the volume of steam produced is 167.1 cc, the change in internal energy of the sample is:',
 ['104.3 J','208.7 J','42.2 J','84.5 J'],2,'Thermodynamics','Q≈54×4.18=225.7 J. Expansion work≈(1.013×10⁵)(167×10⁻⁶)=16.9 J, allowing ~0.1 cc initial liquid volume; ΔU≈208.8 J, matching 208.7 J rounded.'),
33:('The power radiated by a black body is P and it radiates maximum energy at wavelength λ₀. If temperature changes so that it radiates maximum energy at wavelength (3/4)λ₀, its power becomes nP. The value of n is:',
 [r'$3/4$',r'$4/3$',r'$256/81$',r'$81/256$'],3,'Thermal Properties of Matter','Wien λmax T is constant: Tnew/Told=4/3. Stefan–Boltzmann power of the same body scales as T⁴, giving (4/3)⁴=256/81.'),
34:('The volume V of a monatomic gas varies with temperature T as shown in the graph. The ratio of work done by the gas to heat absorbed by it, from state A to state B, is:',
 [r'$2/5$',r'$2/3$',r'$1/3$',r'$2/7$'],1,'Thermodynamics','The drawn V–T straight line passes through the origin, so V/T=constant and P is constant. W=RΔT, Q=CpΔT=(5/2)RΔT for one mole; W/Q=2/5.'),
35:('The efficiency of an ideal heat engine working between the freezing point and boiling point of water is:',
 ['26.8%','20%','6.25%','12.5%'],1,'Thermodynamics','For an ideal Carnot engine between 273 K and 373 K, η=1−273/373≈0.268.'),
37:('In which of the following processes is heat neither absorbed nor released by a system?',
 ['Isothermal','Adiabatic','Isobaric','Isochoric'],2,'Thermodynamics','An adiabatic process is defined by no heat exchange with surroundings, δQ=0.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==273 and idx['chapterCounts']['Physics|Thermodynamics']==64
 assert set(CODES)==set(range(28,38))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for n,(ref,box,digest_img) in FIGURES.items():
  raw=pdf[28].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':29,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.29 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':29,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.29 Q28–37 EXCEPT Q30/Q36 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[29],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{str(n):{'pdf_page':29,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':('Thermodynamics' if n==30 else 'Kinetic Theory of Gases'),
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
 print('LOCALLY PUBLISHED Thermal Exercise II p.29: eight cards, two diagrams, Q30/Q36 held; production unverified')
if __name__=='__main__':main()
