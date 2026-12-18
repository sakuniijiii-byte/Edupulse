#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.7 Q43–53; conductor potentials and uniform-field circle."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page7-source-review.json';MANIFEST='pdf-electrostatics-ex1-page7-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z06.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex1z06.json'}
CODES=dict(zip(range(43,54),'ES0046 ES0047 ES0048 ES0049 ES0050 ES0051 ES0053 ES0054 ES0055 ES0056 ES0057'.split()))
FIGURES={'q53-uniform-field-circle':((451,652,549,739),'34b302d6f52cf533ae9350b993d147fadade37b7235d59b44cc0794b8345e04e')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
43:('At any point on the perpendicular bisector of the segment joining two equal and opposite point charges, which statement is true?',
 ['the electric field is zero','the electric potential is zero','the electric potential decreases with distance from the midpoint','the field is perpendicular to the charge-joining line'],2,'Distances to +q and −q are equal, so the two scalar potentials cancel. The electric field generally does not vanish.'),
44:('What is electric potential at distance x from the centre inside a charged conducting sphere of radius R and charge Q?',
 ['Q/(4πε₀R)','Q/(4πε₀x)','Qx/(4πε₀R²)','zero'],1,'A conductor in electrostatic equilibrium has constant interior potential equal to its surface value kQ/R.'),
45:('Positive charge is placed on a conductor. How does its electrostatic potential vary through the conductor?',
 ['maximum at the surface','maximum at the centre','same throughout the conductor','maximum between surface and centre'],3,'In electrostatic equilibrium E=0 inside, so there is no potential difference between interior points and surface.'),
46:('What is the electric potential inside a charged spherical conducting shell?',
 ['uniform','proportional to distance from centre','inversely proportional to distance from centre','inversely proportional to squared distance from centre'],1,'Potential is constant throughout the interior of a spherical conducting shell.'),
47:('A charged solid conducting sphere is surrounded by an initially uncharged concentric conducting shell, with potential difference V between their surfaces. If the shell is given charge −3Q while the sphere retains Q, what is their new potential difference?',
 ['V','2V','4V','−2V'],1,'Adding net charge to the outer conductor shifts both conductor potentials by the same amount. The difference depends on central Q and geometry only.'),
48:('Four charges 2 C, −3 C, −4 C and 5 C occupy the four vertices of a square. What can be said about electric field E and potential V at the intersection of diagonals?',
 ['E=0, V=0','E≠0, V=0','E=0, V≠0','E≠0, V≠0'],2,'All vertices are equidistant, so V∝2−3−4+5=0. The four distinct charges cannot make both independent opposing field-pair differences zero, so E≠0.'),
49:('A charged hollow metal sphere of radius 5 cm has surface potential 10 V. What is its electric-field magnitude at its centre?',
 ['50 V/m','10 V/m','5 V/m','zero'],4,'The field inside a conductor is zero even though its potential is nonzero.'),
50:('A conducting sphere of radius R contains total charge Q. What is potential at distance R/2 from its centre?',
 ['zero','Q/(8πε₀R)','Q/(4πε₀R)','Q/(2πε₀R)'],3,'The interior is equipotential at the surface value kQ/R.'),
51:('Charges +Q, −Q, +Q and −Q occupy successive corners of a square. What are electric field E and potential V at its centre?',
 ['E=0, V=0','E=0, V≠0','E≠0, V=0','E≠0, V≠0'],1,'The sum of charges is zero, giving V=0; opposite corners carry equal charges and their field vectors cancel pairwise.'),
52:('Along the x axis, an electric field has magnitude E(x)=(100 N m²/C)/x². What is the potential difference magnitude between x=10 m and x=20 m?',
 ['5 V','10 V','15 V','4 V'],1,'|ΔV|=∫₁₀²⁰100 dx/x²=100(1/10−1/20)=5 V.'),
53:('The source circle lies in a uniform field pointing right. A and C are vertically opposite, B is rightmost and D leftmost. Which potential relation holds?',
 ['VA>VC, VB=VD','VA<VC, VB=VD','VA=VC, VB<VD','VA=VC, VB>VD'],3,'Uniform rightward E means potential decreases with x. A and C have the same x coordinate, while B is to the right of D.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==362 and idx['chapterCounts']['Physics|Electric Charges and Fields']==69 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==29
 assert set(CODES)==set(range(43,54))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[6].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields' if n==49 else 'Electrostatic Potential and Capacitance'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q53-uniform-field-circle')] if n==53 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':7,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.7 Q43–53; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[7],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.7: eleven cards, one source diagram; production unverified')
if __name__=='__main__':main()
