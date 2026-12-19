#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.5 Q26–34; line forces, flux and field-pattern diagrams."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page5-source-review.json';MANIFEST='pdf-electrostatics-ex1-page5-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z04.json'}
CODES=dict(zip(range(26,35),'ES0030 ES0031 ES0032 ES0033 ES0035 ES0036 ES0037 ES0038 ES0039'.split()))
FIGURES={'q29-field-patterns':((69,643,283,731),'0253a51f7b33aa4c50d466f4fcb9bf45043420bc9e2f5ba2ea96e648ae814c74'),
 'q33-gauss-cylinder':((490,427,545,496),'f9b173e5327e9422e92409d26428ba98feae038880a14024b3a4578e534a45d7')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
26:('Two infinitely long parallel wires with linear charge densities λ₁ and λ₂ are separated by R. What is the magnitude of electrostatic force per unit length on either wire, using k=1/(4πε₀)?',
 ['2kλ₁λ₂/R²','2kλ₁λ₂/R','kλ₁λ₂/R²','kλ₁λ₂/R'],2,'A line produces E=λ₁/(2πε₀R)=2kλ₁/R, giving force per unit length λ₂E=2kλ₁λ₂/R.'),
27:('Which statement about electrostatic field lines is correct?',
 ['they emerge from negative charges and end at positive charges','the field is weak where field lines are denser','they are radial for a point charge','they have physical existence'],3,'For an isolated point charge the lines radiate outward or inward. They point from + to −, line density indicates stronger field, and they are representations rather than material objects.'),
28:('A uniformly charged solid sphere of radius R has total charge Q. Which field expressions are correct if r is the distance from its centre?',
 ['E=kQr/R³ for r<R','E=kQ/r² for r≥R','E=0 at all points','both (1) and (2)'],4,'Gauss’s law gives enclosed charge Qr³/R³ inside, hence E=kQr/R³. Outside the sphere E=kQ/r².'),
29:('Which of the four pictured arrangements of electrostatic field lines is impossible?',
 ['pattern (1)','pattern (2)','pattern (3)','pattern (4)'],3,'Pattern (3) contains closed loops. Static electric-field lines cannot form closed curves because the electrostatic field is conservative.'),
30:('A uniformly charged nonconducting solid sphere has radius R. Which statements describe E magnitude versus r: (a) increases for r<R, (b) decreases for 0<r<∞, (c) decreases for R<r<∞, (d) discontinuous at R?',
 ['a and c','c and d','a and b','b and d'],1,'Inside E∝r increases; outside E∝1/r² decreases. E is continuous at the boundary.'),
31:('An enclosed 20 μC charge produces flux φ through a closed surface. If it is replaced with 80 μC inside the same surface, what is the flux?',
 ['4φ','5φ','φ','8φ'],1,'Gauss’s law makes net flux proportional to enclosed charge; 80/20=4.'),
32:('An electric field E⃗=8î+4ĵ+3k̂ crosses a surface of area 100 units lying in the x–y plane. What is its electric flux magnitude?',
 ['800 units','300 units','400 units','1500 units'],2,'The surface normal is along z; flux is E_z A=3×100=300 in the printed units.'),
33:('A charged wire carries Q coulombs per centimetre. It is enclosed symmetrically by a cylindrical Gaussian surface of radius 50 cm and length 1 m, as pictured. What is its total flux?',
 ['Q/ε₀','100Q/ε₀','10Q/(πε₀)','100Q/(πε₀)'],2,'The 1 m segment encloses 100 cm×Q C/cm=100Q C. Total flux through the entire closed cylinder is 100Q/ε₀.'),
34:('If a closed Gaussian surface encloses zero net charge, what does Gauss’s law necessarily say?',
 ['E must be zero on the surface','the number of incoming and outgoing field lines is equal','field lines have net incoming flow','none of these'],2,'The signed net electric flux is zero, meaning inward and outward flux balance, not necessarily E=0 locally.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==359 and idx['chapterCounts']['Physics|Electric Charges and Fields']==54 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==28
 assert set(CODES)==set(range(26,35))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[4].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({29:'q29-field-patterns',33:'q33-gauss-cylinder'}[n])] if n in (29,33) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':5,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.5 Q26–34; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.5: nine cards, two source diagrams; production unverified')
if __name__=='__main__':main()
