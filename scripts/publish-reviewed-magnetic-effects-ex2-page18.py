#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise II PDF p.18 Q30–35 (printed p.69)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page18-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page18-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a05.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b04.json'}
# Read directly from the complete Exercise II grid on PDF p.20, not just the intake text layer.
KEY=[2,2,4,1,4,2]
CODES={n:f'MG{n+319:04}' for n in range(30,36)}
BOXES={}
HELD={31:'The source gives only a steady current in a circular cross-section, not its radial current-density profile. Ampère’s law fixes the exterior 1/r field, but the claimed linear interior field follows only when current is uniformly distributed across the cross-section.'}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
30:('Biot–Savart’s law gives the field contribution of an infinitesimal current element. A second statement calls current element I dl a scalar source and charge q a vector source in an analogy with Coulomb’s law. Which statements are correct?',
 ['both statements incorrect','first correct, second incorrect','first incorrect, second correct','both statements correct'],2,
 'Biot–Savart gives the differential field of a vector current element; the total field is obtained by integrating contributions. Electric charge q is a scalar. The second statement reverses the scalar/vector types.',[]),
32:('Two single-turn circular coils have radii in the ratio 1:2. What current ratio I₁:I₂ gives them the same magnetic dipole moment?',
 ['2:1','1:2','1:4','4:1'],4,
 'Each loop has m=Iπr². Equal moments therefore require I₁/I₂=(r₂/r₁)²=4.',[]),
33:('An electron enters a strong uniform magnetic field with velocity along the field. How does its path change due to the magnetic field?',
 ['it keeps its original path','it follows a helix','it follows a circle','it follows a parabola'],1,
 'The magnetic force q(v×B) vanishes when v is parallel to B.',[]),
34:('For two statements, which evaluation is correct? I: Very far away on its axis, a current loop has the distance dependence of a magnetic dipole. II: The axial magnetic-dipole field varies as the inverse square of distance.',
 ['I incorrect, II correct','both correct','both incorrect','I correct, II incorrect'],4,
 'A far-away loop behaves as a magnetic dipole, whose axial field decreases as 1/r³, not 1/r².',[]),
35:('Assertion: Net magnetic flux through any closed surface is zero. Reason: Ordinary magnetic poles occur in north–south pairs rather than isolated monopoles. Which assertion–reason evaluation is correct?',
 ['assertion false, reason true','both true and reason explains assertion','both true but reason does not explain assertion','assertion true, reason false'],2,
 'Gauss’s law for magnetism states ∮B·dA=0. In the ordinary magnetic field model, no isolated magnetic charge exists; flux lines do not begin or end at individual poles, explaining the zero net flux.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['text_layer_key_candidate'][29:35]==KEY and sec['candidate_key_cells']==44
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==413 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==99 and idx['chapterCounts']['Physics|Magnetism and Matter']==41
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(30,36)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[17].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[17].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n in (34,35) else 'Moving Charges and Magnetism'
  assert answer==KEY[n-30] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex2-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex2','sourcePdf':PDF,'sourcePage':18,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.18 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE II PDF P.18 Q30–35; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[18],'printed_key_pdf_page':20,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':18,'publisher_code':CODES[n],
   'printed_key':KEY[n-30],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise II p.18: five cards, Q31 held, no source figures; production unverified')
if __name__=='__main__':main()
