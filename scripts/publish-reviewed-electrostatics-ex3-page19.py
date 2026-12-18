#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise III p.19 Q22–24; conductor, Gauss flux and square potential checks."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex3-page19-source-review.json';MANIFEST='pdf-electrostatics-ex3-page19-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex3z04.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex3z04.json'}
CODES=dict(zip(range(22,25),'ES0181 ES0104 ES0115'.split()))
FIGURES={'q23-cylinder-flux':((106,404,226,449),'1ea300dcf851bb82b1bdb60d38be21f8ad94b52646653103840975fc7c7cc2c5'),
 'q24-square-charges':((363,143,480,219),'64a32e0f7df3dbd13416cd9acffca85e2326754124141a71f01c823fbf6a3c75')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex3-{name}.png'
HELD={}
CARDS={
22:('A hollow spherical conducting shell of inner radius r₁ and outer radius r₂ has total charge Q. A point charge −q is at its centre. What are its inner and outer surface charge densities respectively?',
 ['q/(4πr₁²) and q/(4πr₂²)','−q/(4πr₁²) and (Q+q)/(4πr₂²)','q/(4πr₁²) and (Q−q)/(4πr₂²)','zero and (Q−q)/(4πr₂²)'],3,'To make E zero within metal, the inner face acquires +q. Conservation of the shell’s charge Q leaves Q−q on its outer face.'),
23:('A hollow cylinder encloses a charge q symmetrically. If φ is the electric flux through the curved surface B, what is the flux through either planar end surface A, as pictured?',
 ['q/ε₀−φ','(q/ε₀−φ)/2','q/(2ε₀)','φ/3'],2,'Gauss’s law gives ΦA+ΦB+ΦC=q/ε₀; symmetric placement implies ΦA=ΦC, so ΦA=(q/ε₀−φ)/2.'),
24:('In the source square of side 2L, +q is at both left corners and −q at both right corners. What is electric potential at A, the midpoint of the left edge?',
 ['(1/(4πε₀))·(2q/L)(1+√5)','(1/(4πε₀))·(2q/L)(1+1/√5)','(1/(4πε₀))·(2q/L)(1−1/√5)','zero'],3,'The two left charges each lie L from A; the two right charges each lie √5 L from A. Sum of kq/r terms is (2kq/L)(1−1/√5).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==344 and idx['chapterCounts']['Physics|Electric Charges and Fields']==9 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==10
 assert set(CODES)==set(range(22,25))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[18].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields' if n in (22,23) else 'Electrostatic Potential and Capacitance'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig({23:'q23-cylinder-flux',24:'q24-square-charges'}[n])] if n in (23,24) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex3','sourcePdf':PDF,'sourcePage':19,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.19 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':19,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE III PDF P.19 Q22–24; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[19],
  'printed_key_pdf_page':19,'questions':review,'held_source_questions':{str(n):{'pdf_page':19,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise III p.19: three cards, two source diagrams; production unverified')
if __name__=='__main__':main()
