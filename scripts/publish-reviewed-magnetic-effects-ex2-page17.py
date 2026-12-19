#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise II PDF p.17 Q23–29 (printed p.68)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page17-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page17-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a04.json'}
# Read directly from the complete Exercise II grid on PDF p.20, not just the intake text layer.
KEY=[4,2,1,3,2,3,1]
CODES={23:'MG0342',24:'MG0343',25:'MG0344',26:'MG0345',27:'MG0346',28:'MG0347',29:'MG0348'}
BOXES={'q23-wire-electron':(108,189,224,318),'q27-three-wires':(378,273,467,394)}
HELD={
 24:'The complete magnetic-field vector is underdetermined by F=q(v×B): any component parallel to v may be added without changing the force. Printed choice 2 is one possible field, but the stem gives no condition that fixes the parallel component.',
 26:'The stem claims any paramagnetic material has susceptibility inversely proportional to T. Curie-law localized-moment paramagnets do, but Pauli paramagnets need not. Printed choice 3 is not universally valid as stated.'
}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
# Q23's original figure draws velocity perpendicular to its horizontal wire, in
# conflict with the word "parallel"; either geometry gives the same force magnitude.
CARDS={
23:('An infinitely long straight wire carries 5 A. An electron at perpendicular distance 20 cm moves at 10⁵ m/s as shown in the source diagram. What is the magnitude of its magnetic force?',
 ['4×10⁻²⁰ N','8π×10⁻²⁰ N','4π×10⁻²⁰ N','8×10⁻²⁰ N'],4,
 'At 0.20 m, B=μ₀I/(2πr)=5×10⁻⁶ T. Velocity along the printed arrow (or along the wire as stated in the prose) is perpendicular to B, so |e|vB=8×10⁻²⁰ N. The prose and source arrow differ in direction but not magnitude.',['q23-wire-electron']),
25:('A wire of length 12a is wound into either an equilateral-triangle coil of side a or a square coil of side a, both carrying current I. What are their respective magnetic moments?',
 ['√3 Ia² and 3 Ia²','3 Ia² and Ia²','3 Ia² and 4 Ia²','4 Ia² and 3 Ia²'],1,
 'The wire makes 4 triangular turns of area √3a²/4, and 3 square turns of area a². Both moments are number of turns × current × area.',[]),
27:('Three parallel wires carry equal currents i along +y. The middle wire, initially midway between two others a distance d away on either side, is displaced a distance z along the z-axis. What is its net magnetic force per unit length?',
 ['μ₀i²z/[2π(d²+z²)]','μ₀i²z/[π(d²+z²)]','μ₀i²/[2π√(d²+z²)]','μ₀i²/[π√(d²+z²)]'],2,
 'Each outer wire attracts the middle wire with force per length μ₀i²/(2π√(d²+z²)). Their horizontal components cancel and vertical components add, giving μ₀i²z/[π(d²+z²)], toward the original plane.',['q27-three-wires']),
28:('A long straight current-carrying wire is bent through a right angle. What is the field magnitude a height d above the bend?',
 ['μ₀I/(2πd)','√2μ₀I/(2πd)','μ₀I/(2√2πd)','μ₀I/(4√2πd)'],3,
 'Each semi-infinite perpendicular arm contributes μ₀I/(4πd) at the point directly above their common end. The two field vectors are perpendicular, so the magnitude is √2μ₀I/(4πd)=μ₀I/(2√2πd).',[]),
29:('A long solenoid has 100 turns per millimetre and carries 1 A. What is the field at its centre?',
 ['12.56×10⁻² T','12.56×10⁻⁴ T','6.28×10⁻⁴ T','6.28×10⁻² T'],1,
 'The turn density is 10⁵ m⁻¹, hence B=μ₀nI=4π×10⁻⁷×10⁵=12.56×10⁻² T.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['text_layer_key_candidate'][22:29]==KEY and sec['candidate_key_cells']==44
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==412 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==94 and idx['chapterCounts']['Physics|Magnetism and Matter']==41
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(23,30)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[16].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[16].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert (R/'images'/fig(name)).read_bytes()==raw,name
 existing_ids=set();existing_stems=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if q.get('id'):existing_ids.add(q['id'])
   if isinstance(q.get('q'),str):existing_stems.add(norm(q['q']))
 assert all(norm(card[0]) not in existing_stems for card in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 figure_sha={name:sha((R/'images'/fig(name)).read_bytes()) for name in BOXES}
 for n,(stem,options,answer,check,figs) in CARDS.items():
  chapter='Moving Charges and Magnetism'
  assert answer==KEY[n-23] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex2-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex2','sourcePdf':PDF,'sourcePage':17,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.17 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE II PDF P.17 Q23–29; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':20,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n],
   'printed_key':KEY[n-23],'chapter':'Magnetism and Matter' if n==26 else 'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':figure_sha,'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),'chapter_bank_files':CHAPTERS,
  'new_questions':len(review),'new_ordered_choices':len(review)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in BOXES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise II p.17: five cards, Q24/Q26 held, two source figures; production unverified')
if __name__=='__main__':main()
