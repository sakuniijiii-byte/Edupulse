#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise II p.11 Q1–8; rendered AIPMT/NEET questions."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex2-page11-source-review.json';MANIFEST='pdf-electrostatics-ex2-page11-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex2z01.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex2z01.json'}
CODES=dict(zip(range(1,9),'ES0127 ES0128 ES0129 ES0130 ES0134 ES0137 ES0138 ES0144'.split()))
FIGURES={'q6-equipotentials':((300,139,550,262),'ac2a765906207359ab2e8bacec365a7a5e448c85fcff614b7cb9196f5c6f736d')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex2-{name}.png'
HELD={}
CARDS={
1:('A conducting sphere of radius R carries charge Q. What are the electric potential and electric field at its centre, respectively?',
 ['Zero and Q/(4πε₀R²)','Q/(4πε₀R) and zero','Q/(4πε₀R) and Q/(4πε₀R²)','both zero'],2,'Potential is constant throughout the conductor and equals its surface value kQ/R; the internal electrostatic field vanishes.'),
2:('In a region V(x,y,z)=6x−8xy−8y+6yz volts, with coordinates in metres. What is the magnitude of the electric force on a 2 C charge at (1,1,1)?',
 ['6√5 N','30 N','24 N','4√35 N'],4,'At (1,1,1), ∇V=(−2,−10,6), so |E|=√140=2√35 N/C and |F|=2|E|=4√35 N.'),
3:('An electric field acts radially outward with magnitude E=Ar. What charge is enclosed in a sphere of radius a centred at its origin?',
 ['Aε₀a²','4πε₀Aa³','ε₀Aa³','4πε₀Aa²'],2,'Gauss’s law: q=ε₀E(a)4πa²=4πε₀Aa³.'),
4:('In a region the potential is V(x,y,z)=6xy−y+2yz volts. What electric field vector in N/C is present at (1,1,0)?',
 ['−(6î+9ĵ+k̂)','−(3î+5ĵ+3k̂)','−(6î+5ĵ+2k̂)','−(2î+3ĵ+k̂)'],3,'E⃗=−∇V; at (1,1,0), the derivatives are (6,5,2), giving the third choice.'),
5:('A dipole of length 2 cm in a field 2×10⁵ N/C makes an angle 30° and experiences torque 4 N m. What is the magnitude of charge on either end?',
 ['5 mC','7 μC','8 mC','2 mC'],4,'τ=qLEsinθ. Hence q=4/(0.02·2×10⁵·½)=0.002 C=2 mC.'),
6:('A positive charge moves from A to B in each of the four source equipotential diagrams (a)–(d). Which statement about the required work is correct?',
 ['In all four cases the work done is the same','Minimum work is required in (a)','Maximum work is required in (b)','Maximum work is required in (c)'],1,'Each A lies on a 10 V surface and each B on a 40 V surface. External work is qΔV=30q in every case; the path and surface spacing do not affect it.'),
7:('If proton and electron charges differ slightly, one −e and the other +(e+Δe), what is the order of Δe for electrostatic repulsion between two hydrogen atoms to balance their gravitational attraction? Take hydrogen mass 1.67×10⁻²⁷ kg.',
 ['10⁻²³ C','10⁻³⁷ C','10⁻⁴⁷ C','10⁻²⁰ C'],2,'Each neutral-looking atom has residual charge Δe. k(Δe)²/r²=GmH²/r² gives Δe=mH√(G/k)≈1.4×10⁻³⁷ C.'),
8:('An electron falls from rest through h in an upward uniform electric field E. The field is reversed, then a proton falls from rest through the same h. How does the electron’s fall time compare with the proton’s?',
 ['smaller','5 times greater','10 times greater','equal'],1,'Both electric forces act downward in their respective trials. Acceleration is g+eE/m; the much lighter electron has greater acceleration and less time for the same distance.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==36
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==346 and idx['chapterCounts']['Physics|Electric Charges and Fields']==11 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==11
 assert set(CODES)==set(range(1,9))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[10].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n in (1,2,4,6) else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q6-equipotentials')] if n==6 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex2','sourcePdf':PDF,'sourcePage':11,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.11 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE II PDF P.11 Q1–8; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[11],
  'printed_key_pdf_page':15,'questions':review,'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise II p.11: eight cards, one source diagram; production unverified')
if __name__=='__main__':main()
