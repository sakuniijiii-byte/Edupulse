#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.8 Q60–69; Q64/Q68 held."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page8-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page8-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z07.json'}
# Independently read from the rendered Exercise I p.13 printed key grid.
PRINT_KEYS_60_TO_69=[4,1,1,1,1,3,1,2,1,1]
CODES=dict(zip(range(60,70),'MG0061 MG0062 MG0063 MG0065 MG0066 MG0067 MG0069 MG0070 MG0071 MG0072'.split()))
FIGURES={'q60-crossed-wires':((113,156,226,237),'adce90c8134690f440c2bc378688d4161057392de59bb8590171807c91673994'),
'q61-bent-wire':((116,322,227,406),'ae3181139217c24cf61c35097688181ccb35265123d40154123b937f57e29d40'),
'q63-three-wires':((128,602,210,676),'a2e68170c96106b7869935671f55cf340869d87487e66fd5a673a5fc774daa9b'),
'q67-wire-loop':((382,428,469,505),'858878098c13130b91f839900208ac2fd499c0d01fdd0bfec92bb4f4a70a6b84')}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={
64:'The stem asks for magnetic force per unit length, which has units N/m, but every printed choice labels its value N. The numerical key 2×10⁻⁴ is the correct N/m magnitude; the source does not supply a one-metre segment to turn that into N. Withhold the dimensionally incorrect ordered choices.',
68:'The source says a wire is placed at any angle to a uniform magnetic field and chooses that only force acts. For a straight segment exactly parallel to B, Iℓ×B=0 and no force acts; no nonparallel-angle restriction is printed. A straight segment can also have origin-dependent torque language. Withhold an unconditional choice.'}
CARDS={
60:('In the pictured setup a long vertical XY wire carries current I upward. A perpendicular wire PQ to its right carries current i from Q toward P. What direction is the force on PQ?',
 ['right','left','up','down'],4,'To the right of the upward-current XY wire, B points into the page. For current in PQ to the left, force direction is (−x)×(−z)=−y, down.'),
61:('In the pictured bent wire AC, a 3 A current flows from A to C through a uniform 10 T field into the page. The net displacement A→C is 8 cm horizontally and 6 cm vertically. What is the force magnitude?',
 ['3 N','4.2 N','6 N','4 N'],1,'For uniform B, F=I(Δr×B) depends only on endpoint displacement. |Δr|=√(8²+6²) cm=0.10 m, so F=3×0.10×10=3 N.'),
62:('In a metallic current-carrying wire placed in an external magnetic field, the magnetic force is transmitted to the wire through which carriers?',
 ['free electrons','free positive ions','both free electrons and free positive ions','neither'],1,'In a metal the mobile current carriers are electrons. The magnetic Lorentz force acts on these moving carriers, which transfer momentum to the lattice.'),
63:('Three long parallel wires P, Q and R lie left-to-right at equal separation r, with upward currents 2 A, 4 A and 6 A as pictured. In which direction is the resultant magnetic force on R?',
 ['left','right','along the current in Q','perpendicular to the page'],1,'Same-direction parallel currents attract. Both P and Q lie to the left of R, so both attractions on R point left.'),
65:('A right-angle wire ABC has perpendicular segments AB=3 cm and BC=4 cm, carries 10 A, and lies in a uniform 5 T magnetic field perpendicular to its plane. What is the net force magnitude?',
 ['1.5 N','2.0 N','2.5 N','3.5 N'],3,'The net force on the bent wire in uniform B equals I times its end-to-end displacement AC crossed with B. |AC|=5 cm, so F=10×0.05×5=2.5 N.'),
66:('What happens to an ordinary helical conducting spring when a steady current flows through its adjacent turns?',
 ['it contracts','it expands','it vibrates','it remains unchanged'],1,'Adjacent turns carry current in the same sense and attract magnetically; the helical spring contracts.'),
67:('In the pictured arrangement, a rectangular current loop is beside a long parallel wire in the same plane. The nearest loop side carries current in the same direction as the wire. How does the loop move?',
 ['away from the wire','toward the wire','it remains stationary','it rotates about an axis parallel to the wire'],2,'The near side’s parallel current is attracted to the wire; the farther side’s opposite current is repelled more weakly because it is farther away. Net force is toward the wire.'),
69:('Two parallel beams of positrons move in the same direction at speeds less than light. What is their mutual transverse tendency?',
 ['they repel','they do not interact','they attract','they deflect normal to their common plane'],1,'Their electrostatic repulsion dominates the magnetic attraction from the parallel currents. In a common moving frame, the charges repel; for subluminal beams the net transverse force remains repulsive.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][59:69]==PRINT_KEYS_60_TO_69 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==400 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==56
 assert set(CODES)==set(range(60,70))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[7].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Moving Charges and Magnetism'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_60_TO_69[n-60] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({60:'q60-crossed-wires',61:'q61-bent-wire',63:'q63-three-wires',67:'q67-wire-loop'}[n])] if n in (60,61,63,67) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':8,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.8 Q60–69; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_60_TO_69[n-60],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.8: eight cards, Q64/Q68 held, four original diagrams; production unverified')
if __name__=='__main__':main()
