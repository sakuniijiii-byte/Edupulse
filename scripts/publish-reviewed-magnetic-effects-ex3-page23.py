#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.23 Q14–21 (printed p.74)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page23-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page23-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a03.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[4,2,2,4,2,1,1,1]
CODES={14:'MG0238',15:'MG0239',16:'MG0240',17:'MG0242',18:'MG0243',19:'MG0245',20:'MG0246',21:'MG0247'}
BOXES={'q16-option-a':(74,447,180,515),'q16-option-b':(185,447,292,515),
 'q16-option-c':(74,520,180,588),'q16-option-d':(185,520,292,588),
 'q19-option-a':(330,255,440,332),'q19-option-b':(441,255,551,332),
 'q19-option-c':(330,337,440,414),'q19-option-d':(441,337,551,406)}
HELD={}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
14:('H⁺, He⁺ and O²⁺ ions have equal kinetic energies and pass perpendicularly through the same uniform magnetic field. Their masses are 1, 4 and 16 amu. Which source statements about deflection are correct: (a) H⁺ most; (b) O²⁺ most; (c) He⁺ and O²⁺ equally; (d) all equally?',
 ['a and b','a, b and c','only a','a and c'],4,
 'For fixed kinetic energy and B the orbit radius scales as √m/|q|. These ions have relative radii 1, 2 and 2; H⁺ bends most and He⁺ and O²⁺ equally.',[]),
15:('A 0.5 g particle carrying 2.5×10⁻⁸ C moves at 6×10⁴ m/s. What minimum magnetic field can support a straight horizontal path against gravity? Use g=9.8 m/s².',
 ['0.327 T','3.27 T','32.7 T','none of these'],2,
 'The smallest supporting field has v perpendicular to B and magnetic force qvB=mg. Thus B=(0.0005×9.8)/(2.5×10⁻⁸×6×10⁴)≈3.27 T.',[]),
16:('A charged particle travels along +x through the illustrated electric and magnetic fields. Which of the four source configurations can make the net Lorentz force zero for a suitable speed?',
 ['Figure (1)','Figure (2)','Figure (3)','Figure (4)'],2,
 'Cancellation requires E=−v×B. In figure 2 the velocity is along +x, B along +z and E along +y; since +x×+z=−y, electric and magnetic forces can oppose.',[]),
17:('A charged particle moves through a magnetic field perpendicular to its velocity. Which properties change under the magnetic force alone?',
 ['both momentum and kinetic energy change','both momentum and kinetic energy remain constant','kinetic energy changes, momentum remains constant','momentum changes, kinetic energy remains constant'],4,
 'The magnetic force is perpendicular to velocity and does no work, so kinetic energy and momentum magnitude stay constant, but the momentum vector changes direction.',[]),
18:('An electron beam travels along +y, undeflected through perpendicular uniform electric and magnetic fields. Which listed pair of B direction then E direction can cancel?',
 ['−x and +z','+z and −x','+x and −z','−x and −y'],2,
 'For v along +y and B along +z, v×B points +x. E along −x cancels the magnetic part; the electron’s negative charge multiplies both terms equally.',[]),
19:('Which original perspective diagram correctly relates the force on a current element I dL⃗ to magnetic induction B⃗ according to F⃗=I dL⃗×B⃗?',
 ['Figure (1)','Figure (2)','Figure (3)','Figure (4)'],1,
 'A current element, field and force form a right-handed ordered triple: F points along I dL×B. The first source diagram shows that orientation; the other permutations do not.',[]),
20:('A single-turn equilateral triangular coil of side 0.02 m carries 0.1 A in a horizontal 5×10⁻² T field parallel to its vertical plane. What torque acts on it?',
 ['8.65×10⁻⁷ N m','6.65×10⁻⁷ N m','3.35×10⁻⁷ N m','3.91×10⁻⁷ N m'],1,
 'The field is parallel to the coil plane, so torque magnitude IAB. Area √3s²/4 gives 0.1×(√3/4)(0.02)²×0.05≈8.66×10⁻⁷ N m.',[]),
21:('A 0.4 m solenoid has 500 turns and carries 3 A. A 10-turn coil of radius 0.01 m carries 0.4 A with its axis perpendicular to the solenoid axis. What torque acts on the coil?',
 ['5.92×10⁻⁶ N m','5.92×10⁻⁵ N m','5.92×10⁻⁴ N m','0.592×10⁻³ N m'],1,
 'B=μ₀(500/0.4)×3≈4.71×10⁻³ T. The coil moment is 10×0.4×π(0.01)²≈1.257×10⁻³ A m²; perpendicular axes give τ=mB≈5.92×10⁻⁶ N m.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][13:21]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==420 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==121 and idx['chapterCounts']['Physics|Magnetism and Matter']==44
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(14,22)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[22].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[22].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert answer==KEY[n-14] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[fig(f'q{n}-option-'+letter)] for letter in 'abcd'] if n in (16,19) else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':23,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.23 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':23,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.23 Q14–21; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[23],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':23,'publisher_code':CODES[n],
   'printed_key':KEY[n-14],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':figure_sha,'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),'chapter_bank_files':CHAPTERS,
  'new_questions':len(review),'new_ordered_choices':len(review)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in BOXES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.23: eight analytical cards, eight ordered option figures; production unverified')
if __name__=='__main__':main()
