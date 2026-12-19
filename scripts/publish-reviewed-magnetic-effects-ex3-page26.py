#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.26 Q40–49 (printed p.77)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page26-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page26-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a06.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b02.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[2,3,2,4,3,2,2,4,3,1]
CODES={40:'MG0277',41:'MG0278',42:'MG0279',43:'MG0280',44:'MG0281',45:'MG0282',46:'MG0283',47:'MG0285',48:'MG0286',49:'MG0287'}
BOXES={'q40-triangle-field':(94,128,250,230)}
HELD={42:'The printed key claims paramagnetism is temperature dependent without qualifying the material or regime. Curie-law localized-moment paramagnets vary as 1/T, but Pauli paramagnets may be approximately temperature independent. The categorical comparison with temperature-independent diamagnetism is not universally true.'}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
40:('The triangular current loop ABCA of the source diagram lies in a uniform rightward magnetic field. AB has length L and makes 30° with the upward side AC. Which statements are NOT true? A: Force on AC is √3 ILB/2 into the page. B: Force on AB is √3 ILB/2 into the page. C: Total force on the closed loop is zero.',
 ['A and B','B only','A and C only','B and C'],2,
 'AC has length Lcos30° and current upward, so its force is √3 ILB/2 into the page (A true). AB has downward component Lcos30° and force of that magnitude out of the page (B false). Net force on a closed loop in uniform B vanishes (C true).',['q40-triangle-field']),
41:('A 12-turn planar coil carries 15 A. Its directed area is −0.04î m² in uniform field B⃗=0.2î T. What is its magnetic potential energy?',
 ['0','+0.72 J','+1.44 J','−1.44 J'],3,
 'U=−m⃗·B⃗=−NI A⃗·B⃗=−12×15×(−0.04×0.2)=+1.44 J.',[]),
43:('Which magnetic class does an ideal bulk superconductor exhibit in the Meissner state?',
 ['ferrimagnetism','antiferromagnetism','paramagnetism','perfect diamagnetism'],4,
 'The Meissner effect expels the internal magnetic field, making an ideal bulk superconductor perfectly diamagnetic.',[]),
44:('Which statement about the hysteresis loop is incorrect?',
 ['ferromagnets exhibit hysteresis','loop area is proportional to energy dissipated per unit volume per cycle','loop area is independent of dissipated thermal energy per unit volume','loop shape characterizes the material'],3,
 'The area of the B–H hysteresis loop is the energy dissipated per unit volume each full cycle; it is not independent of that loss.',[]),
45:('Why can a frog be levitated in a sufficiently strong nonuniform field from an electromagnet below it?',
 ['its body is paramagnetic','its body is diamagnetic','its body is ferromagnetic','its body is antiferromagnetic'],2,
 'Most biological tissue is weakly diamagnetic, so it is repelled toward weaker field; a sufficiently strong field gradient can balance gravity.',[]),
46:('Liquid oxygen is attracted and can remain suspended between strong magnet poles because it is which class?',
 ['diamagnetic','paramagnetic','ferromagnetic','antiferromagnetic'],2,
 'Oxygen molecules have unpaired electrons, so liquid oxygen is paramagnetic and is drawn toward stronger magnetic field.',[]),
47:('In the elementary paired-electron atomic model, what relation holds for permanent atomic moments μd in a diamagnet and μp in a paramagnet?',
 ['μp=0 and μf≠0','μd≠0 and μp=0','μd≠0 and μf≠0','μd=0 and μp≠0'],4,
 'Paired electrons cancel permanent moment in the ideal diamagnetic atom, while a paramagnetic atom/ion has unpaired electrons and a nonzero permanent moment.',[]),
48:('Which listed description of ordinary diamagnetism is false?',
 ['no permanent net atomic magnetic moment','it involves the orbital response of electrons','its susceptibility is small and positive','opposed paired-electron moments cancel'],3,
 'Diamagnetic susceptibility is small and negative, not positive. The paired-electron and induced-orbital descriptions are appropriate in the elementary model.',[]),
49:('What is the SI relation among magnetic flux density B, magnetising field H and magnetisation M?',
 ['B=μ₀(H+M)','M=μ₀(B+H)','H=μ₀(B+M)','B=2H(1+M)'],1,
 'In matter the SI constitutive decomposition is B=μ₀(H+M).',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][39:49]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==424 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==135 and idx['chapterCounts']['Physics|Magnetism and Matter']==52
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(40,50)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[25].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[25].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Moving Charges and Magnetism' if n in (40,41) else 'Magnetism and Matter'
  assert answer==KEY[n-40] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':26,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.26 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':26,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.26 Q40–49; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[26],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':26,'publisher_code':CODES[n],
   'printed_key':KEY[n-40],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.26: nine analytical cards, Q42 held, one source diagram; production unverified')
if __name__=='__main__':main()
