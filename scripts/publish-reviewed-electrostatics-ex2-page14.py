#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise II p.14 Q23–30; render diagrams and check spherical/dipole laws."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex2-page14-source-review.json';MANIFEST='pdf-electrostatics-ex2-page14-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex2z04.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex2z04.json'}
CODES=dict(zip(range(23,31),'ES0240 ES0241 ES0242 ES0243 ES0244 ES0245 ES0246 ES0247'.split()))
FIGURES={'q25-dipole':((100,326,239,360),'c0c2e0e501087bebc4f08fa41162acf3ce616cec0a1d58f00d378b46e2655aac'),
 'q29-hexagon':((347,340,477,436),'16b122814df53647a8e1d68328c27415d93dd7c65b4c3605a681d4d6db3c597b')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex2-{name}.png'
HELD={}
CARDS={
23:('Two isolated hollow conducting spheres of radii R₁ and R₂ with R₁ much larger than R₂ have equal charges. Which sphere has the higher potential?',
 ['the smaller sphere','equal on both spheres','depends on material property','the bigger sphere'],1,'For equal isolated charges, V=kQ/R; the smaller sphere has higher potential.'),
24:('What angle do electric field lines make with an equipotential surface?',
 ['45°','90°','180°','0°'],2,'The tangential electric field must vanish on an equipotential; the field meets it normally.'),
25:('Two point charges −q and +q form the pictured dipole separated by L. For distance R much greater than L, how does electric field magnitude vary with R?',
 ['1/R³','1/R⁴','1/R⁶','1/R²'],1,'The leading far-field dipole term E∝p/R³. The monopole term cancels for equal opposite charges.'),
26:('Twelve equal point charges q are equally spaced on a circle of radius r. One is removed. What is the magnitude of net electric field at its centre?',
 ['13q/(4πε₀r²)','zero','q/(4πε₀r²)','12q/(4πε₀r²)'],3,'The original full ring has zero field by symmetry. Removing one charge leaves the negative of its former field, magnitude kq/r².'),
27:('A hollow metal sphere of radius R has charge +Q on its outer surface. What is the potential at distance R/3 from its centre?',
 ['3Q/(4πε₀R)','Q/(4πε₀·3R)','Q/(4πε₀R)','Q/(4πε₀·9R)'],3,'All interior points of a charged conductor are at its surface potential kQ/R.'),
28:('A particle +q launched toward a stationary +Q with speed v turns back at minimum distance r. If launched with speed 2v instead, what is its minimum distance?',
 ['r/2','r/16','r/8','r/4'],4,'Initial kinetic energy is proportional to v²; at closest approach it equals kqQ/r. Quadrupling energy quarters r.'),
29:('Six charges +q, −q, +q, −q, +q, −q sit alternately at the vertices of the pictured regular hexagon of side d. What external work brings charge q₀ from infinity to its centre?',
 ['zero','−q²/(4πε₀d)','−q²(3−1/√2)/(4πε₀d)','−q²(6−1/√2)/(4πε₀d)'],1,'All vertices are equally distant from the centre and sum to zero net charge, so Vcentre=0 and work q₀Vcentre=0.'),
30:('The ratio of electrostatic to gravitational force between an electron and proton is 2.4×10³⁹. What is the approximate ratio of Coulomb constant k to gravitational constant G? Use e=1.6×10⁻¹⁹ C, mₑ=9.11×10⁻³¹ kg, mₚ=1.67×10⁻²⁷ kg.',
 ['10²⁰','10³⁰','10⁴⁰','10'],1,'From Fe/Fg=(k/G)e²/(mₑmₚ), k/G=2.4×10³⁹mₑmₚ/e²≈1.4×10²⁰.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==36
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==352 and idx['chapterCounts']['Physics|Electric Charges and Fields']==21 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==22
 assert set(CODES)==set(range(23,31))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[13].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n in (23,27,28,29) else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig({25:'q25-dipole',29:'q29-hexagon'}[n])] if n in (25,29) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex2','sourcePdf':PDF,'sourcePage':14,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.14 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE II PDF P.14 Q23–30; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[14],
  'printed_key_pdf_page':15,'questions':review,'held_source_questions':{str(n):{'pdf_page':14,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electric Charges and Fields','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Electrostatics Exercise II p.14: eight cards, two source diagrams; production unverified')
if __name__=='__main__':main()
