#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise II PDF p.15 Q8–15 (printed p.66)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page15-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page15-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a02.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b02.json'}
# Read directly from the complete Exercise II grid on PDF p.20, not just the intake text layer.
KEY=[3,4,4,3,4,3,1,3]
CODES={8:'MG0194',9:'MG0195',10:'MG0196',11:'MG0197',12:'MG0203',13:'MG0204',14:'MG0213',15:'MG0334'}
BOXES={'q13-three-wires':(382,142,470,232),
 'q15-graph-a':(344,608,425,676),'q15-graph-b':(455,608,539,676),
 'q15-graph-c':(344,676,425,746),'q15-graph-d':(455,676,539,746)}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
# Preserve Q13's geometry and each of Q15's four separately ordered graph choices.
CARDS={
8:('A long straight wire of radius a carries current I uniformly across its cross-section. What is B(a/2) divided by B(2a)?',
 ['1/4','1/2','1','4'],3,
 'Within the wire B(r)=μ₀Ir/(2πa²), while outside B(r)=μ₀I/(2πr). At a/2 and 2a both values equal μ₀I/(4πa).',[]),
9:('The same long wire first forms a single circular turn producing centre field B and is then wound into n circular turns. What is its new centre field?',
 ['2nB','2n²B','nB','n²B'],4,
 'With fixed wire length, n turns have radius 1/n of the original loop. The centre field is nμ₀I/(2r/n)=n²B.',[]),
10:('A bar magnet initially aligns with a horizontal magnetic field. Rotating it through 60° requires energy W. What torque holds it at 60°?',
 ['√3 W/2','2W/√3','W/√3','√3 W'],4,
 'W=mB(1−cos 60°)=mB/2, while the torque at 60° is mB sin 60°=√3 W.',[]),
11:('An electron moves in a circle in a transverse magnetic field of 3.57×10⁻² T. Given e/m=1.76×10¹¹ C/kg, what is its revolution frequency?',
 ['62.8 MHz','6.28 MHz','1 GHz','100 MHz'],3,
 'The cyclotron frequency is f=eB/(2πm)≈(1.76×10¹¹)(3.57×10⁻²)/(2π)≈1.00×10⁹ Hz.',[]),
12:('A 250-turn coil of dimensions 2.1 cm by 1.25 cm carries 85 μA in a 0.85 T field. What work is required to turn it by 180° against the magnetic torque?',
 ['4.55 μJ','2.3 μJ','1.15 μJ','9.1 μJ'],4,
 'Turning the aligned coil to anti-alignment increases energy by 2NIAB≈2×250×85×10⁻⁶×(0.021×0.0125)×0.85≈9.48 μJ; the closest printed value is 9.1 μJ.',[]),
13:('Three parallel long wires carrying equal currents i out of the page have the right-angle spacing shown in the diagram. What is the force magnitude per unit length on wire B?',
 ['2μ₀i²/(πd)','√2μ₀i²/(πd)','μ₀i²/(√2πd)','μ₀i²/(2πd)'],3,
 'Each other wire attracts B with force per unit length μ₀i²/(2πd). The two forces are perpendicular, so their resultant has magnitude μ₀i²/(√2πd).',['q13-three-wires']),
14:('A vertical diamagnetic rod is pushed up out of a horizontal electromagnet field when its current is switched on. Where does the gained gravitational potential energy ultimately come from?',
 ['the current source','the magnetic field','the lattice structure of the rod','the electric field induced by the changing magnetic field'],1,
 'The field mediates the force, but the electrical source supplying the electromagnet ultimately provides the mechanical energy.',[]),
15:('Which source graph shows the magnitude of B against radial distance d for a long cylindrical conductor of radius R carrying a constant, uniformly distributed current?',
 ['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,
 'For a uniform cross-sectional current B rises linearly for d<R, reaches a maximum at R and then falls as 1/d outside; the printed third graph depicts this.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['text_layer_key_candidate'][7:15]==KEY and sec['candidate_key_cells']==44
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==408 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==81 and idx['chapterCounts']['Physics|Magnetism and Matter']==39
 assert set(CARDS)==set(CODES)==set(range(8,16))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[14].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[14].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n==14 else 'Moving Charges and Magnetism'
  assert answer==KEY[n-8] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex2-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[fig('q15-graph-'+letter)] for letter in 'abcd'] if n==15 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex2','sourcePdf':PDF,'sourcePage':15,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.15 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE II PDF P.15 Q8–15; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':20,
  'questions':review,'held_source_questions':{},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':figure_sha,'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),'chapter_bank_files':CHAPTERS,
  'new_questions':len(review),'new_ordered_choices':len(review)*4,'held_questions':[],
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise II p.15: eight cards, five source figures; production unverified')
if __name__=='__main__':main()
