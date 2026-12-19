#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.3 Q11–17; superposition, clocks and force geometry."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page3-source-review.json';MANIFEST='pdf-electrostatics-ex1-page3-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z02.json'}
CODES=dict(zip(range(11,18),'ES0012 ES0013 ES0015 ES0016 ES0017 ES0018 ES0077'.split()))
FIGURES={'q15-clock':((442,166,559,256),'ab06a01836cec0dca4c42c4c14fa22dc1dd412b807d3c9163ec0fe21b42f58c2'),
 'q17-triangle':((389,596,493,679),'1bb13548744318647432283c3815e63f1a3be245c44ea1ce5a36ae85dd3ab68f')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
11:('Point charge q₁ exerts force F on q₂. If a third charge q₃ is placed very close to q₂, what is the force *q₁ exerts on q₂*?',
 ['F','greater than F','less than F','zero'],1,'Superposition leaves the pairwise Coulomb force of q₁ on q₂ unchanged; the total force on q₂ may change.'),
12:('Charge Q is split into Q₁ and Q₂ and placed at fixed distance R. Which split maximizes their mutual repulsion?',
 ['Q₁=Q−q, Q₂=q','Q₁=2Q/3, Q₂=Q/3','Q₁=3Q/4, Q₂=Q/4','Q₁=Q₂=Q/2'],4,'For Q₁+Q₂=Q, product Q₁Q₂ is maximal when both equal Q/2.'),
13:('Charges 4q and q are a distance ℓ apart. Charge Q is placed halfway between them. If net force on the end charge q is zero, what is Q?',
 ['q','−q','2q','−2q'],2,'The end charge feels magnitude 4kq²/ℓ² from 4q. Midpoint Q is ℓ/2 away and must attract with 4kq|Q|/ℓ², hence Q=−q.'),
14:('Similar spheres bearing +q and −q are separated and attract with force F. If another +q sphere is placed halfway between them, what force acts on the middle sphere?',
 ['zero, without direction','8F toward +q','8F toward −q','4F toward +q'],3,'At half distance each outer sphere exerts magnitude 4F; repulsion from +q and attraction toward −q have the same direction, totalling 8F toward −q.'),
15:('On the pictured clock dial, +q sits at 12 and 3 and −q at 6 and 9, all at equal radius. In what clock direction is the net force on a positive q₀ at the centre?',
 ['1:30','7:30','4:30','10:30'],2,'Repulsion by +q at 12 and attraction by −q at 6 both point down; +q at 3 and −q at 9 both give leftward force. Equal components give 7:30.'),
16:('Two identical charges +Q hang by threads of length L from one hook. If gravity is absent, what angle do the threads make and what is their tension?',
 ['180°; Q²/[4πε₀(2L)²]','90°; Q²/(4πε₀L²)','180°; Q²/(4πε₀·2L²)','180°; Q²/(4πε₀L²)'],1,'In zero gravity they repel directly opposite one another, 180° apart at separation 2L. Thread tension balances kQ²/(2L)².'),
17:('Equal charges q occupy all three vertices A,B,C of the pictured equilateral triangle of side a. What is the force component on A normal to BC?',
 ['−kq/a²','−kq²/(2a²)','kq²/(2a²)','√3kq²/a²'],4,'The two repulsions each have magnitude kq²/a² and make 30° with the altitude, so their sum normal to BC is 2F cos30°=√3F.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==357 and idx['chapterCounts']['Physics|Electric Charges and Fields']==39 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==28
 assert set(CODES)==set(range(11,18))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[2].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({15:'q15-clock',17:'q17-triangle'}[n])] if n in (15,17) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':3,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.3 Q11–17; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.3: seven cards, two source diagrams; production unverified')
if __name__=='__main__':main()
