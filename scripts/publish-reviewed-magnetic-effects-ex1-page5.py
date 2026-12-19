#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.5 Q28–38; one original cathode-ray diagram."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page5-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page5-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z04.json'}
# Independently read from the rendered Exercise I p.13 printed key.
PRINT_KEYS_28_TO_38=[4,3,4,3,2,2,2,4,3,4,3]
CODES={n:f'MG{n:04}' for n in range(28,39)}
FIGURES={'q35-cathode-rays':((402,303,438,359),'830eaee0b6fde606438eb6389b19635cb83a59d3da17b0ed825580682b2dcd7d')}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={}
CARDS={
28:('If both the number of turns and the current in an otherwise unchanged ideal solenoid are doubled, how does its field change?',
 ['doubles','stays the same','halves','quadruples'],4,'B=μ₀(N/L)I. Doubling N at fixed length doubles turns per length, and doubling I doubles B again, making 4B.'),
29:('A toroid has 1000 turns per metre along its mean circumference and carries 1/(4π) A. What is its approximate magnetic field in tesla?',
 ['10⁻² T','10⁻³ T','10⁻⁴ T','10⁻⁷ T'],3,'B=μ₀nI=(4π×10⁻⁷)(1000)(1/(4π))=10⁻⁴ T.'),
30:('A toroid has mean radius 10 cm, 500 turns and current 0.1 A. What is its magnetic-field magnitude?',
 ['10⁻² T','10⁻⁵ T','10⁻³ T','10⁻⁴ T'],4,'B=μ₀NI/(2πr)=(4π×10⁻⁷)(500)(0.1)/(2π×0.10)=10⁻⁴ T.'),
31:('A long solenoid has length L, average diameter D, and n layers with N turns per layer. For fixed L, turn count and current i, how does its central field depend on D?',
 ['proportional to D','inversely proportional to D','independent of D','proportional to L'],3,'In the long-solenoid approximation B=μ₀(nN/L)i, independent of the cross-section diameter D.'),
32:('A long solenoid has field B. If its current doubles and its turns per centimetre halve, what is its new field?',
 ['B/2','B','2B','4B'],2,'The ideal long-solenoid field B∝nI, and (n/2)(2I)=nI.'),
33:('A long solenoid has 200 turns/cm, current i and field 6.28×10⁻² T. Another has 100 turns/cm and current i/3. What is its field?',
 ['1.05×10⁻⁴ T','1.05×10⁻² T','1.05×10⁻⁵ T','1.05×10⁻³ T'],2,'B₂/B₁=(100/200)(1/3)=1/6. Thus B₂=(6.28×10⁻²)/6≈1.05×10⁻² T.'),
34:('A proton and an alpha particle enter the same uniform magnetic field with velocity perpendicular to the field and follow circles of equal radii. What is their momentum ratio p_proton/p_alpha?',
 ['1','1/2','2','1/4'],2,'For equal radius in the same B, r=p/(|q|B), so p∝|q|. Alpha charge magnitude is 2e and proton is e; the ratio is 1/2.'),
35:('In the pictured arrangement, cathode rays travel to the right between a north pole above and a south pole below. In which direction are the electron rays deflected?',
 ['their speed increases','their speed decreases','toward the south pole','out of the paper, perpendicular to its plane'],4,'The magnetic field points down from N to S. For a positive charge travelling right, v×B is into the paper; the negative electron force reverses it to out of the paper, conventionally described as upward perpendicular to the page. A magnetic force does not change speed.'),
36:('Which has the highest cyclotron frequency in a given uniform transverse magnetic field?',
 ['a proton','an alpha particle','an electron','a neutron'],3,'Cyclotron frequency magnitude is |q|B/(2πm). The electron’s charge-to-mass ratio far exceeds those of proton and alpha particle; neutron charge is zero.'),
37:('Which particle experiences the largest magnetic force when all are projected at the same perpendicular speed into the same magnetic field?',
 ['electron','proton','He⁺','Li²⁺'],4,'At common v perpendicular to B, force magnitude is |q|vB. Electron, proton and He⁺ have magnitude e; Li²⁺ has 2e.'),
38:('At equal speeds in the same transverse magnetic field, which has the more strongly curved path: alpha rays or beta rays?',
 ['equally curved','alpha rays','beta rays','neither'],3,'Trajectory curvature is |q|B/(mv). The light beta particle (electron) has vastly greater |q|/m than the massive alpha particle and therefore bends more sharply at the same speed.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][27:38]==PRINT_KEYS_28_TO_38 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==397 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==26
 assert set(CODES)==set(range(28,39))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[4].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Moving Charges and Magnetism'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_28_TO_38[n-28] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q35-cathode-rays')] if n==35 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':5,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.5 Q28–38; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_28_TO_38[n-28],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.5: eleven cards, one cathode-ray source diagram; production unverified')
if __name__=='__main__':main()
