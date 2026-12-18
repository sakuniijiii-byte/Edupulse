#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise II PDF p.19 Q36–42 (printed p.70)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page19-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page19-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a06.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b05.json'}
# Read directly from the complete Exercise II grid on PDF p.20, not just the intake text layer.
KEY=[4,2,3,1,2,2,1]
CODES={n:f'MG{n+319:04}' for n in range(36,43)}
BOXES={'q40-bent-wire':(121,697,293,759),
 'q42-graph-a':(346,373,443,463),'q42-graph-b':(346,466,443,552),
 'q42-graph-c':(346,562,443,649),'q42-graph-d':(346,655,443,742)}
HELD={}
def fig(name):return f'pdf-figures/physics-{"magnetism-and-matter" if name.startswith("q42") else "moving-charges-and-magnetism"}-ex2-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
36:('A closely packed circular coil has 1000 turns, mean radius 62.8 cm and current 1 A. With μ₀=4π×10⁻⁷ H/m, approximately what field does it produce at its centre?',
 ['10⁻¹ T','10⁻² T','10² T','10⁻³ T'],4,
 'B=μ₀NI/(2r)=4π×10⁻⁷×1000/(2×0.628)≈10⁻³ T.',[]),
37:('What shape are magnetic-field lines around an infinitely long straight current-carrying conductor?',
 ['straight','circular','elliptical','a plane'],2,
 'By cylindrical symmetry and the right-hand rule, field lines are concentric circles centred on the wire.',[]),
38:('Two very long parallel conductors carry 5 A and 10 A in the same direction and are separated by 10 cm. What force per unit length acts between them? Use μ₀=4π×10⁻⁷.',
 ['2×10⁻⁴ N/m, attractive','2×10⁻⁴ N/m, repulsive','1×10⁻⁴ N/m, attractive','1×10⁻⁴ N/m, repulsive'],3,
 'F/L=μ₀I₁I₂/(2πd)=2×10⁻⁷×50/0.10=1×10⁻⁴ N/m. Parallel currents in the same direction attract.',[]),
39:('A circular loop of radius 100 cm carries √2 A. What field does it produce 1 m from its centre on the loop axis?',
 ['3.14×10⁻⁷ T','6.28×10⁻⁷ T','3.14×10⁻⁴ T','6.28×10⁻⁴ T'],1,
 'The axial loop field is μ₀Ir²/[2(r²+x²)³ᐟ²]. With I=√2 A and r=x=1 m, B=π×10⁻⁷ T.',[]),
40:('A long current-carrying wire bends into the semicircular connection between two parallel straight segments in the source diagram. What is the field at P, the centre of its arc of radius R?',
 ['μ₀i/(4R), away from the page','μ₀i(1−2/π)/(4R), away from the page','μ₀i(1−2/π)/(4R), into the page','μ₀i/(4R), into the page'],2,
 'The semicircular arc contributes μ₀i/(4R) out of the page. Two semi-infinite straight sections total μ₀i/(2πR) into the page, leaving μ₀i(1−2/π)/(4R) outward.', ['q40-bent-wire']),
41:('A length L of wire carries current I in the +x direction in a magnetic field B⃗=(2î+3ĵ−4k̂) T. What is the magnetic-force magnitude?',
 ['√5 IL','5 IL','√3 IL','3 IL'],2,
 'The wire element is along +x; only the y and z components of B contribute to the cross product. Their magnitude is √(3²+4²)=5 T, giving force 5IL.',[]),
42:('For a Curie-law paramagnetic material, which source graph shows susceptibility χ versus reciprocal absolute temperature 1/T?',
 ['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],1,
 'Curie’s law χ=C/T gives a straight line through the origin with positive slope as a function of 1/T; the first source graph depicts it.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['text_layer_key_candidate'][35:42]==KEY and sec['candidate_key_cells']==44
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==415 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==102 and idx['chapterCounts']['Physics|Magnetism and Matter']==43
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(36,43)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[18].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[18].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n==42 else 'Moving Charges and Magnetism'
  assert answer==KEY[n-36] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex2-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[fig('q42-graph-'+letter)] for letter in 'abcd'] if n==42 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex2','sourcePdf':PDF,'sourcePage':19,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.19 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':19,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE II PDF P.19 Q36–42; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[19],'printed_key_pdf_page':20,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':19,'publisher_code':CODES[n],
   'printed_key':KEY[n-36],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise II p.19: seven cards, five source figures; production unverified')
if __name__=='__main__':main()
