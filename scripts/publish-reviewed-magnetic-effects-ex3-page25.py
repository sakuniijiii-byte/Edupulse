#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.25 Q32–39 (printed p.76)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page25-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page25-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a05.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[3,2,1,3,2,1,3,2]
CODES={32:'MG0263',33:'MG0267',34:'MG0269',35:'MG0270',36:'MG0273',37:'MG0274',38:'MG0275',39:'MG0276'}
BOXES={}
HELD={
 32:'The source specifies velocity at 60° to the X-axis and B along the Y-axis, but does not state the plane or the velocity’s Y-component. An equally valid velocity in the XZ-plane at 60° to X is perpendicular to B and produces a circle, not the printed helix. The 0.1 m helical radius assumes motion in the XY-plane.',
 36:'The thin-walled current-carrying pipe question is a near-verbatim repeat of Exercise III Q11 (PDF p.22), already published with the same zero-interior answer. Keep one canonical practice card instead of publishing a duplicate.',
 39:'The printed key says a coil carrying alternating current in a uniform magnetic field will be stationary. A free coil may experience a time-varying torque τ=I(t)A×B and oscillate; if its plane/normal is aligned for zero torque or it is fixed, it may remain stationary. Orientation and mechanical constraints are unspecified, so no unique motion follows.'
}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
33:('Two concentric single-turn circular coils of radius 2π cm have perpendicular planes and carry currents 3 A and 4 A. What is the resultant field magnitude at their common centre?',
 ['7×10⁻⁵ T','5×10⁻⁵ T','10⁻⁵ T','12×10⁻⁵ T'],2,
 'At r=2π cm, μ₀I/(2r)=I×10⁻⁵ T. The two field vectors have magnitudes 3×10⁻⁵ and 4×10⁻⁵ T and are orthogonal; their resultant is 5×10⁻⁵ T.',[]),
34:('An electron travels around a circular orbit at uniform speed v and produces a centre field B. How does the orbit radius r scale with v and B?',
 ['√(v/B)','v/B','B/v','√(B/v)'],1,
 'The orbit is current ev/(2πr), whose centre field is μ₀ev/(4πr²); therefore r∝√(v/B).',[]),
35:('A current i flows in an equilateral triangular loop of side ℓ. A uniform magnetic field of magnitude B lies in its plane and gives torque τ. Which source expression gives ℓ?',
 ['2τ/(√3Bi)','τ/(√3Bi)','2√(τ/(√3Bi))','(2/√3)√(τ/(Bi))'],3,
 'The loop area is √3ℓ²/4. With the field in the loop plane, τ=iAB=iB√3ℓ²/4, giving ℓ=2√(τ/(√3Bi)).',[]),
37:('An 80 cm solenoid has five layers of 400 turns each and carries 8 A. What is its approximate field near the centre?',
 ['8π×10⁻³ T','6π×10⁻³ T','4π×10⁻³ T','3π×10⁻³ T'],1,
 'The total turns are 2000 and n=2000/0.8=2500 m⁻¹. The long-solenoid approximation gives B=μ₀nI=4π×10⁻⁷×2500×8=8π×10⁻³ T.',[]),
38:('A proton moves with velocity (2×10⁵î+4×10⁵ĵ) m/s in a magnetic field (8.35×10⁻²î) T. How far does it travel along x in one helical revolution? Use proton mass 1.67×10⁻²⁷ kg.',
 ['0.053 m','0.136 m','0.157 m','0.236 m'],3,
 'The parallel speed is 2×10⁵ m/s. One cyclotron period is 2πm/(eB)≈7.85×10⁻⁷ s; its pitch is about 0.157 m.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][31:39]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==423 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==130 and idx['chapterCounts']['Physics|Magnetism and Matter']==52
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(32,40)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[24].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[24].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert answer==KEY[n-32] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':25,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.25 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':25,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.25 Q32–39; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[25],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':25,'publisher_code':CODES[n],
   'printed_key':KEY[n-32],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.25: five analytical cards, Q32/Q36/Q39 held; production unverified')
if __name__=='__main__':main()
