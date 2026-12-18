#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise III p.18 Q15–21; independent energy, kinematics and dipole checks."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex3-page18-source-review.json';MANIFEST='pdf-electrostatics-ex3-page18-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex3z03.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex3z03.json'}
CODES=dict(zip(range(15,22),'ES0173 ES0174 ES0175 ES0176 ES0177 ES0178 ES0180'.split()))
FIGURES={'q15-charge-separation':((188,160,292,199),'6034867806c51127fa45f1d31cece6b67c142df4abb3af1583873476a2d44ece')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex3-{name}.png'
HELD={}
CARDS={
15:('A charge q=10⁻⁶ C of mass 2 g is released at distance a=1 m from fixed Q=10⁻³ C and recedes to distance b=10 m, as pictured. What is its speed there? Take k≈9×10⁹ SI units.',
 ['90 m/s','9 m/s','900 m/s','none of these'],1,'Energy conservation: ½mv²=kQq(1/a−1/b)=9×(0.9)=8.1 J. With m=0.002 kg, v=90 m/s.'),
16:('A point charge q of mass m at the centre of a charged ring of radius R and charge Q is slightly displaced along its x-axis and accelerates away to infinity. Ignoring radiation, what is its ultimate speed?',
 ['√(2kQq/(mR))','√(kQq/(mR))','√(kQq/(2mR))','zero'],1,'Repulsive axial motion implies Qq>0. Initial potential energy at the ring centre is kQq/R, falling to zero at infinity: ½mv²=kQq/R.'),
17:('An electron and a proton, each initially at rest, travel the same distance through the same uniform electric field in times t₁ and t₂ respectively. What is t₂/t₁ approximately?',
 ['1','√(mₚ/mₑ)','√(mₑ/mₚ)','1836'],2,'The acceleration magnitude is eE/m and t=√(2sm/(eE)), so t₂/t₁=√(mₚ/mₑ).'),
18:('A 1 g body with charge 10⁻⁶ C enters a uniform field of 10³ V/m in the +y direction with initial velocity 10 m/s in +x. What is its speed after 10 s, ignoring gravity?',
 ['10','5√2','10√2','20'],3,'Acceleration in y is qE/m=(10⁻⁶×10³)/10⁻³=1 m/s². After 10 s, vy=10 m/s; vx=10 m/s, so speed is 10√2 m/s.'),
19:('A particle of mass m and charge +e approaches head-on a much heavier particle of charge Ze, Z>0, with initial speed v. What is their closest approach?',
 ['Ze²/(2πε₀mv²)','Ze/(4πε₀mv²)','Ze²/(8πε₀mv²)','Ze/(8πε₀mv²)'],1,'Initial kinetic energy ½mv² becomes electrostatic energy kZe²/r. Thus r=2kZe²/(mv²)=Ze²/(2πε₀mv²).'),
20:('What can a dipole placed in a nonuniform electric field experience?',
 ['a force which must be zero','a torque which must be nonzero','a force which must be nonzero','both a force and a torque which may be nonzero'],4,'Spatial field gradients can give a net force and misalignment can give a torque; neither is universally guaranteed to be nonzero.'),
21:('Which statements about an ideal electric dipole are correct? S1: its moment p⃗ points from − to +. S2: its field depends on distance and the angle between position and p⃗. S3: its potential falls as 1/r² rather than 1/r. S4: in uniform E⃗ it has no net force but torque τ⃗=p⃗×E⃗.',
 ['S2, S3 and S4','S3 and S4','S2 and S3','all four'],4,'All four statements follow from the dipole definition, the field/potential distance and angular dependence, and cancellation of forces in uniform E.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==342 and idx['chapterCounts']['Physics|Electric Charges and Fields']==5 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==7
 assert set(CODES)==set(range(15,22))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[17].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n in (15,16,19) else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig('q15-charge-separation')] if n==15 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex3','sourcePdf':PDF,'sourcePage':18,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.18 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE III PDF P.18 Q15–21; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[18],
  'printed_key_pdf_page':19,'questions':review,'held_source_questions':{str(n):{'pdf_page':18,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise III p.18: seven cards, one source diagram; production unverified')
if __name__=='__main__':main()
