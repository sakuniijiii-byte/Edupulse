#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise II PDF p.14 Q1–7 (printed p.65)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page14-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page14-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a01.json',
          'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b01.json'}
# Read directly from the complete Exercise II grid on PDF p.20, not just the intake text layer.
KEY=[4,3,2,3,1,1,1]
CODES={1:'MG0176',2:'MG0180',3:'MG0181',4:'MG0182',5:'MG0183',6:'MG0192',7:'MG0193'}
BOXES={'q3-bent-wire':(111,516,235,642),'q6-square-loop':(375,511,478,602)}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
# Source diagrams Q3 and Q6 stay attached to their stems. The source options are represented in print order.
CARDS={
1:('Two perpendicular, very long straight wires cross at O and carry currents I₁ and I₂. What is the magnitude of their combined magnetic field at P, a distance d from O perpendicular to the plane of the wires?',
 ['μ₀(I₁/I₂)/(2πd)','μ₀(I₁+I₂)/(2πd)','μ₀(I₁²−I₂²)/(2πd)','μ₀√(I₁²+I₂²)/(2πd)'],4,
 'Each infinitely long wire gives μ₀I/(2πd) at P. Their field directions are perpendicular by the right-hand rule, so the magnitudes add in quadrature.',[]),
2:('An electron travels in a circular orbit of radius r and completes n revolutions per second. What magnetic-field magnitude does its motion produce at the centre?',
 ['zero','μ₀n²e/r','μ₀ne/(2r)','μ₀ne/(2πr)'],3,
 'The orbit is equivalent to a current en. The centre field of one circular loop is μ₀(en)/(2r).',[]),
3:('A current I follows the two long straight segments and the semicircular arc of radius R in the source diagram. What is the magnetic field vector at O? Use î and k̂ along its X and Z axes.',
 ['B⃗=−μ₀I(πî−2k̂)/(4πR)','B⃗=−μ₀I(πî+2k̂)/(4πR)','B⃗=μ₀I(πî−2k̂)/(4πR)','B⃗=μ₀I(πî+2k̂)/(4πR)'],2,
 'The semicircle contributes magnitude μ₀I/(4R) along −î; the straight segments together contribute μ₀I/(2πR) along −k̂ by the right-hand rule, giving choice 2.', ['q3-bent-wire']),
4:('A 50-turn rectangular coil, 0.12 m by 0.10 m, carries 2 A in a 0.2 T uniform magnetic field. Its plane is at 30° to the field. What torque is needed to hold it in stable equilibrium?',
 ['0.12 N m','0.15 N m','0.20 N m','0.24 N m'],3,
 'The angle between the coil normal and the field is 60°. The torque magnitude NIAB sin 60° = 50×2×0.012×0.2×√3/2 ≈ 0.208 N m, matching 0.20 N m.',[]),
5:('A proton and an alpha particle enter a uniform magnetic field perpendicular to their velocities and have circular orbits of the same radius. If the proton kinetic energy is 1 MeV, what is the alpha particle kinetic energy?',
 ['1 MeV','4 MeV','0.5 MeV','1.5 MeV'],1,
 'At fixed radius and B, K=(qBr)²/(2m). An alpha particle has charge 2e and mass about 4mₚ; its energy is therefore equal to the proton energy.',[]),
6:('The diagram shows a square loop of side L carrying i, coplanar with a long straight wire carrying I. The nearer side is at distance L/2. What is the magnitude of the net force on the loop?',
 ['2μ₀Ii/(3π)','μ₀Ii/(2π)','2μ₀IiL/(3π)','μ₀IiL/(2π)'],1,
 'The horizontal-side forces cancel. The parallel vertical sides at L/2 and 3L/2 exert opposing forces; their difference is μ₀IiL/(2π)(2/L−2/(3L))=2μ₀Ii/(3π).', ['q6-square-loop']),
7:('For which of the listed classes is magnetic susceptibility negative?',
 ['diamagnetic material only','paramagnetic material only','ferromagnetic material only','paramagnetic and ferromagnetic materials'],1,
 'Diamagnets have a small negative susceptibility; paramagnets and ferromagnets have positive susceptibility in their ordinary regimes.',[])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==44
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==406 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==75 and idx['chapterCounts']['Physics|Magnetism and Matter']==38
 assert set(CARDS)==set(CODES)==set(range(1,8))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[13].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[13].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  chapter='Magnetism and Matter' if n==7 else 'Moving Charges and Magnetism'
  assert answer==KEY[n-1] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex2-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex2','sourcePdf':PDF,'sourcePage':14,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.14 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE II PDF P.14 Q1–7; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':20,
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise II p.14: seven cards, two source figures; production unverified')
if __name__=='__main__':main()
