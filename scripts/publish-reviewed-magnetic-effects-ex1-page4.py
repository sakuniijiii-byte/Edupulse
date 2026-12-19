#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.4 Q19–27, two source arcs, Q25 held."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page4-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page4-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z03.json'}
# Independently read from the rendered Exercise I p.13 key grid.
PRINT_KEYS_19_TO_27=[1,2,4,3,3,1,3,3,2]
CODES={n:f'MG{n:04}' for n in range(19,28)}
FIGURES={'q20-semicircle':((74,265,268,311),'2da7bd04396ce9134821fcdbb994c070355db2e7ac01f407d7fcc38f9bdb57c9'),
'q24-radial-arc':((351,194,491,279),'21f748b8b2b19986735eb5678cb7e94e14fc4d1540875add1ba08006dda21205')}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={25:'The printed choice 3 says the electric field outside a current-carrying hollow pipe is zero, but no electric-field boundary conditions, resistivity, or driving model are specified. Magnetic Ampère-law symmetry determines B inside an ideal thin cylindrical current shell, not E outside it; DC surface charges and an axial driving field can yield nonzero E outside. Withhold the unqualified electric-field claim.'}
CARDS={
19:('Two concentric circular loops have radii 0.08 m and 0.10 m. Their total field at the centre vanishes. If the outer loop carries 8 A clockwise, what current flows in the inner loop?',
 ['6.4 A anticlockwise','6.4 A clockwise','8 A anticlockwise','3.2 A clockwise'],1,'For cancellation the loops must circulate oppositely and have equal |I|/r. I_inner=8 A×(0.08/0.10)=6.4 A anticlockwise.'),
20:('In the pictured wire, a semicircular arc of radius R is joined to two straight sections lying on its diameter. What is the magnetic-field magnitude at centre A for current I?',
 ['μ₀I/(4π)','μ₀I/(4R)','μ₀I/(4πR)','zero'],2,'The straight sections lie on the diameter through A, so dℓ×r=0 there. The semicircular arc subtends π radians and gives μ₀Iπ/(4πR)=μ₀I/(4R).'),
21:('If the radius of a current-carrying circular coil doubles and its current halves, how does its central field change?',
 ['doubles','quadruples','halves','becomes one fourth'],4,'At fixed turns B∝I/R; (I/2)/(2R) is one quarter of I/R.'),
22:('A single circular loop of radius 1 m carries 2 A. What is the magnetic-field magnitude at its centre?',
 ['μ₀/2','2μ₀','μ₀','μ₀/(2π)'],3,'For a single turn B=μ₀I/(2R)=μ₀×2/(2×1)=μ₀ in SI units of tesla for the given I and R.'),
23:('A horizontal power line 4 m above ground carries 100 A from east to west. What is the magnetic field directly below it?',
 ['2.5×10⁻⁷ T southward','5×10⁻⁶ T northward','5×10⁻⁶ T southward','2.5×10⁻⁷ T northward'],3,'B=μ₀I/(2πr)=5×10⁻⁶ T. Taking east as +x and up as +z, westward current is −x and displacement down is −z, so (−x)×(−z)=−y, southward.'),
24:('In the pictured wire, an arc of radius R subtends π/2 at C; the adjoining straight sections lie along radial lines through C. What field does current i produce at C?',
 ['μ₀i/(8R) into the page','μ₀i/(8R) out of the page','μ₀i/(8πR) into the page','μ₀i/(8πR) out of the page'],1,'The radial straight sections give zero field at C. The clockwise quarter-circle gives B=μ₀i(π/2)/(4πR)=μ₀i/(8R), directed into the page.'),
26:('For an ideal long current-carrying solenoid, which quantity does its internal magnetic field NOT depend on?',
 ['turns per unit length','the solenoid current','the solenoid radius','all three of these'],3,'In the long-solenoid approximation B=μ₀nI inside, where n is turns per length. This depends on n and I, not on cross-sectional radius.'),
27:('The length and the total turn count of an ideal long solenoid are each halved while its current is held fixed. How does its internal magnetic field change?',
 ['doubles','stays the same','halves','becomes one fourth'],2,'B=μ₀(N/L)I for a long solenoid. Halving N and L preserves turns per unit length and therefore B.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][18:27]==PRINT_KEYS_19_TO_27 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==396 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==18
 assert set(CODES)==set(range(19,28))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_19_TO_27[n-19] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({20:'q20-semicircle',24:'q24-radial-arc'}[n])] if n in (20,24) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':4,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.4 Q19–27; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_19_TO_27[n-19],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.4: eight cards, Q25 held, two original figures; production unverified')
if __name__=='__main__':main()
