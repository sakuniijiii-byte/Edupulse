#!/usr/bin/env python3
"""Rendered-print transcription of Thermal Exercise II PDF p.31 Q50–58."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page31-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page31-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z06.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z06.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z06.json'}
CODES=dict(zip(range(50,59),'HT0510 HT0511 HT0512 HT0513 HT0514 HT0515 HT0516 HT0517 HT0518'.split()))
FIGURES={52:('pdf-figures/physics-thermal-ex2-q52-isobar.png',(114,362,220,442),'4932bcb4f456dc214ac42f2927700c25bfb28122a66e2a01fb9deeed5be97f9e'),
 55:('pdf-figures/physics-thermal-ex2-q55-matching.png',(308,110,544,262),'4e59f3ec41ce6767af1ba32b845fa81c4de988232bb8de0a7961f1f844f12b91')}
HELD={56:'The keyed α>δ>β assumes extra vibrational contributions to CO₂ heat capacity but none of the modes or temperature range is specified. At temperatures where CO₂ and N₂ are treated as rigid linear molecules with rotations only, both have five active degrees of freedom and α=δ (their constant-pressure heat fractions Cv/Cp). The key 4 is not determined by the stated information. Preserve printed key and HT0516 without publishing.'}
CARDS={
50:(r'The mean free path $\ell$ for a gas molecule depends on molecular diameter $d$ as:',
 [r'$\ell\propto 1/d^2$',r'$\ell\propto d$',r'$\ell\propto d^2$',r'$\ell\propto 1/d$'],1,'Kinetic Theory of Gases','For fixed number density, λ=1/(√2 nπd²), hence λ∝1/d².'),
51:(r'An ideal-gas equation can be written as $P=\rho RT/M_0$. Here $\rho$ and $M_0$ respectively are:',
 ['mass density, mass of the gas','number density, molar mass','mass density, molar mass','number density, mass of the gas'],3,'Kinetic Theory of Gases','The gas law P=(m/V)(RT/M) uses ρ=m/V, mass density, and M₀ is molar mass.'),
52:('The P–V diagram for an ideal gas in a piston-cylinder assembly undergoing a thermodynamic process is shown in the figure. The process is:',
 ['adiabatic','isochoric','isobaric','isothermal'],3,'Thermodynamics','The source P–V path is horizontal with increasing V and constant pressure: isobaric expansion.'),
53:('Three stars A, B and C have surface temperatures Tₐ, Tᵦ, T꜀ respectively. Star A appears bluish, B reddish and C yellowish. Hence:',
 ['Tₐ > Tᵦ > T꜀','Tᵦ > T꜀ > Tₐ','T꜀ > Tᵦ > Tₐ','Tₐ > T꜀ > Tᵦ'],4,'Thermal Properties of Matter','Blue peak wavelength is shorter than yellow, which is shorter than red; Wien law gives TA>TC>TB.'),
54:('A cup of coffee cools from 90°C to 80°C in t minutes at room temperature 20°C. The time taken by a similar cup to cool from 80°C to 60°C in the same room is:',
 [r'$13t/10$',r'$13t/5$',r'$10t/13$',r'$5t/13$'],2,'Thermal Properties of Matter','Using Newton cooling over each interval with mean excess temperatures 65 K and 50 K, times scale as (20/50)/(10/65)=13/5. Exact exponential gives ≈2.63t, matching the keyed nearest 2.6t.'),
55:('Match Column-I with Column-II shown in the source table, then choose the correct match:',
 ['(A)–(R), (B)–(P), (C)–(S), (D)–(Q)','(A)–(Q), (B)–(R), (C)–(S), (D)–(P)','(A)–(Q), (B)–(P), (C)–(S), (D)–(R)','(A)–(R), (B)–(Q), (C)–(P), (D)–(S)'],3,'Kinetic Theory of Gases','vrms=√(3RT/M) is Q; ideal pressure (1/3)nm v̄² is P; molecular mean kinetic energy (3/2)kBT is S; diatomic molar U=(5/2)RT is R.'),
57:('Choose the wrong pair of process and work done:',
 [r'Adiabatic: $nR(T_2-T_1)/(\gamma-1)$',r'Isobaric: $nR(T_2-T_1)$',r'Isothermal: $nRT\ln(P_1/P_2)$','Isochoric: zero'],1,'Thermodynamics','For work by the gas (as in the other choices), adiabatic W=nR(T₁−T₂)/(γ−1), the negative of printed (1). Isothermal and isobaric options are work by the gas.'),
58:('A black body of surface area 20 cm² is heated to 227°C and suspended in a room at 27°C. Its initial rate of heat loss is: (emissivity = 0.5, Stefan constant σ = 6 × 10⁻⁸ W m⁻² K⁻⁴)',
 ['1.6 W','3.2 W','4.8 W','6.4 W'],2,'Thermal Properties of Matter','Net radiation eσA(Th⁴−Tr⁴)=0.5×6×10⁻⁸×0.002×(500⁴−300⁴)=3.264 W≈3.2 W.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==279 and idx['chapterCounts']['Physics|Thermodynamics']==71
 assert set(CODES)==set(range(50,59))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for n,(ref,box,digest_img) in FIGURES.items():
  raw=pdf[30].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':31,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.31 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':31,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.31 Q50–58 EXCEPT Q56 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[31],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{str(n):{'pdf_page':31,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Thermal Exercise II p.31: eight cards, two diagrams, Q56 held; production unverified')
if __name__=='__main__':main()
