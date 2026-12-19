#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise III p.17 Q8–14; hold conflicting potential ranking and undefined work convention."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex3-page17-source-review.json';MANIFEST='pdf-electrostatics-ex3-page17-chapter-manifest.json'
CHAPTERS={'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex3z02.json'}
CODES=dict(zip(range(8,15),'ES0164 ES0166 ES0167 ES0168 ES0169 ES0171 ES0172'.split()))
FIGURES={'q8-isosceles':((211,91,293,151),'3ec84f61544824091039478f0e005ecdca3a96fb7de8a4b4b3829cd6aa25d648'),
 'q13-dipole-points':((390,281,463,361),'238711546ce98bb7e7872070768e0d27b7e3085f9cc6a69f0cfbbf583c43b864')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex3-{name}.png'
HELD={
12:'All charges are at equal distance from their respective origins. From the rendered diagrams V1∝(+2−9)q=−7q, V2∝(−2−3)q=−5q, V3∝(−2−2−3)q=−7q and V4∝(+2−6+1−5)q=−8q. Thus V2>V1=V3>V4; the keyed strict choice (3), V2>V1>V4>V3, contradicts the diagrams.',
14:'The field points right because equipotential values fall from 80 V to 40 V, but the stem asks for “work done” as an electron is made to move without specifying work by the electric field or by an external mover. Those two works have opposite signs and reverse the requested ranking; printed key (3) presupposes the external-work convention.'}
CARDS={
8:('In the source right-isosceles triangle, two +q charges are at leg endpoints a apart, and Q is at the upper vertex a from one +q and a√2 from the other. What Q makes total electrostatic potential energy zero?',
 ['−q/(1+√2)','−2q/(2+√2)','−2q','+q'],2,'The +q pair contributes kq²/a. The Q interactions sum kQq(1/a+1/(a√2)); setting total zero gives Q=−q/(1+1/√2)=−2q/(2+√2).'),
9:('A conducting sphere of radius 10 cm has potential V at a point 5 cm from its centre. What is its potential 15 cm from the centre?',
 ['3V','(3/2)V','(2/3)V','V/3'],3,'Inside the conductor potential equals surface potential kQ/0.10. Outside at 0.15 m it is kQ/0.15=(2/3)V.'),
10:('Eight identical charges −q sit at the corners of a cube of side b. What is the potential energy of a charge +q at its centre?',
 ['−4√2q²/(√3πε₀b)','−8√2q²/(√3πε₀b)','−4q²/(√3πε₀b)','8√2q²/(4πε₀b)'],3,'Centre-to-corner radius is √3b/2. Sum of eight pair energies is −8kq²/(√3b/2)=−4q²/(√3πε₀b).'),
11:('A conducting spherical shell of radius R carries charge q and contains a central point charge Q. What is potential at a point distance R/2 from the centre?',
 ['2(q+Q)/(4πε₀R)','2Q/(4πε₀R)','2Q/(4πε₀R)−2q/(4πε₀R)','2Q/(4πε₀R)+q/(4πε₀R)'],4,'Central charge contributes kQ/(R/2)=2kQ/R. The spherical shell and induced charges contribute net kq/R at interior points, hence k(2Q+q)/R.'),
13:('Four points a,b,c,d are equally distant from the centre of the pictured dipole with +q above and −q below. Which potential relation holds?',
 ['Va>Vb>Vc>Vd','Va>Vb=Vd>Vc','Va=Vc>Vb=Vd','Vb=Vd>Va>Vc'],2,'On the perpendicular bisector the potentials at b,d cancel to zero. Above +q, Va>0; below −q, Vc<0.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==341 and idx['chapterCounts']['Physics|Electric Charges and Fields']==5 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==2
 assert set(CODES)==set(range(8,15))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[16].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig({8:'q8-isosceles',13:'q13-dipole-points'}[n])] if n in (8,13) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex3','sourcePdf':PDF,'sourcePage':17,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.17 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE III PDF P.17 EXCEPT Q12/Q14 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[17],
  'printed_key_pdf_page':19,'questions':review,'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise III p.17: five cards, two source diagrams, Q12/Q14 held; production unverified')
if __name__=='__main__':main()
