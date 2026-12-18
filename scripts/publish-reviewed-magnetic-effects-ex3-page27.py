#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.27 Q50–58 (printed p.78)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page27-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page27-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a07.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b03.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[2,4,4,2,1,4,2,3,2]
CODES={50:'MG0288',51:'MG0290',52:'MG0138',53:'MG0139',54:'MG0143',55:'MG0144',56:'MG0145',57:'MG0146',58:'MG0149'}
BOXES={'q55-loop-forces':(449,160,544,249)}
HELD={}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
50:('Which pair of relative permittivity εᵣ and relative permeability μᵣ from the source choices is consistent with a diamagnetic material and an ordinary dielectric permittivity?',
 ['εᵣ=0.5, μᵣ=1.5','εᵣ=1.5, μᵣ=0.5','εᵣ=0.5, μᵣ=0.5','εᵣ=1.5, μᵣ=1.5'],2,
 'Diamagnetism requires μᵣ<1. Of the two choices with μᵣ=0.5, an ordinary static dielectric has εᵣ>1; hence the second printed pair.',[]),
51:('Two equal particles, each of mass m and charge q, sit at the ends of a light rod of length 2ℓ rotating about its centre on a perpendicular axis. What is the ratio of the system’s magnetic-moment magnitude to its angular momentum?',
 ['q/(πm)','q/m','2q/m','q/(2m)'],4,
 'For each rotating charge μ=qωℓ²/2 and angular momentum L=mωℓ². Both contributions double in the pair, leaving μ/L=|q|/(2m) in magnitude.',[]),
52:('A charged particle moves in a circle under a uniform magnetic field. With particle mass, charge and B fixed, how does its period depend on orbit radius R and speed v?',
 ['on R but not v','on v but not R','on both R and v','on neither R nor v'],4,
 'For nonrelativistic cyclotron motion T=2πm/(|q|B), independent of both radius and speed.',[]),
53:('A charge q travels around a circle of radius R at uniform speed v. What is the magnitude of its associated magnetic dipole moment?',
 ['qvR','qvR/2','qvR²','qvR²/2'],2,
 'The equivalent current is qv/(2πR); multiplying by area πR² gives μ=|q|vR/2.',[]),
54:('A charged particle of kinetic energy T enters a uniform magnetic field perpendicular to its motion. What is its kinetic energy after 3 seconds, neglecting other forces?',
 ['T','4T','3T','2T'],1,
 'The magnetic Lorentz force is perpendicular to velocity and does no work. Its kinetic energy remains T.',[]),
55:('In the source’s closed loop PQRS, forces on PS, SR and RQ have magnitudes F₁, F₂ and F₃ with the shown left, downward and right directions. What is the magnitude of the force on the fourth segment QP?',
 ['√((F₃−F₁)²−F₂²)','F₃−F₁−F₂','F₃−F₁+F₂','√((F₃−F₁)²+F₂²)'],4,
 'The total magnetic force on a closed loop in a uniform field is zero. The first three vectors sum to (F₃−F₁) right and F₂ downward, so the balancing fourth force has magnitude √((F₃−F₁)²+F₂²).',['q55-loop-forces']),
56:('A particle of charge −2 μC moves with velocity (2î+3ĵ)×10⁶ m/s in a 2 T field along +y. What magnetic force acts on it?',
 ['8 N along +z','8 N along −z','4 N along +z','8 N along +y'],2,
 'v×B=(2×10⁶î)×(2ĵ)=4×10⁶k̂. Multiplying by −2×10⁻⁶ C gives −8k̂ N.',[]),
57:('A square current loop lies in a uniform magnetic field in its plane. If the force on one arm is vector F⃗, what is the net force on the remaining three arms?',
 ['F⃗','3F⃗','−F⃗','−3F⃗'],3,
 'A closed current loop has zero net force in a uniform magnetic field, so the other three arms together exert −F⃗.',[]),
58:('A 2000-turn solenoid of area 1.5×10⁻⁴ m² carries 2 A in a 5×10⁻² T field at 30° to its axis. What torque acts on it?',
 ['1.5×10⁻³ N m','1.5×10⁻² N m','3×10⁻² N m','3×10⁻³ N m'],2,
 'The solenoid moment is NIA=2000×2×1.5×10⁻⁴=0.6 A m². Torque mBsin30°=0.6×0.05×0.5=1.5×10⁻² N m.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][49:58]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==426 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==137 and idx['chapterCounts']['Physics|Magnetism and Matter']==59
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(50,59)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[26].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[26].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n==50 else 'Moving Charges and Magnetism'
  assert answer==KEY[n-50] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':27,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.27 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':27,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.27 Q50–58; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[27],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':27,'publisher_code':CODES[n],
   'printed_key':KEY[n-50],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.27: nine analytical cards, one force diagram; production unverified')
if __name__=='__main__':main()
