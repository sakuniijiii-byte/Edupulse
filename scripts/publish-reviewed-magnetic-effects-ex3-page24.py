#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.24 Q22–31 (printed p.75)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page24-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page24-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a04.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b01.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[4,3,3,2,2,1,2,2,1,3]
CODES={22:'MG0249',23:'MG0250',24:'MG0252',25:'MG0253',26:'MG0254',27:'MG0255',28:'MG0256',29:'MG0258',30:'MG0259',31:'MG0262'}
BOXES={'q23-graph-a':(75,180,154,241),'q23-graph-b':(188,180,269,241),
 'q23-graph-c':(75,243,154,309),'q23-graph-d':(188,243,269,309),
 'q30-wires-and-electrons':(385,397,470,446)}
HELD={31:'The source specifies electric field +x and magnetic field +z but gives no ion velocities or initial conditions. Magnetic deflection depends on q(v×B). The printed all-toward-−y result assumes ions start from rest and gain their initial x motion solely from E; it is not implied for arbitrary moving ions.'}
def fig(name):return f'pdf-figures/physics-{"magnetism-and-matter" if name.startswith("q23") else "moving-charges-and-magnetism"}-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
22:('In the ideal Meissner state, what is the SI volume magnetic susceptibility χ of a bulk superconductor?',
 ['zero','infinite','+1','−1'],4,
 'In an ideal superconductor B=μ₀(H+M)=0 internally, so M=−H and χ=M/H=−1 (in SI for the ideal bulk response).',[]),
23:('Which original source graph shows magnetisation I versus magnetising field H for an ordinary weak-field paramagnetic material?',
 ['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,
 'A weak-field paramagnet has positive susceptibility and magnetisation I=χH, a straight line through the origin with positive slope; this is the third printed graph.',[]),
24:('A paramagnetic substance has susceptibility χ=3×10⁻⁴ in magnetising field H=4×10⁴ A/m. What is its intensity of magnetisation?',
 ['3×10⁸ A/m','12×10⁸ A/m','12 A/m','24 A/m'],3,
 'M=χH=(3×10⁻⁴)(4×10⁴)=12 A/m.',[]),
25:('A magnetic material has susceptibility χ=30×10⁻⁴. What is its relative permeability in the linear SI relation?',
 ['31×10⁻⁴','1.003','1.0003','29×10⁻⁴'],2,
 'μᵣ=1+χ=1+0.003=1.003.',[]),
26:('A magnet has mass 75 g, moment 9×10⁻⁷ A m² and material density 7.5×10³ kg/m³. What is the magnitude of its magnetisation?',
 ['0.9 A/m','0.09 A/m','9 A/m','90 A/m'],2,
 'Volume=m/ρ=0.075/7500=10⁻⁵ m³. Magnetisation equals magnetic moment per volume, 9×10⁻⁷/10⁻⁵=0.09 A/m.',[]),
27:('A hysteresis loop has energy loss density 250 J/m³ per cycle. How much energy does 10 kg of material of density 7.5 g/cm³ lose in one hour at 50 Hz?',
 ['6×10⁴ J','6×10⁴ erg','3×10² J','3×10² erg'],1,
 'Volume=10/7500 m³. Each cycle loses 250×10/7500=1/3 J; 50×3600 cycles lose 6×10⁴ J.',[]),
28:('A magnet with coercive field 100 A/m is demagnetised using a 1 m solenoid of 50 turns. What current gives an opposing magnetising field of this magnitude?',
 ['4 A','2 A','1 A','zero'],2,
 'For a long solenoid H=NI/L. Setting 100=50I/1 gives I=2 A, in the demagnetising direction.',[]),
29:('What conclusion follows from Gauss’s law for magnetism, ∮B⃗·dA⃗=0 for any closed surface?',
 ['B is zero everywhere','no isolated magnetic monopole occurs in the ordinary model','field lines never intersect','an electric current produces B'],2,
 'Zero net magnetic flux for every closed surface means magnetic field lines have no isolated source or sink: no magnetic monopole in the ordinary Maxwell model.',[]),
30:('The diagram shows two like-directed currents I in wires A and B and two parallel beams x and y made of electrons moving in the same direction. Which interaction pair holds for ordinary unneutralized electron beams?',
 ['A and B attract; x and y repel','A and B repel; x and y attract','both pairs attract','both pairs repel'],1,
 'Parallel conventional currents attract. The like-charged electron beams have electrostatic repulsion; their magnetic attraction cannot overcome it for subluminal beam speed.',['q30-wires-and-electrons'])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][21:31]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==421 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==129 and idx['chapterCounts']['Physics|Magnetism and Matter']==44
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(22,32)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[23].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[23].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Moving Charges and Magnetism' if n==30 else 'Magnetism and Matter'
  assert answer==KEY[n-22] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[fig('q23-graph-'+letter)] for letter in 'abcd'] if n==23 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':24,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.24 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':24,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.24 Q22–31; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[24],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':24,'publisher_code':CODES[n],
   'printed_key':KEY[n-22],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.24: nine analytical cards, Q31 held, five source figures; production unverified')
if __name__=='__main__':main()
