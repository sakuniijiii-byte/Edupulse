#!/usr/bin/env python3
"""Review rendered Thermal Exercise III p.35 Q11–19 with seven source crops."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex3-page35-source-review.json';MANIFEST='pdf-thermal-physics-ex3-page35-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex3z02.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex3z02.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex3z02.json'}
CODES=dict(zip(range(11,20),'HT0408 HT0409 HT0410 HT0411 HT0413 HT0415 HT0416 HT0417 HT0420'.split()))
FIGURES={
 'q11-spectra':((113,149,219,219),'4430f9fca38e65c266b9ae000ee6a357a615fc426d17ef890ab8bf41adcbb895'),
 'q18-opt1':((349,455,425,513),'c778940d12b9959f05a2d9bbbf86b86b68d7c6e8cdeb78b4a6c6422dd1e4f123'),
 'q18-opt2':((453,455,526,513),'ac4b9a9f0d62cfbf726151f6857133b3131872f8259f911b9fe36362d608d5e4'),
 'q18-opt3':((349,528,425,586),'95cc8742c20df93d5a6007173f558d29d19a82f8b505263de03736c1497c1859'),
 'q18-opt4':((453,528,526,586),'6d877a338646d0bf846fb770b5aa70a0e36ca7b7c821c0d7b9de3b7afd984769'),
 'q19-cycle':((374,663,507,732),'ff84aadb4f06921d080ccc66e6926e3b7a614197dd4cef693aa08feecebec9a3')}
def fig(name):return f'pdf-figures/physics-thermal-ex3-{name}.png'
HELD={}
CARDS={
11:('Spectral emissive power Eλ at temperature T₁ is plotted against wavelength with area A under the curve. At temperature T₂, the area is 9A. Then λ₁/λ₂ equals:',
 ['3','1/3','1/√3','√3'],4,'Thermal Properties of Matter','Total radiated power ∝T⁴, so (T₂/T₁)⁴=9 and T₂/T₁=√3. Wien λpeak T=constant gives λ₁/λ₂=T₂/T₁=√3.'),
12:('Consider a gas with density ρ and c̄ as the root mean square molecular velocity in its rest frame. If the entire system moves with velocity v, the thermodynamic pressure exerted by the gas is:',
 [r'$\rho\bar c^2/3$',r'$\rho(\bar c+v)^2/3$',r'$\rho(\bar c-v)^2/3$',r'$\rho(\bar c^2-v)^2/3$'],1,'Kinetic Theory of Gases','Thermodynamic pressure in the comoving frame is ρ⟨vrandom²⟩/3; adding a uniform velocity to the whole system does not change the thermal pressure.'),
13:('Air fills a vessel with an open mouth at 60°C. The vessel is heated to temperature T so that one quarter of the original air escapes. The value of T is:',
 ['80°C','444°C','333°C','171°C'],4,'Kinetic Theory of Gases','At fixed vessel volume and atmospheric pressure, remaining molecule number N∝1/T. Final N=3/4 original, so Tf=(4/3)(333 K)=444 K=171°C.'),
14:('The root mean square speed for a certain diatomic gas at 27°C is 1930 m/s. The gas is:',
 ['H₂','O₂','F₂','Cl₂'],1,'Kinetic Theory of Gases','M=3RT/vrms²≈(3×8.314×300)/(1930²)≈0.002 kg/mol, identifying hydrogen.'),
15:(r'An ideal gas expands according to $PV^2=\mathrm{constant}$ throughout the process.',
 ['The T–V graph is a parabola.','The T–V graph is a straight line.','Such an expansion is possible only with heating.','Such an expansion is possible only with cooling.'],4,'Thermodynamics','PV∝T and PV² fixed imply TV is constant. Expansion increases V and necessarily lowers T; the T–V plot is a rectangular hyperbola.'),
16:('A gas has volume V and pressure P. The total translational kinetic energy of all gas molecules is:',
 ['(3/2)PV only if the gas is monoatomic','(3/2)PV only if the gas is diatomic','greater than (3/2)PV if the gas is diatomic','(3/2)PV in all cases'],4,'Kinetic Theory of Gases','For an ideal gas, PV=NkT and translational kinetic energy (3/2)NkT=(3/2)PV regardless of rotational degrees.'),
17:('N molecules of an ideal gas at temperature T₁ and pressure P₁ are contained in a closed box. If the molecule count doubles while total kinetic energy stays the same, what are new P₂ and T₂?',
 ['P₂=P₁, T₂=T₁','P₂=P₁, T₂=T₁/2','P₂=2P₁, T₂=T₁','P₂=2P₁, T₂=T₁/2'],2,'Kinetic Theory of Gases','Total kinetic energy ∝NT. Doubling N at fixed total energy halves T; P=NkT/V is unchanged at fixed box volume.'),
18:('The following P–V or V–P diagrams show cyclic processes for a gas. In which process is heat released by the gas?',
 ['Diagram (1)','Diagram (2)','Diagram (3)','Diagram (4)'],4,'Thermodynamics','For a cycle ΔU=0, Qnet=Wnet=∮P dV. In ordered diagram (4), with P horizontal and V vertical, expansion along the diagonal occurs at lower mean P than the subsequent constant-high-P compression, so Wnet<0 and gas releases heat.'),
19:('An ideal gas is taken through A → B → C → A, shown in the figure. If the net heat supplied to the gas in the cycle is 5 J, the work done by the gas in process C → A is:',
 ['−5 J','−10 J','−15 J','−20 J'],1,'Thermodynamics','Over a closed cycle ΔU=0 so Wcycle=Qcycle=5 J. Along AB at P=10 N/m², ΔV=+1 m³ gives WAB=10 J; BC has constant V and WBC=0. Hence WCA=5−10=−5 J.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==23
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==290 and idx['chapterCounts']['Physics|Thermodynamics']==79
 assert set(CODES)==set(range(11,20))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[34].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,chapter,check) in sorted(CARDS.items()):
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-thermal-physics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig('q11-spectra')] if n==11 else [fig('q19-cycle')] if n==19 else []
  optfigs=[[fig(f'q18-opt{i}')] if n==18 else [] for i in range(1,5)]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex3','sourcePdf':PDF,'sourcePage':35,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.35 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':35,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE III PDF P.35 Q11–19; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[35],
  'printed_key_pdf_page':36,'questions':review,'held_source_questions':{str(n):{'pdf_page':35,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Thermal Properties of Matter','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Exercise III p.35: nine cards, Q18 ordered diagrams; production unverified')
if __name__=='__main__':main()
