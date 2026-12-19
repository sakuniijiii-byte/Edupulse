#!/usr/bin/env python3
"""Rendered-print transcription of Thermal Exercise II PDF p.28 Q20–27."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page28-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page28-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z03.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z03.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z03.json'}
CODES=dict(zip(range(20,28),'HT0357 HT0358 HT0359 HT0360 HT0361 HT0362 HT0363 HT0369'.split()))
FIG='pdf-figures/physics-thermal-ex2-q27-parallel-rods.png';BOX=(372,619,480,685);FIG_SHA='91203bc8b02b200edc596635011fa2cc06bce3422260a00f353a1f9486d19e9c'
# Rendered printed stem, four ordered options, key, chapter, science check.
CARDS={
20:('A gas is compressed isothermally to half its initial volume. The same gas is compressed separately through an adiabatic process until its volume is again reduced to half. Then:',
 ['Compressing the gas isothermally will require more work to be done.','Compressing the gas through adiabatic process will require more work to be done.','Compressing the gas isothermally or adiabatically will require the same amount of work.','Which case requires more work will depend upon the atomicity of the gas.'],2,'Thermodynamics','For equal initial state and final volume, the reversible adiabat is at higher P than the isotherm throughout compression; ∫P|dV| is greater for adiabatic compression.'),
21:('A piece of ice falls from a height h so that it melts completely. Only one-quarter of the heat produced is absorbed by the ice and all energy of ice gets converted into heat during its fall. The value of h is: [Latent heat of ice is 3.4 × 10⁵ J/kg and g = 10 N/kg]',
 ['34 km','544 km','136 km','68 km'],3,'Thermal Properties of Matter','One quarter of gravitational energy melts ice: (mgh)/4=mL, so h=4(3.4×10⁵)/10=136 km.'),
22:('Two identical bodies are made of a material for which the heat capacity increases with temperature. One is at 100°C and the other at 0°C. If they are brought into contact with no heat loss, the final common temperature is:',
 ['less than 50°C but greater than 0°C','0°C','50°C','more than 50°C'],4,'Thermal Properties of Matter','At 50°C, cooling the hot body from 100°C would release ∫₅₀¹⁰⁰ C(T)dT greater than ∫₀⁵⁰ C(T)dT needed by the cold one. Equal transferred heat therefore gives Tf>50°C.'),
23:('A body cools from temperature 3T to 2T in 10 minutes. The room temperature is T. Assume Newton’s law of cooling is applicable. The temperature of the body at the end of the next 10 minutes will be:',
 [r'$4T/3$',r'$T$',r'$7T/4$',r'$3T/2$'],4,'Thermal Properties of Matter','Excess over room temperature halves in the first 10 minutes (2T→T). In the next 10 minutes it halves again (T→T/2); absolute body temperature is T+T/2.'),
24:(r'One mole of an ideal monatomic gas undergoes a process described by $PV^3=\mathrm{constant}$. The heat capacity of the gas during this process is:',
 [r'$2R$',r'$R$',r'$3R/2$',r'$5R/2$'],2,'Thermodynamics','TV²=constant; with dT/T=−2dV/V, P dV/dT=−R/2, hence process C=Cv+P dV/dT=3R/2−R/2=R.'),
25:(r'The temperature inside a refrigerator is $t_2$°C and room temperature is $t_1$°C. The amount of heat delivered to the room for each joule of electrical energy consumed ideally will be:',
 [r'$(t_2+273)/(t_1-t_2)$',r'$(t_1+t_2)/(t_1+273)$',r'$t_1/(t_1-t_2)$',r'$(t_1+273)/(t_1-t_2)$'],4,'Thermodynamics','For an ideal reversible refrigerator, heat delivered to hot room per input work is Th/(Th−Tc)=(t₁+273)/(t₁−t₂).'),
26:(r'A given sample of an ideal gas occupies volume $V$ at pressure $P$ and absolute temperature $T$. The mass of each molecule is $m$. Which expression gives the density of the gas?',
 [r'$P/(kTV)$',r'$mkT$',r'$P/(kT)$',r'$Pm/(kT)$'],4,'Kinetic Theory of Gases','Number density N/V=P/(kT), hence mass density ρ=(N/V)m=Pm/(kT).'),
27:('Two rods A and B of different materials are welded together as shown in the figure. Their thermal conductivities are K₁ and K₂. The thermal conductivity of the composite rod will be:',
 [r'$3(K_1+K_2)/2$',r'$K_1+K_2$',r'$2(K_1+K_2)$',r'$(K_1+K_2)/2$'],4,'Thermal Properties of Matter','Equal-area parallel strips run the same length d between the same end temperatures, so total conductance is (K₁A/2+K₂A/2)/d; effective K=(K₁+K₂)/2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==270 and idx['chapterCounts']['Physics|Thermodynamics']==61
 assert set(CODES)==set(CARDS)==set(range(20,28))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 raw=pdf[27].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*BOX),alpha=False).tobytes('png')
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
  imgs=[FIG] if n==27 else [];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':28,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.28 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':28,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.28 Q20–27; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[28],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{'27':FIG_SHA},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':{'27':FIG},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Exercise II p.28: eight cards, Q27 parallel-rod diagram; production unverified')
if __name__=='__main__':main()
