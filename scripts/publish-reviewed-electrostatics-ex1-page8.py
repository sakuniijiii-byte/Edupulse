#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.8 Q54–63; potential slopes, charge energy and original graphs."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page8-source-review.json';MANIFEST='pdf-electrostatics-ex1-page8-chapter-manifest.json'
CHAPTERS={'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex1z07.json'}
CODES=dict(zip(range(54,64),'ES0058 ES0059 ES0060 ES0062 ES0064 ES0066 ES0067 ES0068 ES0070 ES0073'.split()))
FIGURES={'q61-potential-graph':((339,127,503,251),'5f73f98c0a335adb1277794eedc6b520481d40b98dfcc102be6b0c935362a87e'),
 'q62-equipotential-paths':((392,435,487,514),'d19a572bf67904c040a3f8b8bffb2af8c122f0a57749f52eb5f2defc9159121c'),
 'q63-work-paths':((464,675,541,738),'ff4c70aca4b0e4584249d7d49f9d60afbb1d9513cc90a85dabf1bdb1230530fc')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
54:('A uniform field points along +x. A is at origin, B at x=+1 cm, and C at y=+1 cm. Which potential inequality is true?',
 ['VA<VB','VA>VB','VA<VC','VA>VC'],2,'Potential decreases along the electric-field direction, so VA>VB. A and C share x=0 and have equal potential.'),
55:('Potential along x is V(x)=5x²−10x−9 volts, with x in metres. What is electric-field magnitude at x=1 m?',
 ['20 V/m','6 V/m','11 V/m','zero'],4,'Eₓ=−dV/dx=−(10x−10), which vanishes at x=1 m.'),
56:('At some point a point charge produces electric potential 600 V and field magnitude 200 N/C. What is its charge magnitude, using k=9×10⁹ SI units?',
 ['3 μC','30 μC','0.2 μC','0.5 μC'],3,'For a point charge E/V=1/r, so r=600/200=3 m; Q=Vr/k=0.2 μC.'),
57:('Charges 2q, −q and −q sit at the vertices of an equilateral triangle. At its centre, which combination of electric field and potential is correct?',
 ['field zero, potential nonzero','field nonzero, potential zero','both zero','both nonzero'],2,'Equal centre-to-vertex distances give V∝2q−q−q=0. Field vectors do not cancel because 2q differs from the two −q charges.'),
58:('Potential V(x,y,z)=6x−8xy²−8y+6yz−4z² volts. What is the magnitude of force on a 2 C charge at the origin?',
 ['2 N','6 N','8 N','20 N'],4,'At the origin ∇V=(6,−8,0); |E|=√(6²+8²)=10 N/C. Therefore |F|=20 N.'),
59:('Two conducting spheres of radii r₁ and r₂ have equal electric-field magnitude just outside their surfaces. What is their potential ratio V₁/V₂?',
 ['r₁²/r₂²','r₂²/r₁²','r₁/r₂','r₂/r₁'],3,'For each sphere E=kQ/r² and V=kQ/r=Er. Equal E means V∝r.'),
60:('A charged hollow metal sphere has radius r. If the potential difference between its surface and a point at 3r is V, what is field magnitude at 3r?',
 ['V/(6r)','V/(4r)','V/(3r)','V/(2r)'],1,'The surface and 3r potentials are kQ/r and kQ/(3r), so V=2kQ/(3r). E(3r)=kQ/(9r²)=V/(6r).'),
61:('The source graph gives potential V versus x in metres. What is Eₓ at x=13 m, on the descending segment from (12 m,30 V) to (16 m,10 V)?',
 ['7.5 V/m','−7.5 V/m','5 V/m','−5 V/m'],3,'Slope is (10−30)/(16−12)=−5 V/m. Eₓ=−dV/dx=+5 V/m.'),
62:('Charge Q is at the centre of the source circle. Another charge travels from A to B, C, D or E on the circumference. How does the work depend on the chosen path?',
 ['minimum along AB','minimum along AD','minimum along AE','zero along each path'],4,'All circumference points are equally far from central Q and have equal potential. Electrostatic work between A and any of them is zero.'),
63:('In the source path A→B→C, work to bring a charge from A to B is 2 J and from B to C is −3 J. What is work from C to A?',
 ['−1 J','1 J','2 J','5 J'],2,'Work along A→C is 2+(−3)=−1 J. Reversing endpoints gives +1 J for C→A.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==364 and idx['chapterCounts']['Physics|Electric Charges and Fields']==70 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==39
 assert set(CODES)==set(range(54,64))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[7].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({61:'q61-potential-graph',62:'q62-equipotential-paths',63:'q63-work-paths'}[n])] if n in (61,62,63) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':8,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.8 Q54–63; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.8: ten cards, three source diagrams; production unverified')
if __name__=='__main__':main()
