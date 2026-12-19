#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.9 Q64–75; charge motion and source deflection schematic."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page9-source-review.json';MANIFEST='pdf-electrostatics-ex1-page9-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z08.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex1z08.json'}
CODES=dict(zip(range(64,76),'ES0074 ES0075 ES0076 ES0078 ES0079 ES0080 ES0081 ES0082 ES0084 ES0085 ES0086 ES0087'.split()))
FIGURES={'q71-field-deflections':((343,222,545,278),'ad99045eaec7c60d944d8acf84c8dae0c68d36003e7a58da56733a8e6353f628')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
64:('An external agent does 15 J of work against an electric field to move charge +0.01 C from A to B. What is VB−VA?',
 ['1500 V','−1500 V','0.15 V','none of these'],1,'Quasistatic work against the field increases potential energy by 15 J. ΔV=Wext/q=15/0.01=1500 V.'),
65:('A 5 C charge experiences force 2000 N in a uniform field. What is the potential-difference magnitude between two points 2 cm apart along the field?',
 ['8 V','80 V','800 V','8000 V'],1,'E=F/q=400 V/m and |ΔV|=Ed=400×0.02=8 V.'),
66:('As the separation between two point charges increases, how can their electrostatic potential energy change?',
 ['increases','decreases','remains unchanged','may increase or decrease'],4,'U=kq₁q₂/r. For like charges it decreases toward zero; for unlike charges its negative value increases toward zero.'),
67:('An electron enters a uniform electric field with its initial velocity in the direction of the field lines. What happens immediately to its speed?',
 ['it travels in a circle','it follows a parabola','its speed decreases','its speed increases'],3,'An electron’s electric force is opposite the field and initially opposite its velocity; it decelerates at entry.'),
68:('An electron and a proton are released in the same uniform electric field. What is the ratio of their acceleration magnitudes aₑ/aₚ?',
 ['unity','zero','mₚ/mₑ','mₑ/mₚ'],3,'Both feel the same force magnitude eE. Since a=eE/m, their acceleration ratio is mₚ/mₑ.'),
69:('A particle of mass m and charge q starts at rest in a uniform electric field E. What is its kinetic energy after time t?',
 ['2E²t²/(mq)','E²q²t²/(2m)','Eq²m/(2t²)','Eqm/(2t)'],2,'Acceleration is qE/m, speed qEt/m and kinetic energy ½m(qEt/m)²=q²E²t²/(2m).'),
70:('A charge q is displaced by Y along the direction of a uniform electric field E. What is the work done by the field?',
 ['qEY','qY/E','qE/Y','Y/(qE)'],1,'The electric force qE is parallel to the displacement; work is qEY.'),
71:('The source sketch shows positive particle 1 entering the field region from the left and bending toward Top. In which directions do negative particle 2 entering from left, positive particle 3 entering from right and negative particle 4 entering from right bend, respectively?',
 ['Down, Top, Down','Down, Down, Top','Top, Top, Down','Top, Down, Down'],1,'Positive 1 curves toward Top, so E points upward. Negatives 2 and 4 bend Down, while positive 3 bends Top regardless of initial horizontal direction.'),
72:('For an ideal electric dipole, how do potential and electric field at fixed non-nodal angle scale with distance r?',
 ['r and r⁻¹','r⁻¹ and r⁻²','r⁻² and r⁻³','r⁻² and r⁻²'],3,'Dipole potential scales as p cosθ/r² and dipole electric field scales as p/r³ in the far field.'),
73:('At what angle between electric dipole moment p⃗ and a uniform electric field E⃗ is torque magnitude maximum?',
 ['90°','0°','180°','45°'],1,'Torque magnitude τ=pE sinθ, maximized at 90°.'),
74:('What is the ratio of electric-field magnitudes at equal distant points on the axial and equatorial lines of a short dipole?',
 ['1:2','2:1','4:1','1:4'],2,'The far axial field is 2kp/r³ while the equatorial field magnitude is kp/r³.'),
75:('A dipole has charge magnitude q=2×10⁻⁶ C and separation d=0.01 m. What is its maximum torque in E=5×10⁵ N/C?',
 ['1×10⁻³ N m⁻¹','10×10⁻³ N m⁻¹','10×10⁻³ N m','1×10⁻⁴ N m'],3,'p=qd=2×10⁻⁸ C m and τmax=pE=10⁻² N m=10×10⁻³ N m. The second alternative has the wrong unit.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==365 and idx['chapterCounts']['Physics|Electric Charges and Fields']==70 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==49
 assert set(CODES)==set(range(64,76))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[8].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n<=66 else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q71-field-deflections')] if n==71 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':9,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.9 Q64–75; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electric Charges and Fields','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.9: twelve cards, one source diagram; production unverified')
if __name__=='__main__':main()
