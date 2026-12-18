#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise II PDF p.16 Q16–22 (printed p.67)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page16-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page16-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a03.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b03.json'}
# Read directly from the complete Exercise II grid on PDF p.20, not just the intake text layer.
KEY=[1,1,1,2,2,4,3]
CODES={16:'MG0335',17:'MG0336',18:'MG0337',19:'MG0338',20:'MG0339',21:'MG0340',22:'MG0341'}
BOXES={'q18-split-loop':(120,389,222,491),
 'q22-graph-a':(345,414,438,487),'q22-graph-b':(345,497,438,568),
 'q22-graph-c':(345,579,438,660),'q22-graph-d':(345,661,438,746)}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
# Source diagram for Q18, and four separate printed option diagrams for Q22.
CARDS={
16:('A proton (ionized hydrogen atom) and an alpha particle enter a uniform magnetic field perpendicularly with equal momenta. What is the ratio of their circular-path radii rH:rα?',
 ['2:1','1:2','4:1','1:4'],1,
 'The magnetic orbit radius is p/(|q|B). At equal momenta, the proton has charge e and the alpha particle has charge 2e; their radii are in the ratio 2:1.',[]),
17:('Toroids 1 and 2 have 200 and 100 turns and mean radii 40 cm and 20 cm, respectively. With the same current, what is the ratio B₁:B₂?',
 ['1:1','4:1','2:1','1:2'],1,
 'For each toroid B=μ₀NI/(2πr). Both have the same N/r: 200/0.40=100/0.20.',[]),
18:('Current i in a straight conductor splits between two unequal arcs of a circular loop of radius R as shown. What is the total magnetic field at the centre P?',
 ['zero','3μ₀i/(32R), outward','3μ₀i/(32R), inward','μ₀i/(2R), inward'],1,
 'The 270° arc has three times the length and resistance of the 90° arc, so its current is one-third of the short arc current. The oppositely directed central fields are proportional to current times arc angle and cancel. Radial straight leads give zero.', ['q18-split-loop']),
19:('An iron rod with magnetic susceptibility 599 is in a magnetising field. Given μ₀=4π×10⁻⁷ T m A⁻¹, what is its permeability?',
 ['2.4π×10⁻⁷ T m A⁻¹','2.4π×10⁻⁴ T m A⁻¹','8.0×10⁻⁵ T m A⁻¹','2.4π×10⁻⁵ T m A⁻¹'],2,
 'For a linear material μ=μ₀(1+χ)=4π×10⁻⁷×600=2.4π×10⁻⁴ T m A⁻¹. The stated magnetising-field value does not change this relation.',[]),
20:('A long solenoid is 50 cm long, has 100 turns and carries 2.5 A. With μ₀=4π×10⁻⁷ T m A⁻¹, what is the magnetic field at its centre?',
 ['3.14×10⁻⁵ T','6.28×10⁻⁴ T','3.14×10⁻⁴ T','6.28×10⁻⁵ T'],2,
 'For a long solenoid B=μ₀NI/L=4π×10⁻⁷×100×2.5/0.50=6.28×10⁻⁴ T.',[]),
21:('A wire of length L carrying current I is bent into a single circular loop. What is its magnetic dipole moment?',
 ['IL²/4 A m²','IπL²/4 A m²','2IL²/π A m²','IL²/(4π) A m²'],4,
 'The circle radius is L/(2π), so area is L²/(4π), and magnetic moment IA=IL²/(4π).',[]),
22:('A cable of radius R carries current I uniformly across its cross-section. Which source graph shows B(r) against radial distance r from its axis?',
 ['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,
 'Ampère’s law gives B∝r inside a uniform current-filled cable and B∝1/r outside; the third printed graph rises linearly, peaks at R and then falls.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['text_layer_key_candidate'][15:22]==KEY and sec['candidate_key_cells']==44
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==410 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==88 and idx['chapterCounts']['Physics|Magnetism and Matter']==40
 assert set(CARDS)==set(CODES)==set(range(16,23))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[15].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[15].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n==19 else 'Moving Charges and Magnetism'
  assert answer==KEY[n-16] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex2-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[fig('q22-graph-'+letter)] for letter in 'abcd'] if n==22 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex2','sourcePdf':PDF,'sourcePage':16,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.16 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE II PDF P.16 Q16–22; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':20,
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise II p.16: seven cards, five source figures; production unverified')
if __name__=='__main__':main()
