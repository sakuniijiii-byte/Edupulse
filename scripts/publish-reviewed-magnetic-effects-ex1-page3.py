#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.3 Q10–18 and printed-key cells 10–18."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page3-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page3-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z02.json'}
# Independently read from the rendered printed Exercise I key grid on PDF p.13.
PRINT_KEYS_10_TO_18=[3,3,4,3,1,3,1,4,4]
CODES={n:f'MG{n:04}' for n in range(10,19)}
FIGURES={'q10-two-wires':((109,108,226,176),'276683c0d3b68ab8ef2a74c8d82355aae45115051013c0eb88ae9ff7db142218')}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={}
CARDS={
10:('In the pictured arrangement, two long straight wires 5 m apart carry 5 A and 2.5 A upward. Point P is 2.5 m from each. What is the net magnetic field at P?',
 ['μ₀/(4π) out of the page','μ₀/π into the page','μ₀/(2π) into the page','μ₀/(2π) out of the page'],3,'At P the left wire gives μ₀(5)/(2π×2.5) into the page and the right wire gives μ₀(2.5)/(2π×2.5) out. Their difference is μ₀/(2π) into the page.'),
11:('A 1 A current flows in an infinitely long straight wire. What magnetic-field magnitude does it produce 1 m from the wire?',
 ['2×10⁻³ T','2/10 T','2×10⁻⁷ T','2π×10⁻⁶ T'],3,'B=μ₀I/(2πr)=(4π×10⁻⁷)(1)/(2π×1)=2×10⁻⁷ T.'),
12:('Two infinitely long parallel wires carry equal currents in the same direction. What is the net magnetic field at the midpoint between them?',
 ['twice the field from each wire','half the field from each wire','the square of the field from each wire','zero'],4,'At the midpoint, both wires have equal-distance equal-magnitude fields in opposite directions by the right-hand rule, so they cancel.'),
13:('A closely wound 25-turn flat circular coil of diameter 10 cm carries 4 A. What is its magnetic field at the centre?',
 ['1.679×10⁻⁵ T','2.028×10⁻⁴ T','1.257×10⁻³ T','1.512×10⁻⁶ T'],3,'B=μ₀NI/(2r) with r=0.05 m, N=25 and I=4 A gives 4π×10⁻⁴ T≈1.257×10⁻³ T.'),
14:('A long straight wire carrying π A produces a magnetic field of 5×10⁻⁵ T. How far is the measurement point from the wire axis?',
 ['10⁴μ₀ m','10⁵μ₀ m','10⁶μ₀ m','10⁸μ₀ m'],1,'From B=μ₀I/(2πr) with I=π A, r=μ₀/(2×5×10⁻⁵) m=10⁴μ₀ m (about 1.26 cm).'),
15:('For a current-carrying circular coil of radius R, what is B at an axial point R away from the centre divided by B at the centre?',
 ['(1/2)^(1/2)','1/2','(1/2)^(3/2)','1/4'],3,'B(x)/B(0)=[R²/(R²+x²)]^(3/2). At x=R this is (1/2)^(3/2).'),
16:('The current in a circular coil is doubled while its number of turns is halved, without changing its radius. How does its central magnetic field change?',
 ['it remains the same','it becomes four times as large','it becomes half as large','it doubles'],1,'At fixed radius B=μ₀NI/(2R), so changing N to N/2 and I to 2I leaves their product NI unchanged.'),
17:('Which statement about the magnetic field at the centre of a circular current loop is NOT true?',
 ['it is proportional to current','it is inversely proportional to radius','it is proportional to the number of turns','none of these statements is false'],4,'B=μ₀NI/(2R). The first three dependencies are all true for otherwise fixed conditions, so none is false.'),
18:('At a point on the axis of a circular current loop of radius R, very far from its centre (r≫R), how does the magnetic-field magnitude depend on r?',
 ['1/r','1/r^(3/2)','1/r²','1/r³'],4,'B(r)=μ₀IR²/[2(R²+r²)^(3/2)]. For r≫R, the denominator approaches r³, giving the far-field dipole scaling 1/r³.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][9:18]==PRINT_KEYS_10_TO_18 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==395 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==9
 assert set(CODES)==set(range(10,19))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[2].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_10_TO_18[n-10] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q10-two-wires')] if n==10 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':3,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.3 Q10–18; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_10_TO_18[n-10],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.3: nine cards, one original two-wire figure; production unverified')
if __name__=='__main__':main()
