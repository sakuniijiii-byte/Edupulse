#!/usr/bin/env python3
"""Review rendered Thermal Exercise III p.36 Q20–23 with source P–V cycle."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex3-page36-source-review.json';MANIFEST='pdf-thermal-physics-ex3-page36-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex3z03.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex3z03.json'}
CODES=dict(zip(range(20,24),'HT0422 HT0423 HT0424 HT0300'.split()))
FIGURES={'q20-cycle':((123,196,210,280),'eaebf9a895c53c48f6417c572905c9d76bc50b358fda207cd6fb115988e73751')}
def fig(name):return f'pdf-figures/physics-thermal-ex3-{name}.png'
HELD={}
CARDS={
20:('Three processes form a thermodynamic cycle for an ideal gas as shown in the P–V diagram. Process 1→2 is isothermal at 300 K. Process 2→3 is at constant volume and 40 J of heat leaves the system. Process 3→1 is adiabatic; T₃ is 275 K. Work done by the gas during 3→1 is:',
 ['−40 J','−20 J','+40 J','+20 J'],1,'Thermodynamics','U₁=U₂ at 300 K; 2→3 has W=0 and Q=−40 J, so U₃=U₂−40. Adiabatic 3→1 has Q=0, ΔU=+40 and work by gas W=−40 J.'),
21:('The molar specific heat at constant pressure of oxygen is Cₚ = 7.03 cal mol⁻¹ K⁻¹. The heat required to raise 5 moles of oxygen from 10°C to 20°C at constant volume is approximately:',
 ['25 cal','50 cal','250 cal','500 cal'],3,'Thermodynamics','Mayer’s relation CV=CP−R≈7.03−1.99=5.04 cal mol⁻¹ K⁻¹; Q=nCVΔT≈5×5.04×10=252 cal.'),
22:('If the ratio of a gas’s specific heat at constant pressure to that at constant volume is γ, what is the change in internal energy when a mass of gas changes volume from V to 2V at constant pressure P?',
 [r'$R/(\gamma-1)$',r'$PV$',r'$PV/(\gamma-1)$',r'$\gamma PV/(\gamma-1)$'],3,'Thermodynamics','At fixed P the ideal-gas increase in nRT is PΔV=PV; ΔU=nCVΔT=(CV/R)PV=PV/(γ−1).'),
23:('A cylindrical metallic rod between two heat reservoirs conducts heat Q in time t. It is melted and remade into a rod of half the original radius. How much heat does it conduct between the same reservoirs in time t?',
 [r'$Q/2$',r'$Q/4$',r'$Q/16$',r'$2Q$'],3,'Thermal Properties of Matter','Volume conservation with half radius gives area A/4 and length 4L. Steady conductance kA/L falls by 1/16, so Qnew=Q/16.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==23
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==293 and idx['chapterCounts']['Physics|Thermodynamics']==82
 assert set(CODES)==set(range(20,24))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[35].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q20-cycle')] if n==20 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex3','sourcePdf':PDF,'sourcePage':36,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.36 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':36,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE III PDF P.36 Q20–23; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[36],
  'printed_key_pdf_page':36,'questions':review,'held_source_questions':{str(n):{'pdf_page':36,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Thermal Exercise III p.36: four cards and source P–V cycle; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
