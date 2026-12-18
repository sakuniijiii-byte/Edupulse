#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.28 final Q59–61 and 61-cell key (printed p.79)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page28-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page28-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a08.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b04.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
# Independently read the complete printed Exercise III key on this PDF page.
FULL_KEY=[3,2,3,2,2,3,4,3,1,2,2,2,1,4,2,
          2,4,2,1,1,1,4,3,3,2,2,1,2,2,1,
          3,3,2,1,3,2,1,3,2,2,3,2,4,3,2,
          2,4,3,1,2,4,4,2,1,4,2,3,2,1,1,3]
KEY=FULL_KEY[58:61]
CODES={59:'MG0161',60:'MG0171',61:'MG0173'}
BOXES={'q59-wire-loop':(105,138,229,207),'q61-bent-magnet':(377,262,465,322)}
HELD={}
def fig(name):return f'pdf-figures/physics-{"magnetism-and-matter" if name.startswith("q61") else "moving-charges-and-magnetism"}-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
59:('A square horizontal current loop is placed near a long parallel wire, with currents as shown in the original diagram. What is its net mechanical effect in the wire’s magnetic field?',
 ['attraction toward the long conductor','repulsion away from the long conductor','upward torque normal to the plane','downward torque normal to the plane'],1,
 'The loop side nearest the wire carries current parallel to it and is attracted. The farther opposite-current side is repelled less strongly because the long-wire field falls with distance. The remaining side forces cancel, leaving net attraction.',['q59-wire-loop']),
60:('A current loop is free to orient in a uniform magnetic field. How many torque-free orientations does it have and are they stable?',
 ['two: one stable, one unstable','a nonzero torque in every orientation','one torque-free orientation','two, both unstable'],1,
 'Its energy U=−m⃗·B⃗ is extremal when the moment aligns or anti-aligns with B. The aligned equilibrium is stable and the anti-aligned one unstable.',[]),
61:('A bar magnet of original length ℓ and dipole moment M is bent into the source’s 60° circular arc without changing its pole strength. What is its new dipole moment magnitude?',
 ['M/2','M','3M/π','2M/π'],3,
 'The original length becomes arc length ℓ=rπ/3, while the new pole separation is the chord 2r sin30°=r. At fixed pole strength, new moment =M(r/ℓ)=3M/π. The rendered print says 3M/π; the text layer reverses that fraction.',['q61-bent-magnet'])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate']==FULL_KEY and sec['text_layer_key_candidate'][58:61]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==428 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==145 and idx['chapterCounts']['Physics|Magnetism and Matter']==60
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(59,62)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[27].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[27].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n==61 else 'Moving Charges and Magnetism'
  assert answer==KEY[n-59] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':28,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.28 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':28,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.28 Q59–61; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[28],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':28,'publisher_code':CODES[n],
   'printed_key':KEY[n-59],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.28: three final cards, two diagrams and full 61-cell key; production unverified')
if __name__=='__main__':main()
