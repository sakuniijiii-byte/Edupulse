#!/usr/bin/env python3
"""Rendered-print review of Thermal Physics Exercise II PDF p.26 Q1–9."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page26-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page26-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z01.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z01.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z01.json'}
CODES=dict(zip(range(1,10),'HT0330 HT0331 HT0332 HT0333 HT0334 HT0338 HT0339 HT0340 HT0341'.split()))
FIGURES={5:((127,599,219,692),'27dc1edc138bd893c0caf66552a52268f6f8ec052059dd0717531573e1aceaa2'),
 6:((363,156,490,240),'d6ba3bfba8bb0e0f3f7f1e86876d64d6b0b24db0f9a0f73b67a441c794c06bc1')}
def fig(n):return f'pdf-figures/physics-thermal-ex2-q{n}-'+('cycle' if n==5 else 'transition')+'.png'
# Stem, ordered choices, printed key, chapter, independently checked physical argument.
CARDS={
 1:('Steam at 100°C is passed into 20 g of water at 10°C. When water acquires a temperature of 80°C, the mass of water present will be: [Take specific heat of water = 1 cal g⁻¹ °C⁻¹ and latent heat of steam = 540 cal g⁻¹]',
 ['24 g','31.5 g','42.5 g','22.5 g'],4,'Thermal Properties of Matter','20×(80−10)=m[540+(100−80)], so m=2.5 g steam condenses and final water mass is 22.5 g.'),
 2:('Certain quantity of water cools from 70°C to 60°C in the first 5 minutes and to 54°C in the next 5 minutes. The temperature of the surroundings is:',
 ['45°C','20°C','42°C','10°C'],1,'Thermal Properties of Matter','Equal-time Newton-cooling ratios: (60−Ts)/(70−Ts)=(54−Ts)/(60−Ts), giving Ts=45°C.'),
 3:(r"The mean free path of molecules of a gas (molecular radius $r$) is inversely proportional to:",
 [r'$r^3$',r'$r^2$',r'$r$',r'$\sqrt{r}$'],2,'Kinetic Theory of Gases','At fixed number density λ=1/(√2 n πd²); with d=2r, λ∝1/r².'),
 4:(r'A monoatomic gas at a pressure $P$, having a volume $V$, expands isothermally to volume $2V$ and then adiabatically to volume $16V$. The final pressure of the gas is: (take $\gamma=5/3$)',
 ['64P','32P',r'$P/64$','16P'],3,'Thermodynamics','After the isotherm P₂=P/2; on the adiabat (2V/16V)^(5/3)=1/32, so P₃=P/64.'),
 5:('A thermodynamic system undergoes cyclic process ABCDA as shown in the figure. The work done by the system in the cycle is:',
 [r'$P_0V_0$',r'$2P_0V_0$',r'$P_0V_0/2$','Zero'],4,'Thermodynamics','Along AB and CD the mean pressure is 2P₀ and ΔV=+V₀ each; along BC and DA, W=−3P₀V₀ and −P₀V₀. Total (2−3+2−1)P₀V₀=0 despite the intersecting paths.'),
 6:('One mole of an ideal diatomic gas undergoes a transition from A to B along path AB as shown in the figure. The change in internal energy of the gas during the transition is:',
 ['−20 kJ','20 J','−12 kJ','20 kJ'],1,'Thermodynamics','For an ideal diatomic gas U=(5/2)PV; with PA VA=5 kPa×4 m³=20 kJ and PB VB=2 kPa×6 m³=12 kJ, ΔU=(5/2)(12−20)=−20 kJ.'),
 7:('On observing light from three different stars P, Q and R, it was found that intensity of violet color is maximum in the spectrum of P, the intensity of green colour is maximum in the spectrum of R and the intensity of red colour is maximum in the spectrum of Q. If Tₚ, Tᵩ and Tᵣ are the respective absolute temperatures of P, Q and R, then it can be concluded that:',
 ['Tₚ > Tᵣ > Tᵩ','Tₚ < Tᵣ < Tᵩ','Tₚ < Tᵩ < Tᵣ','Tₚ > Tᵩ > Tᵣ'],1,'Thermal Properties of Matter','By Wien displacement, the peak wavelength is shortest for violet P, then green R, then red Q; corresponding temperatures order TP>TR>TQ.'),
 8:(r'A Carnot engine, having an efficiency of $\eta=1/10$ as heat engine, is used as a refrigerator. If the work done on the system is 10 J, the amount of energy absorbed from the reservoir at lower temperature is:',
 ['99 J','90 J','1 J','100 J'],2,'Thermodynamics','For the same reservoirs, Tc/Th=9/10 and COPrefrigerator=Tc/(Th−Tc)=9; Qcold=COP×W=90 J.'),
 9:(r'The ratio of the specific heats $C_P/C_V=\gamma$ in terms of degrees of freedom ($n$) is given by:',
 [r'$(1+n/3)$',r'$(1+2/n)$',r'$(1+n/2)$',r'$(1+1/n)$'],2,'Kinetic Theory of Gases','With n degrees of freedom, CV=nR/2 and CP=CV+R, so γ=1+2/n.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==71
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==264 and idx['chapterCounts']['Physics|Thermodynamics']==55
 assert set(CODES)==set(CARDS)==set(range(1,10))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for n,(box,digest_img) in FIGURES.items():
  raw=pdf[25].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(n)).read_bytes()==raw,n
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,chapter,check) in CARDS.items():
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-thermal-physics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig(n)] if n in FIGURES else [];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex2','sourcePdf':PDF,'sourcePage':26,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.26 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':26,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE II PDF P.26 Q1–9; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[26],
  'printed_key_pdf_page':33,'questions':review,'held_source_questions':{},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):v[1] for n,v in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':9,'new_ordered_choices':36,'held_questions':[],
  'source_review_file':'data/'+REVIEW,'figure_files':{str(n):fig(n) for n in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Exercise II p.26 Q1–9: three chapter banks, two source diagrams; production unverified')
if __name__=='__main__':main()
