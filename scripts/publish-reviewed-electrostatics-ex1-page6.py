#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.6 Q35–42; hold unstated dielectric distribution and preserve flux figures."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page6-source-review.json';MANIFEST='pdf-electrostatics-ex1-page6-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z05.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex1z05.json'}
CODES=dict(zip(range(35,43),'ES0040 ES0041 ES0042 ES0043 ES0044 ES0109 ES0114 ES0045'.split()))
FIGURES={'q38-cube-vertices':((113,442,229,544),'b138ba79001658c74b8e38f83a134db4f7e277d1db862d471fef8b44f657a210'),
 'q40-field-plane':((365,182,472,235),'0050ca18cc7764086880410eb374d1263a34634360f1b753691eff2529fea6ba'),
 'q42-isosceles':((378,545,468,614),'761d855c5c6b14b3faf40bf68ca4c47db194df6686ab8c4138bfb8eae23ce322')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={35:'Only the sphere radius and electric field at 20 cm are specified; the dielectric sphere is not said to have uniform volume charge. Its exterior field fixes total charge, but the field at 3 cm depends on the unstated internal distribution. The keyed 120 V/m presupposes uniform volume density, so this cell is not safely canonical.'}
CARDS={
36:('Flux entering and leaving a closed surface has respective positive magnitudes φ₁ and φ₂. What charge is enclosed?',
 ['(φ₁+φ₂)ε₀','(φ₂−φ₁)ε₀','(φ₁+φ₂)/ε₀','(φ₂−φ₁)/ε₀'],2,'Signed outward flux is outgoing minus incoming, φ₂−φ₁. Gauss’s law gives qenc=ε₀(φ₂−φ₁).'),
37:('An electric field E⃗=(5î+2ĵ) N/C crosses an area of 2 m² in the YZ plane. What is electric flux magnitude in SI units?',
 ['10','20','10√2','2√29'],1,'Normal to the YZ plane is along x, so Φ=EₓA=5×2=10 N m²/C.'),
38:('In the source figure, charges 4, 2, 1, 6, 3, 5, 8 and 7 μC are at the eight vertices of a cube. What total outward flux is linked to the cube? Take 1/ε₀=4π×9×10⁹ SI units.',
 ['162π×10⁻³ N m²/C','162π×10³ N m²/C','162π×10⁻⁶ N m²/C','162π×10⁶ N m²/C'],2,'The corner charges total 36 μC; each vertex contributes 1/8 of its charge to the cube’s flux by symmetry. Effective enclosed charge is 4.5 μC; Φ=4.5×10⁻⁶·4π·9×10⁹=162π×10³.'),
39:('A point charge q is placed on the perpendicular through the centre of a square of side a at height a/2. What is the flux through that square?',
 ['q/ε₀','q/(πε₀)','q/(4ε₀)','q/(6ε₀)'],4,'The square is one face of a cube of side a with q at the cube centre. By symmetry each of its six faces receives q/(6ε₀).'),
40:('A square surface of side L is in the plane of the paper. A uniform electric field lies in that same plane, at angle θ to a horizontal side, as pictured. What flux links the square?',
 ['zero','EL²','EL²cosθ','EL²sinθ'],1,'E is tangent to the square plane; E·n̂=0 regardless of its in-plane angle.'),
41:('A charge Q is enclosed by a spherical Gaussian surface of radius R. What happens to its outward flux if the radius is doubled?',
 ['increases fourfold','halves','remains the same','doubles'],3,'The enclosed charge stays Q, so Φ=Q/ε₀ is radius-independent.'),
42:('In the pictured isosceles triangle, +q and −q sit at its base vertices B and C. What is the electric potential at apex A?',
 ['2q/(4πε₀√(a²+b²))','zero','q/(4πε₀√(a²+b²))','−q/(4πε₀√(a²+b²))'],2,'A is equally distant from B and C; the scalar potentials +kq/r and −kq/r cancel.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==360 and idx['chapterCounts']['Physics|Electric Charges and Fields']==63 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==28
 assert set(CODES)==set(range(35,43))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[5].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n==42 else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({38:'q38-cube-vertices',40:'q40-field-plane',42:'q42-isosceles'}[n])] if n in (38,40,42) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':6,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.6 EXCEPT Q35 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[6],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.6: seven cards, three source diagrams, Q35 held; production unverified')
if __name__=='__main__':main()
